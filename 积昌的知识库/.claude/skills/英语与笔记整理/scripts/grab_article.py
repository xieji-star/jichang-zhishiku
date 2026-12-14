#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""grab_article.py —— 英语旁批笔记「⓪ 范文原文自动截取」入口脚本

作用：给定一条英语网课纪要（.md，frontmatter 里有 url / bvid）或直接的视频链接，
      自动完成「下载视频 → 场景变化/稳定帧抽候选 → 生成带序号+时间戳的拼图」，
      产出交给 Claude 逐张审阅，挑出「范文原文页面」的候选序号。

用法：
  python grab_article.py "<纪要.md 路径>"                  # 自动从 frontmatter 读 url
  python grab_article.py "https://www.bilibili.com/video/BVxxxx/"   # 直接给链接
  python grab_article.py "<纪要.md>" --section "08:00-20:00"        # 只下载该时间段（快、稳）
  python grab_article.py "<纪要.md>" --height 1080                  # 想要更高清（默认 720）

产物（默认放在 知识库/资料库/中间文件/图片/视频抽帧/<名字>/）：
  video_<full|时间段>_<清晰度>.mp4   下载/剪出的源视频（同名 .done 标记完成，重跑自动跳过）
  candidates/cand_0001.jpg …         逐帧候选
  sheets/sheet_01.jpg …              4×3 拼图（每格带序号 + 时间戳）

下一步（由 Claude 执行，见 SKILL.md「⓪ 范文原文自动截取」）：
  1. 逐张读 sheets/sheet_*.jpg，挑出显示「范文原文页面」的候选序号；
  2. python <文档转换+排版>/scripts/video_frames.py finalize \
       --work <本脚本输出的工作目录> --picks 3,7,12 --dest <工作目录>/article
  3. 逐张读 article/1.png … N.png，把原文逐行拼接完整，再进入 ① 读材料。

