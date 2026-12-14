# -*- coding: utf-8 -*-
"""
英语与笔记整理 · 场景生成引擎
============================================
把「范文（逐句） + 纪要批注（语法点Ｇ / 单词联想记忆Ｗ）」排版成 exalidraw 场景：

  · 纵向 A4，左右各留约 3cm 装订边距（内容不贴边，方便打印装订）
  · 范文：印刷体（fontFamily=2）、黑色 `#000000`、大行距（EN_LH）
  · 批注：手写体（fontFamily=1），按性质分两块、两种颜色
       蓝＝语法点（时态/非谓语/句型/长难句拆解…）
       红＝单词联想记忆（词义辨析/词性/还原/词根词缀/联想例/原文用法…）
  · 词条格式：首行「· 词条　〔词性〕」；次行「义：…」；其后按序跟补充行
  · 由一个词引申／派生的若干词或义项 → 用「一整条花括号」箍住、自上而下编号分点
  · 批注里的英文一律转 Unicode 数学斜体（Excalidraw 无 italic 属性，只能靠字形）

输入：content.json（另见 references/content-schema.md）
输出（写到 --outdir，默认当前目录）：
  _chars.json            字符清单（供真实字宽测量）
  _exr_pages/page_k.excalidraw   逐页场景（供渲染成 PNG）
  _scene_combined.json   合并场景（供生成 .excalidraw.md）
  _pages_meta.json       文本元素清单（供 .excalidraw.md 的 Text Elements 段）

两趟用法：
  第 1 趟（无 _charmetrics.json）→ 用估算字宽排版，同时吐出 _chars.json
  量宽：uv run python <Excalidraw图表>/references/_measure_chars.py _chars.json _charmetrics.json
  第 2 趟（有 _charmetrics.json）→ 用真实字宽重排，得到最终场景
"""
import argparse
import json
import os
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ---------------- 几何常量（场景像素；exportToSvg 额外加 10px 边距 -> PNG = 场景 + 20） ----------------
PAGE_W, PAGE_H = 1280, 1819
MX = 176                      # 左右内容边距：176 + 10 = 186px = 3.0cm
MY_TOP, MY_BOT = 140, 140
CONTENT_L = MX
CONTENT_W = PAGE_W - 2 * MX   # 928
CONTENT_TOP = MY_TOP
CONTENT_BOT = PAGE_H - MY_BOT # 1679
PAGE_GAP = 100

EN_FS, EN_LH = 31, 4.25       # 范文（印刷体 fontFamily=2）· 行距 4.25 ≈ 21.6mm，大行距便于旁批
AN_FS, AN_LH = 23, 1.75       # 批注条目（手写体 fontFamily=1）
LABEL_FS, LABEL_LH = 26, 1.3  # 板块标题（语法点 / 单词联想记忆）
TITLE_FS, TITLE_LH = 42, 1.3
SUB_FS, SUB_LH = 24, 1.4
NOTE_FS, NOTE_LH = 19, 1.6
CONT_FS, CONT_LH = 20, 1.4
FOOTER_FS = 18
FOOTER_Y = 1730

BLOCK_PAD_X = 22              # 板块左右内边距
BLOCK_PAD_TOP = 12            # 板块上内边距
BLOCK_PAD_BOT = 14            # 板块下内边距
LABEL_GAP = 8                 # 标题与首条之间
ITEM_GAP_INNER = 8            # 板块内条目间距
BLOCK_GAP = 10                # 板块之间
SENT_GAP = 26
BRACE_W = 30                  # 花括号宽度（一整条左花括号，尖角朝左）
BRACE_GAP = 16                # 花括号与编号条目之间的间距

C_TITLE = "#153a6b"
C_SUB   = "#4a6785"
C_EN    = "#000000"   # 范文：黑色（黑色留给范文）
C_NOTE  = "#5f6b7a"
# 语法点（蓝）
C_G  = "#1a5fb4"
# 单词联想记忆（红）
C_W  = "#b03a2e"
# 其他
C_CONT = "#9aa5b1"
C_DIV  = "#dde5ef"
C_FOOT = "#94a3b5"

