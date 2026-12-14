---
name: 英语与笔记整理
description: >-
  把「英语网课纪要（B 站/视频字幕逐字稿）＋ 英语短文范文」整合成一套可直接落盘的「旁批笔记」——
  范文用印刷体大字、批注用手写体、按性质分红蓝两块（蓝＝语法点、红＝单词联想记忆），
  同时产出两份成品：可继续编辑的 Obsidian Excalidraw 文档（.excalidraw.md）与打印/装订用 PDF（A4 纵向）。
  只要纪要里出现视频（frontmatter 的 `url` / `bvid`，或正文里的视频链接），本 skill 就会**按该链接自行定位原视频、
  自动截取范文原文页面并逐行拼接出完整原文**（用户无需再手动截图，也不得让用户补发原文图片）。
  当用户提出以下需求时务必使用本 skill：整理英语网课纪要、给英语短文/范文做旁批（侧批）笔记、
  把「XX 篇短文搞定 N 词」这类视频的字幕稿整理成笔记、用 Excalidraw 做英语笔记并以手写体+印刷体混排、
  在英语笔记里用花括号列举由某词引申/派生出的义项或同根词、把整理好的英语笔记导出成 PDF、
  要求「旁批/侧批、行距大一点、范文保持原顺序」的英语笔记、
  要求「根据视频链接自己截取原文页面」「不用我截图，你自己从视频里截出来」。
  即使只说「整理这篇英语短文」「把这节英语网课的笔记做成 Excalidraw」「帮我把英语纪要变成笔记并导出 PDF」，
  也要用本 skill——本 skill 覆盖从视频抽帧截原文、范文多句拆解、批注分类、Unicode 数学斜体、花括号箍列，
  到分页渲染、合成 PDF、写出 .excalidraw.md 的完整流水线。
---

# 英语与笔记整理

把一节**英语网课**（源＝视频字幕逐字稿「纪要」）讲到的语法与单词联想，落成一份**旁批笔记**：

- **范文**（短文原文）按**原顺序逐句**排下，用**印刷体**、黑色、**大行距**，方便在句旁写批注；
- **批注**用**手写体**，按性质分两块、两种颜色：**蓝＝语法点**（时态/非谓语/句型/长难句拆解…）、**红＝单词联想记忆**（词义辨析/词性/还原/词根词缀/联想例子/原文用法…）；
- 老师由一个词**引申／派生**出的一串词或义项，用**一整条花括号**箍住、自上而下编号分点；
- 批注里的英文一律转 **Unicode 数学斜体**（Excalidraw 文本没有 italic 属性）；
- 成品同时给两份：可编辑的 **`.excalidraw.md`**（Obsidian Excalidraw 插件）与**打印用 A4 PDF**。

为什么这么做：听课时「句」和「词」是两条线——句子要完整、连贯、照着读；词语批注要贴着句子、随时能扫到。所以范文与批注**字体分家、颜色分家**，视觉上一眼就分得清。批注**不加外框**（框会挤占版面、也让页面变吵），只靠颜色成块、靠空白分隔。

---

## 什么时候用

- 用户给一份**英语网课纪要**（多为 `Clippings/Bilibili/…` 的字幕逐字稿）＋一份**英语短文**（如 `第N篇短文.md`），要求整理成笔记；
- 用户**只给纪要（含视频链接）** → 本 skill **必须按链接自行定位原视频，从视频里截取原文页面并拼接完整**（见 ⓪）；**不得回复「请补发原文图片」**；
- 用户要求给英语范文做**旁批 / 侧批**，且提出**「范文保持原顺序」「行距大一些」「方便看到句子就能看到批注」**这类要求；
- 用户要在 **Excalidraw** 里做英语笔记，或要求「手写体标注 + 印刷体范文」混排；
- 用户要求把整理好的英语笔记**导出 PDF**；
- 用户在英语笔记里要求**用大括号列举**由某词引申/派生的义项或同根词。

**先厘清（不确定就问）**：范文文件、纪要文件、输出目录（一般放在 `总结好的大纲以及笔记/学校/课程/英语/`）、文件命名。若用户之前已有同名成品，**先把现有成品复制一份备份**再覆盖。

**落盘命名硬性规则（默认）**：成品**以「文件夹」形式落盘**（真实目录，不是 .md），且**文件夹名与文档名一律照抄原纪要的文件名**（去掉 `.md` 扩展名，**保留完整前缀**如 `2026-10-05-…`、书名号/引号/「丨」「！」等全部字符）。即：