注意：工作目录**绝不能**取成 `_xxx_img` 形式——知识库 SessionEnd 清理 hook 会全库删除 `_*img` 文件夹。
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ("utf-8", "utf8"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

VIDEO_EXTS = (".mp4", ".mkv", ".webm", ".flv")
VIDEO_STEM = "video"


def _vault_root() -> Path:
    """从本文件向上找到 .claude 目录，其父目录即知识库根。"""
    for p in Path(__file__).resolve().parents:
        if p.name == ".claude" and (p / "skills").is_dir():
            return p.parent
    return Path(__file__).resolve().parents[4]


VAULT = _vault_root()
VIDEO_FRAMES = VAULT / ".claude" / "skills" / "文档转换+排版" / "scripts" / "video_frames.py"
FRAME_ROOT = VAULT / "资料库" / "中间文件" / "图片" / "视频抽帧"


def fail(msg: str, code: int = 1):
    print("ERROR: " + msg, file=sys.stderr)
    sys.exit(code)


def run_or_fail(cmd, fail_msg: str, env=None):
    print("[执行] " + " ".join(str(c) for c in cmd))
    r = subprocess.run(cmd, env=env)
    if r.returncode != 0:
        fail(fail_msg % r.returncode)


def fm_fields(text: str, keys):
    """从 YAML frontmatter 里粗读若干字符串字段，返回 {key: value}。"""
    m = re.search(r"^---\s*\n(.*?)\n---\s*$", text, re.S | re.M)
    if not m:
        return {}
    fm = m.group(1)
    out = {}
    for key in keys:
        mm = re.search(r"^%s\s*:\s*[\"']?([^\"'\n]+)[\"']?\s*$" % re.escape(key), fm, re.M)
        if mm:
            out[key] = mm.group(1).strip()
    return out


def resolve_source(src: str):
    """输入可以是 .md 纪要路径，也可以是视频链接。返回 (url, 工作目录名)。"""
    p = Path(src)
    if p.exists() and p.suffix.lower() == ".md":
        with p.open(encoding="utf-8", errors="ignore") as f:
            fields = fm_fields(f.read(16384), ("url", "bvid"))
        url = fields.get("url")
        if not url:
            bvid = fields.get("bvid")
            if not bvid:
                fail("纪要 %s 的 frontmatter 里既没有 url 也没有 bvid。" % p.name)
            url = "https://www.bilibili.com/video/%s/" % bvid
        return url, (fields.get("bvid") or p.stem)
    if src.startswith("http://") or src.startswith("https://"):
        m = re.search(r"(BV[0-9A-Za-z]{10})", src)
        if m:
            return src, m.group(1)
        tail = urlparse(src).path.rstrip("/").rsplit("/", 1)[-1]
        return src, (tail or "video")
    fail("参数既不是已存在的 .md 纪要，也不是 http(s) 链接：%s" % src)


def find_ffmpeg() -> Path:
    exe = shutil.which("ffmpeg")
    if exe:
        return Path(exe)
    for cand in (r"D:\ffmpeg\bin\ffmpeg.exe",):
        if Path(cand).exists():
            return Path(cand)
    fail("找不到 ffmpeg（yt-dlp 合并音视频、抽帧脚本都要用）。请把 D:\\ffmpeg\\bin 加入 PATH。")


def ffmpeg_env(ffmpeg: Path):
    """把 ffmpeg 所在目录并入 PATH，让 video_frames.py 裸调的 ffmpeg/ffprobe 也能找到。"""
    env = os.environ.copy()
    env["PATH"] = str(ffmpeg.parent) + os.pathsep + env.get("PATH", "")
    return env


def safe_name(s: str) -> str:
    s = re.sub(r'[\\/:*?"<>|]', "_", s)
    return s.strip(" ._")[:80] or "video"


def cache_video(work: Path, section, height: int) -> Path:
    """缓存名带 时间段 + 清晰度 指纹，避免换了 --section/--height 却误用旧视频。"""
    sec = re.sub(r"[^0-9A-Za-z]+", "-", section).strip("-") if section else "full"
    return work / ("%s_%s_%d.mp4" % (VIDEO_STEM, sec, height))


def download(url: str, work: Path, height: int, section, ffmpeg: Path, cookies) -> Path:
    video = cache_video(work, section, height)
    done = video.with_suffix(".done")
    if video.exists() and done.exists() and video.stat().st_size > 1024 * 1024:
        print("[跳过] 已存在视频：%s（%.1f MB）" % (video, video.stat().st_size / 1048576))
        return video

    dl = work / "_dl"
    if dl.exists():
        shutil.rmtree(dl, ignore_errors=True)
    dl.mkdir(parents=True)

    cmd = [
        "yt-dlp",
        "-f", "bv*[height<=%d]+ba/b[height<=%d]/b" % (height, height),
        "--merge-output-format", "mp4",
        "--ffmpeg-location", str(ffmpeg),
        "--no-playlist",
        "--retries", "5",
        "--fragment-retries", "5",
        "-o", str(dl / (VIDEO_STEM + ".%(ext)s")),
    ]
    if section:
        cmd += ["--download-sections", "*" + section, "--force-keyframes-at-cuts"]
    if cookies:
        cmd += ["--cookies", cookies]
    cmd.append(url)
    run_or_fail(cmd, "yt-dlp 下载失败（退出码 %d）。若为登录/风控限制，可加 --cookies <cookies.txt> 后重跑。")

    got = [x for x in dl.iterdir() if x.suffix.lower() in VIDEO_EXTS and x.stat().st_size > 0]
    if not got:
        fail("下载结束但没找到视频文件，请检查：%s" % dl)
    g = max(got, key=lambda x: x.stat().st_size)
    if video.exists():
        video.unlink()
    g.replace(video)
    done.write_text("section=%s\nheight=%d\n" % (section or "full", height), encoding="utf-8")
    shutil.rmtree(dl, ignore_errors=True)
    print("[完成] 视频：%s（%.1f MB）" % (video, video.stat().st_size / 1048576))
    return video


def extract(video: Path, work: Path, args, env):
    # 清掉上一轮生成的候选与拼图，避免重跑后帧数变少却残留旧图
    for sub in ("candidates", "sheets"):
        shutil.rmtree(work / sub, ignore_errors=True)

    cmd = [sys.executable, str(VIDEO_FRAMES), "candidates", "--video", str(video), "--out", str(work)]
    passthrough = (
        ("--scene-th", args.scene_th),
        ("--sample-fps", args.sample_fps),
        ("--stable-hold", args.stable_hold),
        ("--min-gap", args.min_gap),
    )
    for flag, val in passthrough:
        if val is not None:
            cmd += [flag, str(val)]
    if args.keep_subtitle:
        cmd.append("--keep-subtitle")
    run_or_fail(cmd, "video_frames.py candidates 失败（退出码 %d）。", env=env)

    sheets = sorted((work / "sheets").glob("sheet_*.jpg"))
    if not sheets:
        fail("没有生成拼图，请检查抽帧日志。")
    print()
    print("=" * 62)
    print("下一步：逐张阅读下面的拼图，挑出显示「范文原文页面」的候选序号")
    for s in sheets:
        print("  " + str(s))
    print()
    print("挑好后执行：")
    print('  python "%s" finalize --work "%s" --picks 3,7,12 --dest "%s/article"'
          % (VIDEO_FRAMES, work, work))
    print("=" * 62)


def main():
    ap = argparse.ArgumentParser(description="英语网课视频 → 范文原文页面候选帧")
    ap.add_argument("source", help="纪要 .md 路径（读 frontmatter 的 url）或视频链接")
    ap.add_argument("--work", help="工作目录（默认为 资料库/中间文件/图片/视频抽帧/<名字>）")
    ap.add_argument("--section", help='只下载该时间段，如 "08:00-20:00"（留空=整段）')
    ap.add_argument("--height", type=int, default=720, help="下载清晰度上限，默认 720")
    ap.add_argument("--cookies", help="yt-dlp cookies.txt（遇到登录/风控限制时用）")
    ap.add_argument("--scene-th", type=float, help="场景变化阈值，透传 video_frames.py（默认沿用其值）")
    ap.add_argument("--sample-fps", type=float, help="稳定帧采样帧率（默认沿用 video_frames.py）")
    ap.add_argument("--stable-hold", type=float, help="稳定持续秒数（默认沿用 video_frames.py）")
    ap.add_argument("--min-gap", type=float, help="候选帧最小间隔秒数（默认沿用 video_frames.py）")
    ap.add_argument("--keep-subtitle", action="store_true", help="保留底部字幕条（默认抹掉）")
    args = ap.parse_args()

    if not VIDEO_FRAMES.exists():
        fail("找不到抽帧脚本：%s" % VIDEO_FRAMES)

    url, name = resolve_source(args.source)
    work = Path(args.work) if args.work else FRAME_ROOT / safe_name(name)
    work.mkdir(parents=True, exist_ok=True)
    print("[目标] %s" % url)
    print("[工作目录] %s" % work)

    ffmpeg = find_ffmpeg()
    env = ffmpeg_env(ffmpeg)
    video = download(url, work, args.height, args.section, ffmpeg, args.cookies)
    extract(video, work, args, env)


if __name__ == "__main__":
    main()