# ---------------- 字宽（优先使用 _charmetrics.json 实测值，否则用估算） ----------------
NARROW = set("iljItfr.,:;'\"!|()[]{}/\\-")
WIDE = set("mwMW@")
UPPER = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

_METRICS = {}
SAFETY = 1.004

# ---------------- 批注英文 → Unicode 数学斜体 ----------------
_MATH_ITAL_A = 0x1D434     # 数学斜体大写 A
_MATH_ITAL_a = 0x1D44E     # 数学斜体小写 a

def mit(s):
    """把 ASCII 字母换成 Unicode 数学斜体字母；非字母（中文/数字/标点）原样保留。
       注意：小写 h 在数学斜体区有缺口（U+1D455 未分配），按 Unicode 惯例改用 U+210E。"""
    out = []
    for ch in str(s):
        o = ord(ch)
        if 65 <= o <= 90:
            out.append(chr(_MATH_ITAL_A + o - 65))
        elif 97 <= o <= 122:
            out.append("ℎ" if ch == "h" else chr(_MATH_ITAL_a + o - 97))
        else:
            out.append(ch)
    return "".join(out)

def _latinish(o):
    """判断码点是否算「西文词内字符」：除 ASCII 外，数学字母数字区（U+1D400–U+1D7FF）也算。
       不加这条：wrap() 会把斜体英文逐字母切开（按汉字处理），char_w() 会按汉字宽估算。"""
    return o < 0x2E80 or 0x1D400 <= o <= 0x1D7FF

def char_w(ch, fs, fam):
    tbl = _METRICS.get(f"{fs}|{fam}")
    if tbl is not None and ch in tbl:
        return tbl[ch] * SAFETY
    o = ord(ch)
    if 0x1D400 <= o <= 0x1D7FF:      # 数学斜体字母：按普通西文字母估宽
        return fs * 0.56 * (1.08 if fam == 1 else 1.0)
    if o >= 0x2E80:
        return fs * 1.0
    if ch == ' ':
        return fs * 0.29
    if ch in NARROW:
        return fs * 0.32
    if ch in WIDE:
        return fs * 0.92
    if ch in UPPER:
        return fs * 0.70
    w = fs * 0.56
    if fam == 1:
        w *= 1.08
    return w

def text_w(s, fs, fam):
    return sum(char_w(c, fs, fam) for c in s)

def wrap(text, fs, maxw, fam):
    out = []
    for para in text.split("\n"):
        if para == "":
            out.append("")
            continue
        toks, buf = [], ""
        for ch in para:
            if ch == ' ':
                if buf:
                    toks.append(buf); buf = ""
                toks.append(" ")
            elif not _latinish(ord(ch)):
                if buf:
                    toks.append(buf); buf = ""
                toks.append(ch)
            else:
                buf += ch
        if buf:
            toks.append(buf)
        line, lw = "", 0.0
        for tk in toks:
            tw = text_w(tk, fs, fam)
            if lw + tw > maxw and line.strip() != "":
                out.append(line.rstrip())
                line, lw = "", 0.0
                if tk == " ":
                    continue
            line += tk
            lw += tw
        out.append(line.rstrip())
    return out

# ---------------- 元素工厂 ----------------
_uid = {"t": 1000, "r": 2000, "l": 3000}

def nid(kind):
    _uid[kind] += random.randint(2, 5)
    return f"{kind}{_uid[kind]}"

def base(seed=None):
    s = seed if seed is not None else random.randint(1, 2**31)
    return dict(angle=0, seed=s, version=1, versionNonce=random.randint(1, 2**31),
                isDeleted=False, groupIds=[], boundElements=None, link=None,
                locked=False, opacity=100, fillStyle="solid", strokeStyle="solid",
                roughness=0)

def text_el(x, y, lines, fs, fam, color, align="left", lh=1.25, width=None):
    txt = "\n".join(lines)
    if width is None:
        width = max((text_w(l, fs, fam) for l in lines), default=1)
    width = max(width, 1)
    h = len(lines) * fs * lh
    d = base()
    d.update(type="text", id=nid("t"), x=round(x, 1), y=round(y, 1),
             width=round(width, 1), height=round(h, 1),
             text=txt, originalText=txt, fontSize=fs, fontFamily=fam,
             textAlign=align, verticalAlign="top", strokeColor=color,
             backgroundColor="transparent", strokeWidth=1, containerId=None,
             lineHeight=lh)
    return d

