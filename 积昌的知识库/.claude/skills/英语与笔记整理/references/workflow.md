# 完整分步操作 + 命令 + 排查

**第一次做先从头读一遍。** 全流程 6 步（另含可选的「第 0.5 步：从视频自动截取范文原文」——只在没有现成范文图时走），命令按「工作目录 + skill 目录」两种路径书写，照抄改路径即可。

约定记号：

- `<KB>` = 知识库根目录 `D:\积昌的知识库`
- `<SKILL>` = 本 skill 目录 `<KB>\.claude\skills\英语与笔记整理`
- `<EXR>` = 渲染引擎目录 `<KB>\.claude\skills\Excalidraw图表\references`
- `<WORK>` = 本次工作目录（放中间产物；建议 `资料库/中间文件/` 下自建子目录，如 `<KB>\资料库\中间文件\英语笔记\`）
- `<OUT>` = 成品落盘目录（如 `总结好的大纲以及笔记/学校/课程/英语/`）
- **落盘命名规则（默认硬性）**：成品以**真实文件夹**落盘，**文件夹名 = 文档名 = 原纪要文件名（去 `.md`、保留完整前缀与全部特殊字符）**。详见「第 6 步 · 落盘」。

> 环境：Windows + bash（Git Bash）；Python 用 `python`；`<EXR>` 下的量宽/渲染脚本走 `uv run`（自带 .venv 与 Chromium）。控制台是 GBK，脚本已各自 `sys.stdout.reconfigure(encoding="utf-8")`。

---

## 第 0 步：准备

```bash
cd "<KB>"
mkdir -p "<WORK>"
# 确认渲染环境就绪（一次即可）
ls "<EXR>"           # 应有 render_excalidraw.py / _measure_chars.py / .venv
```

覆盖已有成品前，先把旧成品**复制备份**（备份放在同一目标文件夹内即可）：

```bash
cp "<OUT>/<纪要名>/<纪要名>.pdf"          "<OUT>/<纪要名>/<纪要名>_备份$(date +%Y%m%d).pdf"
cp "<OUT>/<纪要名>/<纪要名>.excalidraw.md" "<OUT>/<纪要名>/<纪要名>_备份$(date +%Y%m%d).excalidraw.md"
```

---

## 第 0.5 步：范文原文自动截取（硬性触发：纪要含视频链接时必做，无需用户截图）

**只要纪要里出现视频**——frontmatter 有 `url` / `bvid`，或正文里给了视频链接——就**必须走本步**：自己按链接定位原视频、下载抽帧、拼出原文。用户只发一份纪要（哪怕没有任何范文图/范文文件）时，直接开工，**不要回复「请补发原文图片」**。

- 只有 `bvid`：拼 `https://www.bilibili.com/video/<bvid>/`；
- 连 `bvid` 都没有但有视频标题：用标题在当前平台搜索定位原视频；
- 仍定位不到：才停下来问用户。

### ① 下载 + 抽候选帧 + 拼图

```bash
cd "<KB>"
python ".claude/skills/英语与笔记整理/scripts/grab_article.py" "<纪要.md>"
# 只看某一段（推荐）：先翻纪要「字幕」里范文出现的时间段，只下那几分钟，快且稳
python ".claude/skills/英语与笔记整理/scripts/grab_article.py" "<纪要.md>" --section "08:00-20:00"
# 需要更高清（默认 720p）：--height 1080；遇到登录/风控：--cookies <cookies.txt>
```

产物（固定工作目录 `资料库/中间文件/图片/视频抽帧/<BV号或纪要名>/`）：

| 产物 | 说明 |
|------|------|
| `video_<full或时间段>_<清晰度>.mp4` + `.done` | 下载/剪出的源视频；文件名自带 `--section/--height` 指纹——同参数重跑自动跳过，换参数会另存新文件 |
| `candidates/cand_0001.jpg …` | 全部候选帧（场景变化 + 稳定末帧两路合并） |
| `sheets/sheet_01.jpg …` | 4×3 拼图，每格带**序号 + 时间戳**，用来看全貌挑页 |
| `index.csv` | 候选序号与时间对照 |

