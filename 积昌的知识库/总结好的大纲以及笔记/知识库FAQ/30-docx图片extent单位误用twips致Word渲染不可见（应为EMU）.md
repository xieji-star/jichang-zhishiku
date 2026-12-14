---
title: "30-docx 图片 extent 单位误用 twips 致 Word 渲染不可见（应为 EMU）"
type: "知识库 FAQ / 报错归档"
date: 2026-10-03
created: 2026-10-03
updated: 2026-10-03
tags:
  - 报错归档
  - docx
  - OOXML
  - DrawingML
  - EMU
  - twips
  - python-lxml
  - Word
  - 论文投稿
source: "第二篇论文 JPE Word 投稿稿按多面板合并方案替换插图后触发；由「知识库报错修复」skill 归档"
---

# 30 docx 图片 extent 单位误用 twips 致 Word 渲染不可见（应为 EMU）

> [!summary] 📊 报错统计速览（截至 2026-10-03）
> **本文档累计报错事件**：<span style="color:#e74c3c">**1 次**</span>（原始 1 次 + 复发 0 次）
>
> | 根因 | 台账累计 | 主要发生地 |
> |:--|:--:|:--|
> | docx 图片 `wp:extent` / `a:ext` 尺寸单位误用 twips（应为 EMU）致图片绘制尺寸≈0、Word 中不可见 | <span style="color:#e74c3c">**1**</span> | 第二篇论文 JPE Word 投稿稿 `论文初稿（全文）_JPE投稿版.docx`（`_sync_jpe_figs.py` 插图同步脚本） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!abstract] 📝 概要
> 用 Python（lxml）脚本把第二篇论文 **JPE Word 投稿稿**的插图替换为"多面板合并图（S1–S4）"后，**4 张新图（Fig.4/6/7/8）在 Word 里全部"消失"**——图片元素结构、关系（rels）、媒体文件都正常，Word 也能正常打开、导出 PDF，但导出后经 `pdfimages` 一看，这 4 张图的内嵌光栅只有 <span style="color:#e74c3c">**1×1 像素**</span>（等于看不见）；而同文档里**未被我改动的 SEM 图（Fig.5）渲染完全正常**。<span style="color:#2980b9">根因只有一个数字：`wp:extent` / `a:ext` 的尺寸单位是 **EMU（English Metric Unit，914400 EMU = 1 英寸）**，而脚本里填入的是 **twips（1440 twips = 1 英寸）** 的值 `9360`——`9360 EMU ≈ 0.01 英寸 ≈ 1 像素`，于是图片被"缩到看不见"。</span> 处置=把宽度常量由 `9360`（twips）改为 `5943600`（= 6.5 in × 914400，EMU），重跑脚本并重新导出：4 图全部按页宽正常渲染（1299×458 / 868 / 983 / 954），**29 页，0 报错**。

## 🔍 快速索引