def rect_el(x, y, w, h, stroke, bg, sw=1, rounded=True):
    d = base()
    d.update(type="rectangle", id=nid("r"), x=round(x, 1), y=round(y, 1),
             width=round(w, 1), height=round(h, 1),
             strokeColor=stroke, backgroundColor=bg, strokeWidth=sw)
    if rounded:
        d["roundness"] = {"type": 3}
    return d

def line_el(x, y, w, stroke, sw=1):
    d = base()
    d.update(type="line", id=nid("l"), x=round(x, 1), y=round(y, 1),
             width=round(w, 1), height=0, strokeColor=stroke,
             backgroundColor="transparent", strokeWidth=sw,
             points=[[0, 0], [round(w, 1), 0]])
    return d

def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0],
            u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1])

def brace_points(w, h, n=40):
    """一整条「左花括号」的折线点：上端在右、尖端朝左位于竖直中点、下端在右。
       用两段三次贝塞尔拟合（上半 + 镜像下半），尖角处两端切线相反 → 形成尖点。"""
    xr, xl, ym = w, 0.0, h / 2.0
    P = [(xr, 0.0), (xr - 0.15*w, ym*0.55), (xl + 0.55*w, ym), (xl, ym)]
    Q = [(xl, ym), (xl + 0.55*w, ym), (xr - 0.15*w, h - ym*0.55), (xr, h)]
    return [_bez(*P, i/n) for i in range(n + 1)] + [_bez(*Q, i/n) for i in range(1, n + 1)]

def brace_el(x, y, w, h, color, sw=2.5):
    """把整条花括号画成一个 line 元素（折线拟合，视觉上是一条平滑曲线）。"""
    d = base()
    pts = brace_points(w, h)
    d.update(type="line", id=nid("l"), x=round(x, 1), y=round(y, 1),
             width=round(w, 1), height=round(h, 1), strokeColor=color,
             backgroundColor="transparent", strokeWidth=sw,
             points=[[round(px, 1), round(py, 1)] for px, py in pts])
    return d

# ---------------- 内容装载 ----------------
# content.json 结构（详见 references/content-schema.md）：
# {
#   "title": "...", "subtitle": "...", "note": "...",
#   "label_g": "语法点", "label_w": "单词联想记忆",
#   "footer": "第 {i} / {n} 页　·　<标题>",
#   "sentences": [
#     {"text": "范文原句…", "items": [
#        {"tag": "W", "term": "order", "pos": "v. · n.", "meaning": "…",
#         "extra": ["补充行1", {"brace": ["条目1", "条目2"]}, "补充行2"]},
#        {"tag": "G", "term": "长难句框架", "pos": "", "meaning": "…", "extra": ["…"]}
#     ]}
#   ]
# }
# extra 里每个元素：字符串＝普通补充行；{"brace":[...]}＝用一整条花括号箍住的编号分点。

def item_pieces(it):
    """把一条批注拆成排版片段。返回 [('text', 文本) | ('brace', [条目, ...]), ...]。
       批注里的英文一律转 Unicode 数学斜体（mit），中文/数字/标点不动。"""
    term, pos, mn = it["term"], it.get("pos", ""), it["meaning"]
    head = f"· {term}"
    if pos:
        head += f"　〔{pos}〕"
    pieces = [("text", mit(head + "\n" + f"义：{mn}"))]
    buf = []
    for x in it.get("extra", []):
        if isinstance(x, dict) and "brace" in x:
            if buf:
                pieces.append(("text", mit("\n".join(buf)))); buf = []
            pieces.append(("brace", [str(s) for s in x["brace"]]))
        else:
            buf.append(str(x))
    if buf:
        pieces.append(("text", mit("\n".join(buf))))
    return pieces

def piece_wrap(piece, maxw):
    """把一个排版片段折成若干行（供测高与渲染）。brace 片段的条目整体左缩进一个花括号宽度。"""
    kind, payload = piece
    if kind == "text":
        return wrap(payload, AN_FS, maxw, 1)
    txt = "\n".join(mit(f"{i}. {s}") for i, s in enumerate(payload, 1))
    return wrap(txt, AN_FS, maxw - (BRACE_W + BRACE_GAP), 1)