```
<输出目录>/
└── <原纪要文件名去掉 .md>/                     ← 文件夹名 = 纪要名
    ├── <原纪要文件名去掉 .md>.pdf              ← 文档名 = 纪要名
    └── <原纪要文件名去掉 .md>.excalidraw.md    ← 文档名 = 纪要名
```

例：纪要 `2026-10-05-初升高必备！45篇短文搞定3500词 第4篇 错发的缘分丨背单词，看这个就够了！.md`
→ 文件夹 `2026-10-05-初升高必备！45篇短文搞定3500词 第4篇 错发的缘分丨背单词，看这个就够了！/`，其中放同名 `.pdf` 与 `.excalidraw.md`。
**禁止**自行发明名字（如「第4篇短文-××（旁批笔记）」），除非用户明确要求另起名。纪要名里若有弯曲引号 `“…”`、中点 `・` 等特殊字符，用 `ls` 原样取出、`sed 's/\.md$//'` 去扩展名，避免手打出错。

---

## 工作流总览

```
⓪ 截原文（硬性）  纪要含视频链接（url/bvid）时：按链接定位原视频 → 下载 → 抽帧 → 挑出范文页面 → 逐行拼接完整原文
① 读材料       范文（逐句拆解） + 纪要（提取"例子+词义+语法讲解"）
② 写内容       content.json —— 每句范文 + 若干批注条目（G/W 分类）
③ 排版生成     build_notes.py（两趟：估算 → 实测字宽）
④ 渲染         render_excalidraw.py 逐页 → PNG
⑤ 合成成品     build_pdf.py → PDF ；gen_md.js → .excalidraw.md
⑥ 落盘 + 自检   按「原纪要名」建同名文件夹，成品放进文件夹并同名；检查页数/花括号/文本完整性，清理中间文件
```

详细命令、参数、排查见 `references/workflow.md`。**第一次做先读它。**

---

## 各步要点

### ⓪ 范文原文自动截取（视频 → 页面截图 → 完整原文）

**什么时候做（硬性触发）**：只要**纪要里出现视频**——frontmatter 有 `url` / `bvid`，或正文里给了视频链接——就**必须**走本步：Claude 按链接自行定位原视频、下载、抽帧、拼出原文，**不要让用户手动截图，也不要回复「请补发原文图片」**。即使用户额外给了范文图片，也建议抽帧交叉核对（字幕稿常有错词，画面最可靠）。

**链接缺失时**：只有 `bvid` 就拼 `https://www.bilibili.com/video/<bvid>/`；连 `bvid` 都没有但有视频标题，就用标题在对应平台搜索定位；仍找不到才停下来问用户。

```bash
cd "<知识库>"
# ① 下载视频 + 抽候选帧 + 生成带序号/时间戳的拼图
python .claude/skills/英语与笔记整理/scripts/grab_article.py "<纪要.md 路径>"
#   只想下某一段（推荐：先看纪要字幕里范文字幕的时间段，快很多）
python .claude/skills/英语与笔记整理/scripts/grab_article.py "<纪要.md>" --section "08:00-20:00"
```

- 产物固定在 `资料库/中间文件/图片/视频抽帧/<名字>/`：`video.mp4`、`candidates/cand_XXXX.jpg`、`sheets/sheet_XX.jpg`（4×3 拼图，每格带序号 + 时间）。
- **工作目录名绝不能取成 `_xxx_img`** —— 知识库 SessionEnd hook 会全库删除 `_*img` 文件夹。

**② 挑页**：逐张读 `sheets/sheet_*.jpg`（Claude 自己看），挑出显示**范文原文页面**的候选序号；同一页老师滚动/加批注会有多个状态，按覆盖范围挑，宁多勿少。

```bash
python ".claude/skills/文档转换+排版/scripts/video_frames.py" finalize \
  --work "资料库/中间文件/图片/视频抽帧/<名字>" --picks 3,7,12 --dest "资料库/中间文件/图片/视频抽帧/<名字>/article"
```

**③ 拼接原文**：逐张读 `article/1.png … N.png`（全分辨率），把原文**按范文顺序逐行拼成完整段落**：