- 🧨 [[#一、报错概况]] — "图片消失"的静默失败与判别方法
- 🧠 [[#二、根因分析（三层）]] — twips 与 EMU 的单位混淆
- 📊 [[#三、诊断数据]] — 四组对照实验 + EMU 计算
- 🛠️ [[#四、修复过程]] — 改常量、回滚重跑、重导出
- 🧰 [[#五、技术栈]] — OOXML / DrawingML / lxml / Word COM 涉及的类、宏包与命令
- ⚠️ [[#六、遇到的问题（踩坑）]] — 三处误诊与"9360"的迷惑性
- ✅ [[#七、验证结果]] — 编译指标 + 逐页目视验收
- 💡 [[#八、使用建议与遗留事项]] — OOXML 单位速查与自检方法

---

## 🧨 一、报错概况

**这是一次"静默失败"——没有任何异常抛出**：脚本正常跑完（`写出: …docx 9436525 bytes`），Word 也能正常打开（`PAGES=29`）、正常另存为 PDF（无报错）。**唯一的症状**出现在导出 PDF 后：

- 用 `pdfimages -list` 检查各页内嵌光栅，发现 **Fig.4 / Fig.6 / Fig.7 / Fig.8 所在页的图片对象只有 `1×1` 像素**（仅 3 字节），而同文档中**未改动的 SEM 图（Fig.5）却是正常的 `719×719`**；
- 把 PDF 页面渲染成 PNG 目视：这 4 张图在版面上**完全看不到**，页面只剩文字 + 图注（图注、正文引用均正确）。

```text
page   num  type   width height ... enc  size ratio
  12    21 image       1     1  rgb  ...      3B 100%     # Fig.4 —— 变成 1×1，不可见
  14    22 image     719   719  rgb  ...  129K 8.5%      # Fig.5 SEM —— 正常
  15    23 image       1     1  rgb  ...      3B 100%     # Fig.6 —— 1×1
  16    24 image       1     1  rgb  ...      3B 100%     # Fig.7 —— 1×1
  18    25 image       1     1  rgb  ...      3B 100%     # Fig.8 —— 1×1
```

> [!note] 📌 为什么容易漏掉
> - **Word 侧毫无异常**：打开、翻页、另存 PDF 全程无报错，图片位置还"占着位"（图注前后空着），肉眼若非逐页核对很容易以为"图在里面"。
> - **只看 XML 也看不出**：`<wp:extent cx="9360" cy="3300"/>` 语法合法、结构完整、`r:embed` 指向的媒体文件也真实存在且是有效 PNG——**错的是数值的"单位含义"，不是格式**。
> - **判别门槛**：必须"导出 PDF + `pdfimages -list` 看内嵌光栅分辨率"或"渲染页面目视"，才能发现"图不可见"。

---

## 🧠 二、根因分析（三层）

| 层 | 结论 | 证据 |
|:--:|:--|:--|
| **① 文件层** | <span style="color:#e74c3c">**根因所在**：`document.xml` 里 4 张图的 `<wp:extent cx="9360" cy="3300"/>` 与 `<a:ext cx="9360" cy="3300"/>`，把**页宽 6.5 in 的 twips 值（9360）**当成了 **EMU** 填入；实际应为 **5943600 EMU**</span> | 同文档未改动的 SEM 段落：`<wp:extent cx="3291840" cy="3291840"/>`（EMU，= 3.6 in），渲染正常；我的图 `cx="9360"`（EMU 制）= 9360/914400 ≈ **0.0102 in** ≈ 1 px |
| **② 环境层** | OOXML 里**同一份 XML 并存两种长度单位**：页面/边距/缩进用 **twips（1 in = 1440）**，而 DrawingML 的绘图尺寸 `wp:extent` / `a:ext` / `a:off` 用 **EMU（1 in = 914400）**；两者相差 **635 倍** | 页面 `pgSz w=12240`、`pgMar left=1440`（twips）；SEM 图 extent `3291840`（EMU）。同一 6.5 in：`9360 twips` ↔ `5943600 EMU` |
| **③ 工具/会话层** | 无问题——Word 2016+ / lxml / PIL / poppler 均正常（SEM 正常即是明证；脚本无异常、Word 能开能导出） | 对照：把图片段落 `r:embed` 换成另一张"已知能正常渲染"的图，PDF 里该页 raster 立刻变成大图 → 证明段落结构 OK，问题在数值 |

> [!important] 💡 一句话
> <span style="color:#2980b9">**不是图片坏了、不是 rels 写错、也不是 Word 抽风，而是"图上墙"时拿错了尺子**：把"6.5 英寸的 twips 表示（9360）"当成了"EMU 表示"塞进 `wp:extent`，等于告诉 Word"这张图宽 0.01 英寸"，Word 就老老实实把它缩成约 1 像素——**图还在，只是小到看不见**。</span>

**为什么这个 bug 极其阴险？** 因为 **`9360` 这个数字恰好同时是"6.5 in 的 twips 值"**——写的时候完全"看起来对"（页面净宽确实是 9360 twips），但它不是 EMU。**换算比率 635（914400/1440）才是唯一的救命数字**：`9360 × 635 = 5943600`。

---

## 📊 三、诊断数据

定位过程走了弯路（见第六节），最终**四组对照实验**锁定"单位"而非"图片字节"：

| 组 | 放入 `word/media/rId101.png` 的内容 | 导出 PDF 后 Fig.4 处 raster | 结论 |
|:--:|:--|:--:|:--|
| **原始** | 我的合并图 S1（2068×729，有效 RGB PNG） | **1×1** | 复现故障 |
| **swap** | 换成"已知正常"的 SEM 原图字节（1254×1254） | 719×719（**但页面目视仍不可见**） | ⚠️ 曾被误判为"换字节就好" |
| **tA/tC** | 我的图缩半 / SEM 图重编码 | **1×1** | 否定"字节/编码"假说 |
| **tB** | 纯 PIL 合成图 2068×729 | **1×1** | 否定"图片内容"假说 |
| **判据** | 对比未改动段落的 extent | SEM = `3291840`（EMU） vs 我的 = `9360`（误当 EMU） | ✅ 单位差异，一锤定音 |

**EMU 计算（关键数据）**：

```text
1 inch = 1440 twips = 914400 EMU          → 1 twip = 635 EMU
正文净宽 = 页宽 12240 − 左边距 1440 − 右边距 1440 = 9360 twips = 6.5 in
正确 EMU = 6.5 in × 914400 = 5,943,600 EMU = 9360 × 635
错误值 9360 EMU = 9360 / 914400 in ≈ 0.01024 in ≈ 0.74 pt ≈ 1 px（96 dpi）
```

> [!tip] 🔬 关键判据
> - **"换成好字节后 raster 变大 → 就以为字节是病根"是假象**：swap 组虽然 raster 变成 719×719，但**渲染页面目视依旧空白**（因为 extent 仍≈0）——说明真正的病根不是字节，是几何。
> - **一锤定音的比较对象是"未改动的同类型段落"**：把 SEM 段落的 `wp:extent` 与我的并排一看，`3291840` vs `9360` 一眼看去就是数量级不对（差 635 倍）。
> - **`pdfimages` 的 width/height 是"内嵌光栅分辨率"，不等于"页面显示尺寸"**：不能只用它判断图是否可见，必须配合"渲染页面目视"。

---

## 🛠️ 四、修复过程

### 4.1 备份（安全底线）

改动前已具备三份冗余：

```text
论文初稿（全文）_JPE投稿版.docx.bak_20261003_figsync      # 插图同步前的原始投稿稿（12,895,454 B）
论文初稿（全文）_JPE投稿版.docx.bak_20261003_1118          # 更早的图号改造前备份
figures_bak_20261003_1119/                                 # LaTeX 稿图目录备份
（错误的 extent 版本另存于 %TEMP%\docx_broken_extent_bak.docx 备查）
```

### 4.2 定点修正（改 1 个常量，不动任何数据/文字）

脚本 `_sync_jpe_figs.py` 中把宽度的"单位"改对：

```python
# 修改前（错：twips 当成 EMU）
NEW_W = 9360        # twips = 页面净宽 6.5in

# 修改后（对：EMU）
NEW_W = 5943600     # EMU = 页面净宽 6.5in（wp:extent / a:ext 的单位是 EMU，不是 twips！）
```

`set_extent()` 会对每张图的 `<wp:extent>` 与 `<a:ext>` 同步写入 `cx=NEW_W、cy=NEW_W×h/w`（高度按源图纵横比换算，保证不变形）。

### 4.3 回滚重跑 + 重导出

```bash
cp 论文初稿（全文）_JPE投稿版.docx.bak_20261003_figsync 论文初稿（全文）_JPE投稿版.docx   # 回到干净状态
python _sync_jpe_figs.py                                                                  # 用修正后的单位重跑
cscript //nologo _word2pdf.vbs "<src.docx>" "<dst.pdf>"                                   # Word 另存 PDF 复验
```

---

## 🧰 五、技术栈

- **OOXML / WordprocessingML + DrawingML**：`word/document.xml`（`wp:extent`、`wp:inline`、`a:ext`、`a:blip`）、`word/_rels/document.xml.rels`、`word/media/*.png`、`[Content_Types].xml`；
- **Python 3**：`lxml`（读写 document.xml / rels）、`PIL(Pillow)`（压平 RGBA→RGB、重编码）、`zipfile`（重打包 docx）；
- **Word COM（经 VBS + `cscript //nologo`）**：`CreateObject("Word.Application")` → `Documents.Open(src, False, True)` → `SaveAs2 dst, 17`（wdFormatPDF）→ `ComputeStatistics(2)` 取页数；
- **poppler**：`pdfimages -list`（查内嵌光栅分辨率）、`pdftoppm`（渲染页面目视）、`pdftotext`（提取图注/引用）、`pdfinfo`（页数/体积）。

---

## ⚠️ 六、遇到的问题（踩坑）

1. **误诊一：以为是 PNG 字节问题。** 因为用"把 `rId101` 的字节换成已知正常的 SEM 图"一测，PDF 里该页 raster 立刻变成大图（719×719），于是判定"是图片编码/内容不兼容 Word"。<span style="color:#e67e22">随即做了三组否定实验（我的图缩半、SEM 图用 PIL 重编码、纯 PIL 合成同尺寸图）——结果**全部仍 1×1**，与"字节假说"矛盾。</span> 真正的关键：**把那页 PDF 渲染出来目视，发现 swap 组的图其实也"看不见"**——raster 变了，但显示尺寸仍≈0。**"raster 变大"≠"图可见"。**

2. **误诊二：只信 `pdfimages` 的分辨率。** `pdfimages -list` 报的是**内嵌光栅的像素分辨率**，不是页面上画出来的尺寸；一张 2068×729 的图完全可以用 0.01 英寸画出去。**必须结合"渲染页面目视"或"看 content stream 里的 cm 变换"才能判断可见尺寸。**

3. **数字的迷惑性：`9360`。** 页面净宽确实是 **9360 twips**，核对"页面宽对不对"时看到的也是 9360——这个值"看起来天经地义"。但 DrawingML 要的是 **EMU（×635）**。<span style="color:#e74c3c">**教训：OOXML 改图/画图尺寸时，先问一句"这里要 twips 还是 EMU"；`wp:extent` / `a:ext` / `a:off` 一律是 EMU。**</span>

4. **对的比例尺是"同文档未改动的同类对象"。** 排查时最省事的一步：把**没被我碰过的 SEM 段落**的 `wp:extent`（`3291840`=3.6 in）拉出来一比，数量级立刻暴露。**下次遇到"某几张图异常、别的正常"，先做"正常样本 vs 异常样本"的字段级 diff。**

---

## ✅ 七、验证结果

**Word 导出 PDF 指标**：

| 指标 | 结果 |
|:--|:--|
| Word 页数（`ComputeStatistics`） | **29 页** |
| 图注齐全（`pdftotext`） | **Fig. 1 – Fig. 8 全部存在** |
| 正文引用越界（`Figure ≥ 9`） | **0（无）** |
| 正文引用面板编号 | Figure 4(a)(b)(c)、6(a–d)、7(a–d)、8(a–d) 齐备 |

**4 张合并图内嵌光栅（`pdfimages`，按页宽渲染，纵横比与源图一致）**：

| 图 | 页 | raster（W×H） | 源图纵横比校验 |
|:--|:--:|:--:|:--|
| Fig. 4 = S1（FTIR/XRD/TGA 三联） | 12 | **1299×458** | 1299/458 = 2.836 = 2068/729 ✅ |
| Fig. 6 = S2（溶胀/保水四联） | 16 | **1299×868** | 1299/868 = 1.497 = 2281/1524 ✅ |
| Fig. 7 = S3（耐盐/缓释/力学/降解四联） | 18 | **1299×983** | 1299/983 = 1.322 = 1994/1509 ✅ |
| Fig. 8 = S4（热图/雷达/柱状/照片四联） | 21 | **1299×954** | 1299/954 = 1.362 = 2167/1591 ✅ |
| Fig. 5 = SEM（未改动，对照） | 14 | 719×719 | ✅ |

**逐页目视验收**（`pdftoppm` 110 dpi 渲染 Fig.4/6/7/8 所在页）：四张多面板图**均按页宽满幅显示、面板完整、无裁切、无变形**。

---

## 💡 八、使用建议与遗留事项

- **OOXML 长度单位速查**（改 docx XML 前必看）：
  | 场景 | 字段示例 | 单位 | 1 英寸 = |
  |:--|:--|:--:|:--:|
  | 页面/边距/缩进/制表位 | `w:pgSz@w`、`w:pgMar@left`、`w:ind` | **twips** | 1440 |
  | **绘图/图片尺寸** | **`wp:extent@cx/cy`、`a:ext@cx/cy`、`a:off@x/y`** | **EMU** | **914400** |
  | 表格列宽 | `w:tcW@w`（取决于 `@type`） | twips 或 pct | — |
  | 字号 | `w:sz@val` | half-point | 144 |
- **识别口诀**：**docx 图"位置在、图不见 / 导出 PDF 后 1×1" → 先查 `wp:extent` / `a:ext` 是不是把 twips 填进了 EMU 位（数值是不是"页宽 twips 值"原样搬来的）。**
- **换算**：`EMU = 英寸 × 914400`；`twips = 英寸 × 1440`；`EMU = twips × 635`。6.5 in 正文净宽 = 9360 twips = **5943600 EMU**。
- **自检两步**：① `pdfimages -list` 看目标页 raster 是否为正常大图（不是 1×1）；② `pdftoppm` 渲染该页**目视**确认图真的看得见。
- **✅ 遗留已闭环**：第二篇论文 **JPE Word 投稿稿**的插图替换（与 LaTeX 稿一致的多面板 S1–S4 方案）**已完成并验收**——8 图（Fig.1–8）、图注/引用一致、29 页、4 张合并图满幅正常。
- **待办**：临时脚本 `_sync_jpe_figs.py` / `_word2pdf.vbs` / `_jpeword_dump.txt` 由 `SessionEnd` hook 自动清理；备份 `*.bak_20261003_*` 与 `figures_bak_20261003_1119/` 保留至投稿定稿后按需清理。

---

## 🔗 相关笔记

- [[00-报错统计台账]] — 全局统计（本篇计入 **F23**）
- [[29-LaTeX表格resizebox与threeparttable冲突（sn-jnl类）]] — 同一任务（第二篇论文 JPE 投稿稿图表改造）的姊妹报错
- [[27-文档被Office程序占用导致脚本保存失败（PermissionError）]] — 同属"docx 用脚本读写"类问题
- [[论文结构与写作顺序（SCI三区）]] — 本篇报错发生的任务背景