# ---------------- 排版 ----------------
def _new_page_obj():
    """新建一页，首个元素固定为整页白底（决定导出边界 = A4 比例，保证装订留白）。"""
    return {"rects": [rect_el(0, 0, PAGE_W, PAGE_H, "#e6ebf2", "#ffffff", rounded=False)],
            "lines": [], "texts": []}

def layout(content):
    TITLE = content["title"]
    SUBTITLE = content.get("subtitle", "")
    NOTE = content.get("note", "")
    LABEL_G = content.get("label_g", "语法点")
    LABEL_W = content.get("label_w", "单词联想记忆")
    CONT_TEXT = content.get("cont_text", "（承接上页 · 同一句的批注）")
    SENTENCES = [(s["text"], s.get("items", [])) for s in content["sentences"]]

    pages = [_new_page_obj()]
    state = {"pi": 0, "y": CONTENT_TOP}

    def cur():
        return pages[state["pi"]]

    def new_page():
        pages.append(_new_page_obj())
        state["pi"] = len(pages) - 1
        state["y"] = CONTENT_TOP

    # ---- 页眉（第 1 页）
    y = state["y"]
    cur()["texts"].append(text_el(MX, y, [TITLE], TITLE_FS, 2, C_TITLE, lh=TITLE_LH))
    y += TITLE_FS * TITLE_LH + 8
    if SUBTITLE:
        cur()["texts"].append(text_el(MX, y, [SUBTITLE], SUB_FS, 2, C_SUB, lh=SUB_LH))
        y += SUB_FS * SUB_LH + 12
    if NOTE:
        nl = wrap(NOTE, NOTE_FS, CONTENT_W, 1)
        cur()["texts"].append(text_el(MX, y, nl, NOTE_FS, 1, C_NOTE, lh=NOTE_LH))
        y += len(nl) * NOTE_FS * NOTE_LH + 14
    cur()["lines"].append(line_el(MX, y, CONTENT_W, C_DIV, 2))
    y += 24
    state["y"] = y

    LABEL_H = LABEL_FS * LABEL_LH
    ITEM_W = CONTENT_W - 2 * BLOCK_PAD_X
    BLOCK_HEAD = BLOCK_PAD_TOP + LABEL_H + LABEL_GAP

    def cont_marker():
        cur()["texts"].append(text_el(MX, state["y"], [CONT_TEXT], CONT_FS, 1, C_CONT, lh=CONT_LH))
        state["y"] += CONT_FS * CONT_LH + BLOCK_GAP

    def place_block(tag, items):
        """一个批注板块：板块标题 + 若干词条；放不下时自然续页。"""
        color, label = (C_G, LABEL_G) if tag == "G" else (C_W, LABEL_W)
        laid = []                       # 每项：{"ls": 行列表, "h": 高度, "brace": bool}
        for it in items:
            for piece in item_pieces(it):
                ls = piece_wrap(piece, ITEM_W)
                laid.append({"ls": ls, "h": len(ls) * AN_FS * AN_LH,
                             "brace": piece[0] == "brace"})
        i, seg, fresh = 0, 0, False
        while i < len(laid):
            avail = CONTENT_BOT - state["y"]
            j, used = i, BLOCK_HEAD
            while j < len(laid):
                add = laid[j]["h"] + (ITEM_GAP_INNER if j > i else 0)
                if used + add + BLOCK_PAD_BOT <= avail:
                    used += add
                    j += 1
                else:
                    break
            if j == i:                      # 当前页连一条都放不下
                if fresh:                   # 刚换的新页还放不下 → 兜底强制放一条，防死循环
                    j = i + 1
                    used = BLOCK_HEAD + laid[i]["h"] + BLOCK_PAD_BOT
                else:
                    new_page(); cont_marker(); seg += 1; fresh = True
                    continue
            h = used + BLOCK_PAD_BOT
            top = state["y"]
            # 【已按要求去掉批注外框】如需重新加回描边/底色，在此处追加 rect_el(MX, top, CONTENT_W, h, ln, bg)
            lab = label if seg == 0 else label + "（续）"
            cur()["texts"].append(text_el(MX + BLOCK_PAD_X, top + BLOCK_PAD_TOP,
                                          [lab], LABEL_FS, 1, color, lh=LABEL_LH))
            yy = top + BLOCK_HEAD
            for k in range(i, j):
                if k > i:
                    yy += ITEM_GAP_INNER
                e = laid[k]
                if e["brace"]:
                    # 一整条花括号箍住整列编号条目
                    cur()["lines"].append(brace_el(
                        MX + BLOCK_PAD_X, yy + 3, BRACE_W, max(e["h"] - 6, 8), color))
                    cur()["texts"].append(text_el(
                        MX + BLOCK_PAD_X + BRACE_W + BRACE_GAP, yy, e["ls"],
                        AN_FS, 1, color, lh=AN_LH, width=ITEM_W - BRACE_W - BRACE_GAP))
                else:
                    cur()["texts"].append(text_el(
                        MX + BLOCK_PAD_X, yy, e["ls"], AN_FS, 1, color,
                        lh=AN_LH, width=ITEM_W))
                yy += e["h"]
            state["y"] = top + h + BLOCK_GAP
            i = j
            fresh = False
            if i < len(laid):
                new_page(); cont_marker(); seg += 1; fresh = True

    for si, (sent, items) in enumerate(SENTENCES):
        g_items = [it for it in items if it.get("tag") == "G"]
        w_items = [it for it in items if it.get("tag") == "W"]
        blocks = []
        if g_items:
            blocks.append(("G", g_items))
        if w_items:
            blocks.append(("W", w_items))

        en_lines = wrap(sent, EN_FS, CONTENT_W, 2)
        en_h = len(en_lines) * EN_FS * EN_LH

        # 整句预检：至少保证「范文 + 首板块首片段」同页
        if blocks:
            first_ls = piece_wrap(item_pieces(blocks[0][1][0])[0], ITEM_W)
            first_block_min = BLOCK_HEAD + len(first_ls) * AN_FS * AN_LH + BLOCK_PAD_BOT
        else:
            first_block_min = 0
        head_h = 0 if si == 0 else 18
        if state["y"] + head_h + en_h + SENT_GAP + first_block_min > CONTENT_BOT:
            new_page()
            head_h = 0

        if si != 0 and head_h:
            state["y"] += 8
            cur()["lines"].append(line_el(MX, state["y"], CONTENT_W, C_DIV, 1))
            state["y"] += 18

        # 范文句（印刷体 · 黑色）
        cur()["texts"].append(text_el(MX, state["y"], en_lines, EN_FS, 2, C_EN, lh=EN_LH))
        state["y"] += en_h + SENT_GAP

        for tag, its in blocks:
            place_block(tag, its)
        state["y"] += 4

    return pages, TITLE

