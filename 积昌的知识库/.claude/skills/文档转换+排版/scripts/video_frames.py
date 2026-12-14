#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
video_frames.py — 从视频抽取"候选帧"并生成缩略图拼图，供人/AI 选帧。

配合「文档转换+排版」skill 的：
  「视频纪要自动截取附件图工作流（功能八）」
使用。解决"把视频里值得留的页面（总结页 / 方法页 / 完整板书 / 目录页 /
章节标题页 / 图表公式页 / 例题页）自动截成附件图"的问题。

抽帧思路（两路合并，兼顾"不漏"与"拍到完整板书"）：
  1) 场景变化检测：画面明显切换时取一帧（新幻灯片、新板书状态的起点）；
  2) 稳定末帧检测：画面停止变化并持续稳定 ≥ hold 秒时，取"稳定段的最后一帧"
     —— 这正好拍到"板书已经写满 / 幻灯片已经放定"的完整画面。
     场景检测只能拍到"刚开始写"的瞬间，稳定末帧补上了"写完的完整态"。

两个子命令：
  candidates  # 抽候选帧 + 生成拼图（给 AI 看图选帧用）
  finalize    # 把选中的候选帧定稿：抹字幕条 → 连续重命名为 1..N.png

示例：
  # 1) 抽候选帧 + 拼图（先看拼图选帧）
  python video_frames.py candidates --video "课.mp4" --out "资料库/中间文件/图片/视频抽帧/课"

  # 2) 选定第 3,7,12,20 帧，定稿到该讲的 附件/ 文件夹（抹掉底部字幕条）
  python video_frames.py finalize --work "资料库/中间文件/图片/视频抽帧/课" \
      --picks 3,7,12,20 --dest "总结好的大纲以及笔记/…/附件"