- 同一页的不同滚动位置/不同批注状态会有**重叠行**——按行对齐去重，不许重复也不许漏行；
- **以画面为准，不以字幕稿为准**：ASR 字幕常有错词（`simply`/`divided`、`first eight worker`/`first-aid worker`），原文只能用截图核对；
- 视频里常有一条**烧进画面的字幕条（约在画面 70% 高度）会遮住某一行**（脚本的 `--subtitle-frac` 只抹底部 12%，抹不到它）——换另一张该行没被遮住的候选帧补全，几张图交叉拼；
- 实在无法辨认的句子 → **停下来问用户**，不要猜；
- 拼完后把完整原文贴进 `<WORK>/article.txt` 存档，作为 ① 读材料的唯一范文来源。

### ① 读材料

- **范文**：原文常见「词间空格被吞」的抽取瑕疵（`startedto`、`whichultimately`），要**逐句还原空格、切成若干完整句**；范文顺序**不许打乱**。
- **纪要**：从字幕逐字稿里抓出老师讲的三类内容——**语法讲解**（→ 归 G）、**单词拆解/联想/例子**（→ 归 W）、**原文照应**（批注末尾用「原文：…」把它挂回范文）。
- 拿不准老师讲了什么、或纪要里某处看不清 → **停下来问**，不要猜。

### ② 写 content.json

结构见 `references/content-schema.md`。三条硬规则：

1. **范文逐句、原序**；批注挂在**对应那句**之下。
2. **每条批注一条词条**：`tag`（`G` 语法 / `W` 单词）、`term`（词条）、`pos`（词性，可空）、`meaning`（词义，渲染成「义：…」）、`extra`（补充行列表）。
3. `extra` 里放一个 `{"brace": [...]}` 即表示**这一串用一整条花括号箍住、编号分点**——用于「由一个词引申/派生出的一串词或义项」。

### ③ 排版生成（两趟）

```bash
cd <workdir>
# 第 1 趟：估算字宽 → 产出 _chars.json
python <skill>/scripts/build_notes.py content.json --outdir .
# 实测真实字宽（用 Excalidraw 同款字体栈，需联网）
cd <知识库>/.claude/skills/Excalidraw图表/references
uv run python _measure_chars.py <workdir>/_chars.json <workdir>/_charmetrics.json
# 第 2 趟：用实测字宽重排 → 得到最终 _exr_pages/
cd <workdir>
python <skill>/scripts/build_notes.py content.json --outdir .
```

> 为什么两趟：Excalidraw 的手写体（Virgil）字宽与常规字体差很多，估算会让行宽漂移、时而早换行时而溢出。**先量后排**是这份流水线稳定不翻车的关键。

### ④ 渲染逐页 PNG

```bash
cd <知识库>/.claude/skills/Excalidraw图表/references
for k in $(seq 1 <页数>); do
  uv run python render_excalidraw.py <workdir>/_exr_pages/page_$k.excalidraw \
      --output <workdir>/_exr_pages/page_$k.png --scale 2 --width 1300
done
```

（渲染脚本自带 3 次重试；首次使用若报 `Chromium not installed`，执行 `uv run playwright install chromium`。）

### ⑤ 合成两份成品

```bash
python <skill>/scripts/build_pdf.py <workdir>            # -> _out.pdf
node   <skill>/scripts/gen_md.js  <workdir>              # -> _out.excalidraw.md
```

`gen_md.js` 会把合并场景用 **lz-string** 压缩成插件认识的 `.excalidraw.md`（`scripts/lz-string.js` 已随 skill 打包，无需外部依赖）。

### ⑥ 落盘 + 自检

- **按原纪要名建同名文件夹**（见上文「落盘命名硬性规则」），把 `_out.pdf` / `_out.excalidraw.md` 复制进去并**改成同名**（**覆盖前先备份现有成品**）：
  ```bash
  SRC="<KB>/Clippings/Bilibili"
  OUT="<KB>/总结好的大纲以及笔记/学校/课程/英语"
  BASENAME=$(ls "$SRC" | grep -E "第N篇" | sed 's/\.md$//')   # 原样取纪要名，去 .md
  DEST="$OUT/$BASENAME"; mkdir -p "$DEST"
  cp <workdir>/_out.pdf           "$DEST/$BASENAME.pdf"
  cp <workdir>/_out.excalidraw.md "$DEST/$BASENAME.excalidraw.md"
  ```