> ⚠️ 工作目录**绝不能**命名成 `_xxx_img`——知识库 SessionEnd hook 会全库删除 `_*img` 文件夹。

### ② 挑页 → 导出全分辨率图

Claude 逐张读 `sheets/sheet_*.jpg`，挑出显示**范文原文页面**的候选序号（同一页被老师滚动/加批注会有多个状态，按覆盖范围挑，宁多勿少）：

```bash
python ".claude/skills/文档转换+排版/scripts/video_frames.py" finalize \
  --work "资料库/中间文件/图片/视频抽帧/<名字>" \
  --picks 3,7,12,20 \
  --dest "资料库/中间文件/图片/视频抽帧/<名字>/article"
# 默认抹掉底部 12% 的字幕条；要保留原样加 --keep-subtitle
```

### ③ 逐行拼接完整原文

逐张读 `article/1.png … N.png`（1280×720 全分辨率），按范文顺序把文字拼成完整段落：

1. **重叠行去重**：相邻两张图同一页面滚动位置不同，以「行」为单位对齐，不重复不遗漏；
2. **以画面为准**：ASR 字幕稿常有错词（如 `simply` / `divided`、`first eight worker` / `first-aid worker`），原文只能用截图核对；
3. **烧进画面的字幕条**（常见于画面约 70% 高度）会遮住某一行——`--subtitle-frac` 只抹底部 12%、够不到它，需换一张该行未被遮住的候选帧补全，多张交叉拼；
4. 仍无法辨认的句子 → **停下来问用户**，不猜；
5. 拼完把完整原文存到 `<WORK>/article.txt`，第 1 步只用它当范文来源。

---

## 第 1 步：读材料

1. **范文**（第 0.5 步拼出的 `article.txt`，或用户提供的官方原文；**不要用字幕稿充当原文**）：常见抽取瑕疵是**词间空格被吞**（`startedto`、`whichultimately`）。逐句**还原空格、切成完整句**，顺序**不许打乱**。
2. **纪要**（`Clippings/Bilibili/…字幕逐字稿.md`）：抓出三类内容——**语法讲解**（→G）、**单词拆解/联想/例子**（→W）、**原文照应**（批注末尾挂「原文：…」）。
3. 拿不准老师讲了什么 → **停下来问用户，不要猜**。

---

## 第 2 步：写 content.json

照 `assets/example-content.json` 改，结构见 `content-schema.md`。三条硬规则：

1. 范文**逐句、原序**；批注挂在**对应那句**之下；
2. 每条批注一个词条（`tag` / `term` / `pos` / `meaning` / `extra`）；
3. 由一词引申出的串 → `extra` 里放 `{"brace":[...]}`。

写到 `<WORK>/content.json`。

---

## 第 3 步：两趟排版（关键）

> **为什么两趟**：Excalidraw 手写体 Virgil 的字宽与常规字体差很多，估算会让行宽漂移（时而早换行、时而溢出）。**先量后排**是这份流水线稳定不翻车的关键。

```bash
cd "<WORK>"

# —— 第 1 趟：估算字宽排版，产出 _chars.json ——
python "<SKILL>/scripts/build_notes.py" content.json --outdir .
#   输出：_chars.json / _exr_pages/page_k.excalidraw / _scene_combined.json / _pages_meta.json

# —— 量真实字宽（需联网，用 Excalidraw 同款字体栈）——
cd "<EXR>"
uv run python _measure_chars.py "<WORK>/_chars.json" "<WORK>/_charmetrics.json"

# —— 第 2 趟：读到 _charmetrics.json，用实测字宽重排 → 最终场景 ——
cd "<WORK>"
python "<SKILL>/scripts/build_notes.py" content.json --outdir .
#   控制台会打印「[OK] 载入实测字宽：…」
```

也可用 `--metrics <路径>` 显式指定字宽表；默认取 `<outdir>/_charmetrics.json`。