注意：工作目录名务必用 `视频抽帧/`（以"视"开头、以"帧"结尾）。切勿取成
`_vidimg` 这类"以 _ 开头、以 img 结尾"的名字——本库 SessionEnd 清理 hook 会
全库删除 `_*img` 文件夹，任务中途会话中断会连视频带候选帧一起被清空。
"""
import argparse
import csv
import glob
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont


# ---------------------------------------------------------------- 基础工具
def _run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0:
        sys.stderr.write(p.stdout or "")
        sys.stderr.write(p.stderr or "")
        raise RuntimeError("命令失败: " + " ".join(cmd))
    return p


def probe(video):
    """返回 (duration_sec, width, height)。"""
    p = _run(["ffprobe", "-v", "error", "-select_streams", "v:0",
              "-show_entries", "stream=width,height,duration",
              "-of", "default=noprint_wrappers=1", video])
    d = {}
    for line in p.stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            d[k] = v
    dur = float(d.get("duration") or 0)
    w = int(float(d.get("width") or 0))
    h = int(float(d.get("height") or 0))
    return dur, w, h


def _load_font(size):
    for path in (r"C:\Windows\Fonts\msyh.ttc",
                 r"C:\Windows\Fonts\msyhbd.ttc",
                 r"C:\Windows\Fonts\simhei.ttf",
                 r"C:\Windows\Fonts\arial.ttf"):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def _extract_frame(video, t, out_path, q=2):
    """在 t 秒处抽一张原分辨率帧。"""
    _run(["ffmpeg", "-hide_banner", "-nostats", "-loglevel", "error",
          "-ss", "%.3f" % t, "-i", video, "-frames:v", "1", "-q:v", str(q),
          "-y", out_path])


# ---------------------------------------------------------------- 抽帧策略
def scene_times(video, th, tmpdir):
    """场景变化检测：返回命中时间点列表（秒）。"""
    out = os.path.join(tmpdir, "scene")
    os.makedirs(out, exist_ok=True)
    vf = "select='gt(scene,%s)',showinfo" % th
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-loglevel", "info", "-i", video,
         "-vf", vf, "-vsync", "vfr", "-q:v", "3",
         os.path.join(out, "f_%05d.jpg")],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    times = [float(m) for m in re.findall(r"pts_time:([0-9.]+)", p.stderr or "")]
    return sorted(times)


def stable_end_times(video, sample_fps, hold, th, tmpdir):
    """稳定末帧：先按 sample_fps 抽小灰度图算帧间差，
    找出"差值持续 ≤ th 达 hold 秒"的稳定段，取每段最后一帧的时间。"""
    out = os.path.join(tmpdir, "probe")
    os.makedirs(out, exist_ok=True)
    _run(["ffmpeg", "-hide_banner", "-nostats", "-loglevel", "error", "-i", video,
          "-vf", "fps=%s,scale=160:90,format=gray" % sample_fps,
          "-q:v", "3", os.path.join(out, "p_%06d.png")])
    files = sorted(glob.glob(os.path.join(out, "p_*.png")))
    if len(files) < 2:
        return []
    diffs = []
    prev = None
    for f in files:
        arr = np.asarray(Image.open(f).convert("L"), dtype=np.float32)
        if prev is not None:
            diffs.append(float(np.mean(np.abs(arr - prev))))
        else:
            diffs.append(0.0)
        prev = arr
    step = 1.0 / float(sample_fps)
    need = max(1, int(round(hold / step)))          # 需要连续稳定的样本数
    times, run = [], 0
    for i in range(1, len(files)):
        if diffs[i] <= th:
            run += 1
        else:
            if run >= need:                          # 稳定段结束于 i-1
                times.append(i * step)
            run = 0
    if run >= need:
        times.append((len(files) - 1) * step)
    return times


def _dedupe(items, min_gap):
    """按最小间隔去重。items: [(t, prio)]，prio 越小越优先（稳定末帧=0 优先于场景帧=1）。
    间隔过近时保留优先级更高的一帧——"写满的完整板书"来自稳定末帧，不能被相邻的
    场景帧（"刚开始写"的瞬间）挤掉，否则又回到"半截板书"的老问题。"""
    its = sorted(items, key=lambda x: x[0])
    kept = []
    for t, prio in its:
        if not kept or t - kept[-1][0] >= min_gap:
            kept.append((t, prio))
        elif prio < kept[-1][1]:            # 间隔太近，但优先级更高 → 替换
            kept[-1] = (t, prio)
    return [t for t, _ in kept]


# ---------------------------------------------------------------- 抹字幕条
def erase_subtitle(img, frac):
    """把图片底部 frac 高度的一条区域涂白（默认抹视频字幕条）。"""
    w, h = img.size
    bar = int(round(h * frac))
    if bar <= 0:
        return img
    d = ImageDraw.Draw(img)
    d.rectangle([0, h - bar, w, h], fill=(255, 255, 255))
    return img


# ---------------------------------------------------------------- 拼图
def build_sheets(items, sheets_dir, grid_cols, grid_rows, thumb_w, font_ratio=0.05):
    """items: [(idx, t, path)]；生成带"序号 + 时间"标签的缩略图拼图。"""
    os.makedirs(sheets_dir, exist_ok=True)
    per = grid_cols * grid_rows
    label_h = max(22, int(thumb_w * 0.11))
    paths = []
    for s in range(0, len(items), per):
        chunk = items[s:s + per]
        # 用第一张的宽高比推算单元格高度
        im0 = Image.open(chunk[0][2])
        ar = im0.height / float(im0.width)
        cell_w = thumb_w
        cell_h = int(round(thumb_w * ar))
        sheet = Image.new("RGB",
                          (cell_w * grid_cols, (cell_h + label_h) * grid_rows),
                          (245, 245, 248))
        d = ImageDraw.Draw(sheet)
        font = _load_font(max(16, int(thumb_w * font_ratio)))
        for k, (idx, t, p) in enumerate(chunk):
            r, c = divmod(k, grid_cols)
            x = c * cell_w
            y = r * (cell_h + label_h)
            im = Image.open(p).convert("RGB").resize((cell_w, cell_h))
            sheet.paste(im, (x, y))
            mm, ss = divmod(int(t), 60)
            txt = "#%d  %02d:%02d" % (idx, mm, ss)
            d.rectangle([x, y + cell_h, x + cell_w, y + cell_h + label_h],
                        fill=(20, 40, 80))
            d.text((x + 6, y + cell_h + 2), txt, fill=(255, 255, 255), font=font)
        out = os.path.join(sheets_dir, "sheet_%02d.jpg" % (s // per + 1))
        sheet.save(out, quality=88)
        paths.append(out)
    return paths


# ---------------------------------------------------------------- 子命令
def cmd_candidates(a):
    video = a.video
    work = a.out
    cand_dir = os.path.join(work, "candidates")
    sheets_dir = os.path.join(work, "sheets")
    os.makedirs(cand_dir, exist_ok=True)
    dur, w, h = probe(video)
    print("[信息] 时长 %.0f 秒，分辨率 %dx%d" % (dur, w, h))

    with tempfile.TemporaryDirectory() as tmp:
        sc = scene_times(video, a.scene_th, tmp)
        print("[场景检测] 命中 %d 帧" % len(sc))
        st = stable_end_times(video, a.sample_fps, a.stable_hold,
                              a.stable_th, tmp)
        print("[稳定末帧] 命中 %d 帧" % len(st))
    # 稳定末帧（prio=0，拍到"写满的完整板书"）优先于场景帧（prio=1，"刚开始写"的瞬间）
    times = _dedupe([(t, 1) for t in sc] + [(t, 0) for t in st], a.min_gap)
    print("[合并去重] 候选 %d 帧（最小间隔 %.1fs）" % (len(times), a.min_gap))

    items = []
    for i, t in enumerate(times, 1):
        p = os.path.join(cand_dir, "cand_%04d.jpg" % i)
        _extract_frame(video, t, p)
        if not a.keep_subtitle:
            img = Image.open(p).convert("RGB")
            erase_subtitle(img, a.subtitle_frac)
            img.save(p, quality=92)
        items.append((i, t, p))

    # 写索引表
    csv_path = os.path.join(work, "index.csv")
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.writer(f)
        wr.writerow(["index", "time_sec", "time_hms", "file"])
        for idx, t, p in items:
            mm, ss = divmod(int(t), 60)
            hh, mm = divmod(mm, 60)
            wr.writerow([idx, "%.2f" % t, "%02d:%02d:%02d" % (hh, mm, ss),
                         os.path.relpath(p, work)])

    sheets = build_sheets(items, sheets_dir, a.grid_cols, a.grid_rows, a.thumb_w)
    print("[完成] 候选帧目录：%s" % cand_dir)
    print("[完成] 拼图：%s（共 %d 张，含序号+时间）" % (sheets_dir, len(sheets)))
    print("[完成] 索引表：%s" % csv_path)
    print("[提示] 逐张看拼图，按 skill「功能八·选帧标准」挑出要保留的序号，"
          "再用 finalize 定稿。")


def cmd_finalize(a):
    work = a.work
    cand_dir = os.path.join(work, "candidates")
    index = {}
    with open(os.path.join(work, "index.csv"), encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            index[int(row["index"])] = row
    picks = [int(x) for x in re.split(r"[,\s]+", a.picks) if x.strip()]
    dest = a.dest
    os.makedirs(dest, exist_ok=True)
    existing = [f for f in os.listdir(dest) if f.lower().endswith(".png")]
    if existing and not a.force:
        raise SystemExit("[中止] 目标目录已有 %d 个 png；确认要覆盖请加 --force"
                         % len(existing))
    mapping = []
    for n, idx in enumerate(picks, 1):
        row = index.get(idx)
        if row is None:
            print("[警告] 序号 %d 不存在，跳过" % idx)
            continue
        src = os.path.join(work, row["file"])
        img = Image.open(src).convert("RGB")
        if not a.keep_subtitle:
            erase_subtitle(img, a.subtitle_frac)
        out = os.path.join(dest, "%d.png" % n)
        img.save(out)
        mapping.append((n, idx, row["time_hms"], out))
    print("[完成] 已生成 %d 张附件图到 %s" % (len(mapping), dest))
    for n, idx, hms, out in mapping:
        print("  %d.png  ← 候选 #%d (%s)" % (n, idx, hms))
    # 落一份映射表，便于追溯
    with open(os.path.join(work, "finalize_map.csv"), "w",
              newline="", encoding="utf-8-sig") as f:
        wr = csv.writer(f)
        wr.writerow(["dest", "candidate_index", "time_hms", "path"])
        wr.writerows(mapping)


# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description="视频抽帧→拼图→定稿附件图")
    sub = ap.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("candidates", help="抽候选帧并生成拼图")
    c.add_argument("--video", required=True)
    c.add_argument("--out", required=True, help="工作目录（建议放 资料库/中间文件/图片/视频抽帧/…；切勿用 _*img 形式，会被 SessionEnd hook 自动删除）")
    c.add_argument("--scene-th", type=float, default=0.30, help="场景变化阈值 0~1")
    c.add_argument("--sample-fps", type=float, default=1.0, help="稳定检测采样帧率")
    c.add_argument("--stable-hold", type=float, default=3.0, help="稳定持续秒数")
    c.add_argument("--stable-th", type=float, default=3.0, help="帧间差阈值(0-255)")
    c.add_argument("--min-gap", type=float, default=4.0, help="候选帧最小间隔(秒)")
    c.add_argument("--grid-cols", type=int, default=4)
    c.add_argument("--grid-rows", type=int, default=3)
    c.add_argument("--thumb-w", type=int, default=460, help="拼图单元格宽(px)")
    c.add_argument("--subtitle-frac", type=float, default=0.12,
                   help="底部字幕条高度占比，默认 0.12")
    c.add_argument("--keep-subtitle", action="store_true", help="不抹字幕条")
    c.set_defaults(func=cmd_candidates)

    f = sub.add_parser("finalize", help="把选中候选定稿为 1..N.png")
    f.add_argument("--work", required=True, help="candidates 用的同一工作目录")
    f.add_argument("--picks", required=True, help="候选序号，如 3,7,12,20")
    f.add_argument("--dest", required=True, help="附件输出目录")
    f.add_argument("--subtitle-frac", type=float, default=0.12)
    f.add_argument("--keep-subtitle", action="store_true")
    f.add_argument("--force", action="store_true", help="允许覆盖已有 png")
    f.set_defaults(func=cmd_finalize)

    a = ap.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