- 自检四条：① **页数**是否合理（`fitz.open(pdf).page_count`）；② **花括号折线数**是否等于 `{"brace":…}` 的个数（数 `_scene_combined.json` 里 `type:line` 且 `len(points)==81` 的元素）；③ 文本元素数是否与 `_pages_meta.json` 的 `texts` 长度一致；④ 抽一页渲染图**肉眼核对**。
- **重排前务必先 `rm -rf _exr_pages`**：`build_notes.py` 只覆写、不清旧——两趟页数若不同（如第1趟 18 页、第2趟 17 页），旧 `page_18.*` 会残留，导致渲染多出脏页、PDF 多一页（详见 troubleshooting 第 11 条）。
- 清理中间文件（`_exr_pages/`、`_chars.json`、`_charmetrics.json`、`_out.*` 等），只留成品。

---

## 关键约定（速查）

| 项目 | 约定 |
|------|------|
| 范文原文来源 | 纪要含视频链接（`url`/`bvid`）→ **必须走 ⓪ 按链接自行截取拼接**（`grab_article.py`）；有官方范文文件可交叉核对；**禁止拿字幕稿当原文，禁止让用户补截图** |
| 页面 | 场景 1280×1819 px ≈ A4 纵向；左右各留 ≈3cm 装订边距 |
| 范文 | 印刷体 `fontFamily=2`、黑色 `#000000`、行距 `4.25`（大行距） |
| 批注 | 手写体 `fontFamily=1`，字号 23、行距 1.75 |
| 语法点 G | 蓝 `#1a5fb4` |
| 单词联想 W | 红 `#b03a2e` |
| 批注外框 | **不加**（靠颜色与留白分块） |
| 批注英文 | **Unicode 数学斜体**（`mit()`；小写 h 用 `U+210E ℎ`） |
| 花括号 | **一整条**左花括号（尖角朝左、居竖直中点），用 81 点折线拟合两段三次贝塞尔 |
| 标题 | 第 1 页有 主标题/副标题/说明；每页页脚有页码 |
| 落盘 | **真实文件夹**（非 .md）；**文件夹名 = 文档名 = 原纪要文件名（去 .md、保留完整前缀）** |

字体与几何常量都在 `scripts/build_notes.py` 顶部，改常量即可整体调风格；细节见 `references/format-spec.md`。

---

## 目录

```
英语与笔记整理/
├── SKILL.md
├── scripts/
│   ├── grab_article.py     # ⓪ 视频链接 -> 下载 + 抽帧 + 拼图（调 文档转换+排版 的 video_frames.py）
│   ├── build_notes.py      # 场景生成引擎（读 content.json，两趟排版）
│   ├── gen_md.js           # 合成场景 -> .excalidraw.md（含 lz-string）
│   ├── lz-string.js        # 打包的压缩库（gen_md.js 依赖）
│   └── build_pdf.py        # 逐页 PNG -> A4 PDF
├── references/
│   ├── workflow.md         # 完整分步操作 + 命令 + 排查
│   ├── content-schema.md   # content.json 结构 + 批注写作规范
│   ├── format-spec.md      # 几何/字体/配色常量 + 花括号画法
│   ├── excalidraw-format.md# .excalidraw.md 字节格式与原理
│   └── troubleshooting.md  # 常见坑（Chromium、esm.sh 超时、字宽、编码…）
└── assets/
    └── example-content.json # 完整范例（「举重奶奶」第 3 篇，12 句 61 条批注）
```

- 引擎与渲染脚本所在环境：渲染/量宽脚本在 **Excalidraw图表** skill 的 `references/`（自带 uv 环境与 Chromium），本 skill **引用**它们而不重复打包。
- 出问题时，先翻 `references/troubleshooting.md`；仍解决不了，按知识库规则走 `/知识库报错修复`。

---

## 最小示例

```bash
WORK=/tmp/en-notes && mkdir -p "$WORK"
# 0) 没有现成范文图时：从纪要视频截取原文页面并拼接
python scripts/grab_article.py "<纪要.md>" --section "08:00-20:00"   # → sheets/ 拼图，挑页后 finalize
# 1) 写 content.json（照 assets/example-content.json 改）
# 2) 两趟排版
python scripts/build_notes.py "$WORK/content.json" --outdir "$WORK"
(cd ../Excalidraw图表/references && uv run python _measure_chars.py "$WORK/_chars.json" "$WORK/_charmetrics.json")
python scripts/build_notes.py "$WORK/content.json" --outdir "$WORK"
# 3) 渲染（页数看输出）→ 4) 合成
python scripts/build_pdf.py "$WORK"
node scripts/gen_md.js "$WORK"
```