**看输出确认页数**（第 2 趟末行 `[OK] 逐页场景已生成：N 页`），下一步要用 N。

---

## 第 4 步：渲染逐页 PNG

```bash
cd "<EXR>"
for k in $(seq 1 <N>); do
  uv run python render_excalidraw.py "<WORK>/_exr_pages/page_$k.excalidraw" \
      --output "<WORK>/_exr_pages/page_$k.png" --scale 2 --width 1300
done
```

- 每页约 15–20s；脚本自带 **3 次重试**。
- 首次若报 `Chromium not installed for Playwright` → 执行 `uv run playwright install chromium`（详见 `troubleshooting.md`）。
- 出图后可抽 1 页肉眼核对（首屏标题、花括号、颜色分块）。

---

## 第 5 步：合成两份成品

```bash
cd "<WORK>"
python "<SKILL>/scripts/build_pdf.py" .                 # -> _out.pdf
node   "<SKILL>/scripts/gen_md.js"    .                 # -> _out.excalidraw.md
```

- `build_pdf.py`：把 `_exr_pages/page_*.png` 按数字排序合成 A4 纵向 PDF（宽 >2600px 自动降采样）。也可传第二个参数改输出名：`python build_pdf.py . 成品名.pdf`。
- `gen_md.js`：把 `_scene_combined.json` + `_pages_meta.json` 用 **lz-string** 压成 Obsidian Excalidraw 插件认识的 `.excalidraw.md`；`scripts/lz-string.js` 已随 skill 打包，无需外部依赖。会**自检**压缩回读一致性（不一致直接中止）。也可传第二个参数改输出名。

---

## 第 6 步：落盘 + 自检 + 清理

### 落盘（按原纪要名建同名文件夹）

**默认规则**：成品以**真实文件夹**落盘；**文件夹名 = 文档名 = 原纪要文件名（去 `.md`、保留完整前缀与全部特殊字符）**。不自行发明名字，除非用户明确要求另起名。

```bash
SRC="<KB>/Clippings/Bilibili"                 # 原纪要所在处
OUT="<KB>/总结好的大纲以及笔记/学校/课程/英语"  # 成品落盘根

# 原样取这篇的原纪要名（去 .md），避免手打“ ”・丨！等特殊字符出错
BASENAME=$(ls "$SRC" | grep -E "第N篇" | sed 's/\.md$//')
DEST="$OUT/$BASENAME"
mkdir -p "$DEST"
cp "<WORK>/_out.pdf"           "$DEST/$BASENAME.pdf"
cp "<WORK>/_out.excalidraw.md" "$DEST/$BASENAME.excalidraw.md"
ls -la "$DEST"
```

> 一次性整理多篇时，循环 `for n in …; do … done`，每篇各自取 `BASENAME`、各建一个同名文件夹。
> 例：纪要 `2026-10-05-…第4篇 错发的缘分丨背单词，看这个就够了！.md` → 文件夹 `2026-10-05-…第4篇 错发的缘分丨背单词，看这个就够了！/`，内含同名 `.pdf` 与 `.excalidraw.md`。

### 自检清单

| 检查项 | 判据 | 命令/做法 |
|--------|------|-----------|
| 页数合理 | 与第 3 步打印的 N 一致 | 看 PDF 页数 / `_pages_meta.json` 的 `npages` |
| **花括号折线数** = `brace` 个数 | 全场景中 `type:line` 且 `points` 长度 == **81** 的元素数，等于所有 `extra[].brace` 总数（注意 `points` 是 `[x,y]` 对数组，81 点即长度 81，**不是** 162） | 见下方脚本 |
| 文本元素数与 meta 一致 | `_scene_combined.json` 的 text 数 == `_pages_meta.json` 的 `texts` 长度 | 见下方脚本 |
| 插件能打开 | `.excalidraw.md` 在 Obsidian 切 **EXCALIDRAW VIEW** 能显示 | 人工 |
| 肉眼核对 | 抽 1 页渲染图：标题/范文黑字大行距/蓝红分块/花括号 | 看 PNG |