# ---------------- 主流程 ----------------
def main():
    ap = argparse.ArgumentParser(description="英语与笔记整理 · 场景生成引擎")
    ap.add_argument("content", help="content.json 路径")
    ap.add_argument("--outdir", default=".", help="输出目录（默认当前目录）")
    ap.add_argument("--metrics", default=None, help="字宽表 _charmetrics.json（默认 <outdir>/_charmetrics.json）")
    args = ap.parse_args()

    global _METRICS
    outdir = os.path.abspath(args.outdir)
    os.makedirs(outdir, exist_ok=True)

    mpath = args.metrics or os.path.join(outdir, "_charmetrics.json")
    if os.path.exists(mpath):
        with open(mpath, encoding="utf-8") as f:
            _METRICS = json.load(f)
        print(f"[OK] 载入实测字宽：{mpath}（{len(_METRICS)} 组字号/字体）")
    else:
        print(f"[提示] 未找到字宽表 {mpath} → 先用估算字宽排版（第 1 趟）")

    with open(args.content, encoding="utf-8") as f:
        content = json.load(f)

    pages, TITLE = layout(content)
    NPAGES = len(pages)

    # ---------------- 页脚（页码） ----------------
    footer_tpl = content.get("footer", "第 {i} / {n} 页　·　" + TITLE)
    for i, pg in enumerate(pages):
        lab = footer_tpl.replace("{i}", str(i + 1)).replace("{n}", str(NPAGES))
        pg["texts"].append(text_el(MX, FOOTER_Y, [lab], FOOTER_FS, 2, C_FOOT, lh=1.3))

    # ---------------- 输出：字符清单（供实测真实字宽） ----------------
    _COMBOS = sorted({(TITLE_FS, 2), (SUB_FS, 2), (NOTE_FS, 1), (EN_FS, 2),
                      (AN_FS, 1), (FOOTER_FS, 2), (LABEL_FS, 1), (CONT_FS, 1)})
    _charset = set()

    def _add(s):
        for ch in str(s):
            _charset.add(ch)

    _add(content["title"]); _add(content.get("subtitle", "")); _add(content.get("note", ""))
    for _s in content["sentences"]:
        _add(_s["text"])
        for _it in _s.get("items", []):
            for _kind, _payload in item_pieces(_it):
                if _kind == "text":
                    _add(_payload)
                else:
                    for _i, _st in enumerate(_payload, 1):
                        _add(mit(f"{_i}. {_st}"))
    _add(content.get("label_g", "语法点")); _add(content.get("label_w", "单词联想记忆"))
    _add(content.get("label_g", "语法点") + "（续）"); _add(content.get("label_w", "单词联想记忆") + "（续）")
    _add(content.get("cont_text", "（承接上页 · 同一句的批注）"))
    _add(footer_tpl.replace("{i}", "1").replace("{n}", str(NPAGES)))
    import string as _string
    _add(_string.ascii_letters + _string.digits + _string.punctuation + " ")
    _charset.discard("\n")
    with open(os.path.join(outdir, "_chars.json"), "w", encoding="utf-8") as f:
        json.dump({"combos": [{"fs": a, "fam": b} for a, b in _COMBOS],
                   "chars": sorted(_charset)}, f, ensure_ascii=False)
    print(f"[OK] 字符清单：{len(_charset)} 个唯一字符 × {len(_COMBOS)} 种字号/字体 -> _chars.json")

    # ---------------- 输出：逐页场景 ----------------
    OUT = os.path.join(outdir, "_exr_pages")
    os.makedirs(OUT, exist_ok=True)
    for i, pg in enumerate(pages):
        els = pg["rects"] + pg["lines"] + pg["texts"]
        scene = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
                 "elements": els,
                 "appState": {"theme": "light", "viewBackgroundColor": "#ffffff",
                              "exportBackground": True, "exportWithDarkMode": False},
                 "files": {}}
        with open(os.path.join(OUT, f"page_{i+1}.excalidraw"), "w", encoding="utf-8") as f:
            json.dump(scene, f, ensure_ascii=False)
    print(f"[OK] 逐页场景已生成：{NPAGES} 页 -> {OUT}/")

    # ---------------- 输出：合并场景（供 .excalidraw.md） ----------------
    comb = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
            "elements": [], "appState": {"theme": "light", "viewBackgroundColor": "#ffffff",
            "exportBackground": True, "exportWithDarkMode": False}, "files": {}}
    order = []
    for i, pg in enumerate(pages):
        dy = i * (PAGE_H + PAGE_GAP)
        for el in pg["rects"] + pg["lines"] + pg["texts"]:
            e = dict(el)
            e["y"] = round(e["y"] + dy, 1)
            comb["elements"].append(e)
            if e["type"] == "text":
                order.append(e)

    with open(os.path.join(outdir, "_scene_combined.json"), "w", encoding="utf-8") as f:
        json.dump(comb, f, ensure_ascii=False)

    with open(os.path.join(outdir, "_pages_meta.json"), "w", encoding="utf-8") as f:
        json.dump({"npages": NPAGES, "texts": [{"id": e["id"], "text": e["text"]} for e in order]},
                  f, ensure_ascii=False)

    print(f"[OK] 合并场景：{len(comb['elements'])} 个元素，{len(order)} 个文本元素")
    print(f"[OK] 内容区 x∈[{CONTENT_L},{CONTENT_L+CONTENT_W}]  y∈[{CONTENT_TOP},{CONTENT_BOT}]  (页 {PAGE_W}x{PAGE_H})")


if __name__ == "__main__":
    main()