> ⚠️ 渲染前**务必先 `rm -rf "<WORK>/_exr_pages"` 再重跑第 2 趟**：`build_notes.py` 只覆写、不清旧，两趟页数不同时旧页会残留成脏页（PDF 多一页）。见 troubleshooting 第 11 条。

花括号与文本数自检：

```bash
grep -c '"brace"' "<WORK>/content.json"     # 期望的花括号组数
python - <<'PY'
import json
work=r"<WORK>"
sc=json.load(open(work+r"\_scene_combined.json",encoding="utf-8"))
me=json.load(open(work+r"\_pages_meta.json",encoding="utf-8"))
els=sc["elements"]
braces=[e for e in els if e["type"]=="line" and len(e.get("points",[]))==81]
texts =[e for e in els if e["type"]=="text"]
print("页数     :", me["npages"])
print("花括号   :", len(braces))
print("文本元素 :", len(texts), " / meta:", len(me["texts"]), "→", "OK" if len(texts)==len(me["texts"]) else "不一致!")
PY
```

### 清理

完成后删除 `_exr_pages/`、`_chars.json`、`_charmetrics.json`、`_scene_combined.json`、`_pages_meta.json`、`_out.*` 等中间文件，**只留成品**：

```bash
rm -rf "<WORK>/_exr_pages" "<WORK>/_chars.json" "<WORK>/_charmetrics.json" \
       "<WORK>/_scene_combined.json" "<WORK>/_pages_meta.json" \
       "<WORK>/_out.pdf" "<WORK>/_out.excalidraw.md"
```

> 中间文件统一放 `<KB>\资料库\中间文件\` 下（知识库规则），别散落在根目录或成品目录。

---

## 一页跑通的速查（改路径即用）

```bash
KB="D:/积昌的知识库"
SKILL="$KB/.claude/skills/英语与笔记整理"
EXR="$KB/.claude/skills/Excalidraw图表/references"
WORK="$KB/资料库/中间文件/英语笔记"; OUT="$KB/总结好的大纲以及笔记/学校/课程/英语"
SRC="$KB/Clippings/Bilibili"
mkdir -p "$WORK"; cd "$WORK"

python "$SKILL/scripts/build_notes.py" content.json --outdir .
(cd "$EXR" && uv run python _measure_chars.py "$WORK/_chars.json" "$WORK/_charmetrics.json")
rm -rf "$WORK/_exr_pages"                                          # 清旧页，防残留脏页
python "$SKILL/scripts/build_notes.py" content.json --outdir .     # 记下 N

for k in $(seq 1 N); do (cd "$EXR" && uv run python render_excalidraw.py \
    "$WORK/_exr_pages/page_$k.excalidraw" --output "$WORK/_exr_pages/page_$k.png" --scale 2 --width 1300); done

python "$SKILL/scripts/build_pdf.py" . && node "$SKILL/scripts/gen_md.js" .

# 落盘：按原纪要名建同名文件夹（先备份旧成品）
BASENAME=$(ls "$SRC" | grep -E "第N篇" | sed 's/\.md$//')
mkdir -p "$OUT/$BASENAME"
cp _out.pdf           "$OUT/$BASENAME/$BASENAME.pdf"
cp _out.excalidraw.md "$OUT/$BASENAME/$BASENAME.excalidraw.md"
```

---

## 陷阱速记（详见 troubleshooting.md）

- 未删 `_charmetrics.json` 就重跑第 1 趟 → 会直接用实测字宽，拿不到估算基线（无害，但第 1 趟别省）。
- `_exr_pages/` 里残留**上一版**多出的 `page_k.png` → PDF 会多页；重跑前先清空该目录。
- 花括号数目对不上 → 多半是某条 `brace` 写成了普通字符串（没包成 `{"brace":[...]}`）。
- `gen_md.js` 报「压缩回读不一致」→ `lz-string.js` 版本不对，勿替换。
