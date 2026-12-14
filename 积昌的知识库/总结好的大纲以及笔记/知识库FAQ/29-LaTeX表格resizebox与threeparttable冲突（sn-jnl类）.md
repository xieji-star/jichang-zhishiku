---
title: "29-LaTeX 表格 resizebox 与 threeparttable 冲突（sn-jnl 类）"
type: "知识库 FAQ / 报错归档"
date: 2026-10-03
created: 2026-10-03
updated: 2026-10-03
tags:
  - 报错归档
  - LaTeX
  - 编译报错
  - sn-jnl
  - threeparttable
  - resizebox
  - Springer
  - JPE
source: "第二篇论文 JPE LaTeX 投稿稿（manuscript.tex）编译时触发；由「知识库报错修复」skill 归档"
---

# 29 LaTeX 表格 resizebox 与 threeparttable 冲突（sn-jnl 类）

> [!summary] 📊 报错统计速览（截至 2026-10-03）
> **本文档累计报错事件**：<span style="color:#e74c3c">**1 次**</span>（原始 1 次 + 复发 0 次）
>
> | 根因 | 台账累计 | 主要发生地 |
> |:--|:--:|:--|
> | `\resizebox`/`adjustbox` 包裹 tabular 与 sn-jnl 类的 threeparttable 冲突（测量宽度=0 → graphics 除零） | <span style="color:#e74c3c">**1**</span> | 第二篇论文 JPE 投稿版 `manuscript.tex`（Springer sn-jnl 类） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!abstract] 📝 概要
> 用 **Springer Nature `sn-jnl` 类**（JPE 投稿模板）编译 LaTeX 稿时，**4 个宽表格**用 <span style="color:#e67e22">`\resizebox{\textwidth}{!}{...}`</span> 把 `tabular` 压缩到页宽，编译报 <span style="color:#e74c3c">**`! Missing \endgroup inserted`**、**`! Package graphics Error: Division by 0`**、**`\begin{threeparttable} ... ended by \end{tabular}`**</span> 一大串级联错误。<span style="color:#2980b9">根因不在稿件数据、也不在 TeX 安装，而在 `sn-jnl.cls` 把 `table` 环境**重定义为 `center` + `threeparttable` 包裹**：threeparttable 靠测量 tabular 的自然宽度工作，而任何"把 tabular 装进盒子"的宏（`\resizebox`、`adjustbox`）都会让它测到宽度 0，从而触发 `graphics` 除零 + 分组失衡的连锁失败。</span> 处置=**移除 `\resizebox` 包裹**，改用 `\setlength{\tabcolsep}{2pt}` + 字号（`\footnotesize`/`\scriptsize`）控制宽度；修复后 **0 错误 / 0 警告 / 33 页**，8 图 6 表逐页目视验收全部通过。

## 🔍 快速索引

- 🧨 [[#一、报错概况]] — 报错原文与四种混淆形态
- 🧠 [[#二、根因分析（三层）]] — sn-jnl 的 table 重定义 × threeparttable 测量机制
- 📊 [[#三、诊断数据]] — 受控对照实验（谁是真凶）
- 🛠️ [[#四、修复过程]] — 移除 resizebox，改用 tabcolsep + 字号
- 🧰 [[#五、技术栈]] — 涉及的类、宏包与命令
- ⚠️ [[#六、遇到的问题（踩坑）]] — 三处误诊 + heredoc 转义坑
- ✅ [[#七、验证结果]] — 编译指标 + 逐页目视验收
- 💡 [[#八、使用建议与遗留事项]] — 宽表格的正确写法与自检方法

---

## 🧨 一、报错概况

**报错原文**（`pdflatex` 输出，节选首个表格处）：

```text
! Missing \endgroup inserted.
! Missing } inserted.
! LaTeX Error: \begin{threeparttable} on input line 86 ended by \end{tabular}.
! Package graphics Error: Division by 0.
! Extra }, or forgotten \endgroup.
! LaTeX Error: \begin{table} on input line 86 ended by \end{threeparttable}.
! LaTeX Error: \begin{document} ended by \end{center}.
! LaTeX Error: \begin{document} ended by \end{tableorg}.
! LaTeX Error: \begin{document} ended by \end{table}.
```

**触发场景**：编译第二篇论文 JPE 投稿稿 `manuscript.tex`（`\documentclass[pdflatex,sn-mathphys-num]{sn-jnl}`）；稿件含 6 个表格，其中 **4 个宽表格**（第 86、379、415、444 行）用 `\resizebox{\textwidth}{!}{% ... \begin{tabular}...\end{tabular} }` 把表格压到页宽。

> [!note] 📌 同根因的多种报错形态（勿被文案误导）
> 同一个根因（**tabular 被盒子宏包裹 × threeparttable 测宽**）会派生**完全不同**的第一条报错，排查时以"是否用了 `\resizebox`/`adjustbox` 包 tabular"为主线：
> - **`Missing \endgroup inserted`** —— 分组失衡的第一表现（最常见第一条）；
> - **`Package graphics Error: Division by 0`** —— `\resizebox` 拿到自然宽度 0，算缩放比时除零；
> - **`\begin{threeparttable} ... ended by \end{tabular}`** —— 环境配对错乱的中段；
> - **`\begin{document} ended by \end{tableorg}`** —— 级联到最外层，看似"整个文档崩了"，实则只在表格处。
>
> <span style="color:#e67e22">另有两条**纯属巧合、与本根因无关**的报错也曾把人带偏（见第六节踩坑）：</span>
> - **`! Undefined control sequence`（`\allowdisplaybreaks`）** —— 只在"最小空文档"里出现：`sn-jnl.cls` 第 1737 行 `\AtBeginDocument{\allowdisplaybreaks}` 依赖用户导言区加载 `amsmath`；空文档没加载才报错，**正式稿已 `\usepackage{amsmath}`，与此无关**。
> - **`! Extra alignment tab has been changed to \cr`** —— 这是**测试文件被 shell heredoc 吃掉了 `\\`** 导致的假象（见踩坑 3），**不是真实故障**。

---

## 🧠 二、根因分析（三层）

| 层 | 结论 | 证据 |
|:--:|:--|:--|
| **① 文件层** | **无问题**——`manuscript.tex` 本身完好：CRLF 换行、43 处表格行尾 `\\` 一个不缺、数据未动 | 字节级检查：`\\` 游程长度=2 共 43 处；表格行如 `Sample & ... & Role \\` 完整 |
| **② 环境层** | <span style="color:#e74c3c">**根因所在**：`sn-jnl.cls` 把 `table` 环境重定义为 `\begin{tableorg}\begin{center}\begin{threeparttable}...`；threeparttable 依赖测量 tabular 自然宽度，被 `\resizebox` 包盒后测到 0</span> | cls 第 1332–1340 行 `\renewenvironment{table}...{\begin{tableorg}\begin{center}\begin{threeparttable}...}{\end{threeparttable}\end{center}\end{tableorg}}`；受控实验见第三节 |
| **③ 工具/会话层** | 无问题——TeX Live 2026 / pdfTeX 正常（同环境最朴素表格 0 错误；`Hello` 文档 0 错误） | 干净目录裸 `tabular`（经 Write 工具写正确 `\\`）编译 0 错误；`adjustbox` 同样触发 34 错误 → 证明是"装盒"这一类宏的通病，非某个宏独有 |

> [!important] 💡 一句话
> <span style="color:#2980b9">**这不是 TeX 坏了、也不是稿件数据错了，而是"把 tabular 装进盒子"与 `sn-jnl` 强制套上的 `threeparttable` 互斥**：threeparttable 要先量出 tabular 的宽度才能排版，`\resizebox`/`adjustbox` 把 tabular 藏进一个宽度待定的盒子，量出来是 0，于是 `graphics` 除零 + 环境配对全乱。</span>

**为什么"缩表到页宽"在别的模板里常见、在 sn-jnl 里就爆？** 普通模板的 `table` 是"透明容器"，`\resizebox` 随便用；但 sn-jnl 为套用 Springer 版式，悄悄把每个 `table` 都塞进 `center` + `threeparttable`。**你写的是 mini 环境的 table，编译时被换成了 threeparttable**，冲突就此埋下。

---

## 📊 三、诊断数据

**受控对照实验**（在含 `sn-jnl.cls` 的目录内，逐个变体单独编译，取首个表格）：

| 变体 | 表格写法 | 编译错误数 | 结论 |
|:--:|:--|:--:|:--|
| **X** | `\centering` + `\resizebox{\textwidth}{!}{tabular}` | **40** | 原始写法，爆 |
| **Z2** | 仅 `\resizebox`（去 centering） | **40** | resizebox 是真凶 |
| **A** | `\begin{adjustbox}{width=\textwidth}tabular\end{adjustbox}` | **34** | 装盒宏通病 |
| **Y** | 两者都去掉（纯 tabular） | **0** | ✅ 干净 |
| **B** | 去 resizebox + `\setlength{\tabcolsep}{2pt}` + `\scriptsize` | **0** | ✅ 干净、无 Overfull |
| **C** | 去 resizebox + `tabular*` + `@{\extracolsep{\fill}}` | **0** | ✅ 干净、无 Overfull |
| **D** | 去 resizebox + `makecell` 表头折行 + `\scriptsize` | **0** | ✅ 干净、无 Overfull |
| （对照） | 干净目录 `\documentclass{article}` + 裸 `{lc}` 表格 | **0** | TeX 安装本身无问题 |

> [!tip] 🔬 关键判据
> - **`\resizebox` 与 `\centering` 都留着 → 40 错；只去 `\resizebox` → 归零**：`\centering` 无害（cls 已自带 `center`，写它只是冗余），真正的元凶是 `\resizebox`。
> - **`adjustbox` 也爆（34 错）**：证明问题出在"把 tabular 装盒"这一**类**操作，不是某一个宏的 bug——换 `adjustbox` 绕不过去。
> - **`tabular*` / `\tabcolsep` / `makecell` 都不装盒 → 全 0 错**：这才是 sn-jnl 里控宽度的正确路子。

---

## 🛠️ 四、修复过程

### 4.1 备份

改动前先备份（安全底线）：

```text
manuscript.tex                        → manuscript.tex.bak_tables_resizefix
manuscript.tex（更早的图号改造前）    → manuscript.tex.bak_20261003_1118
figures/                              → figures_bak_20261003_1119/
```

### 4.2 定点替换（4 处，只改排版写法，不动任何数据）

对 4 个宽表格各做两处改动：

- **去掉开头的盒子**：`\resizebox{\textwidth}{!}{%` + 下一行 `\footnotesize` → 换成 `\setlength{\tabcolsep}{2pt}%` + `\footnotesize`（收紧列间距，替代原来的整体缩放）；
- **去掉收尾的括号**：`\end{tabular}` 下方那行孤立的 `}` 一并删除。

替换脚本（Python，按字节精确匹配，避免误伤）：

```python
raw = open(p, 'rb').read()
a = raw.replace(b'\\resizebox{\\textwidth}{!}{%\r\n\\footnotesize',
                b'\\setlength{\\tabcolsep}{2pt}%\r\n\\footnotesize')
b = a.replace(b'\\end{tabular}\r\n}\r\n\\end{table}',
              b'\\end{tabular}\r\n\\end{table}')
open(p, 'wb').write(b)
```

结果：`resizebox` 残留 **0** 处，`\setlength{\tabcolsep}{2pt}` 插入 **4** 处。

### 4.3 编译

```bash
pdflatex -interaction=nonstopmode manuscript.tex   # 连跑 3 遍令交叉引用收敛
```

---

## 🧰 五、技术栈

- **TeX Live 2026** / **pdfTeX 3.141592653-2.6-1.40.29**（`D:\texlive\2026\bin\windows`）；
- **Springer Nature `sn-jnl.cls`** v0.1（2019/11/18，`pdflatex,sn-mathphys-num` 选项）；
- 宏包：`threeparttable`（cls 内部加载）、`booktabs`、`graphicx`（提供 `\resizebox`）、`adjustbox`、`makecell`、`rotating`；
- 命令：`pdflatex`、`pdftoppm`（渲染验收）、`kpsewhich`（查包路径）。

---

## ⚠️ 六、遇到的问题（踩坑）

1. **误诊一：以为 `sn-jnl.cls` 的换行符是病根。** 该文件是**裸 CR 换行**（1803 个 `\r`、0 个 `\n`，老 Mac 格式），一度当成致命问题并做了 CR→LF 规范化；<span style="color:#e67e22">但用**原始 CR 版**单独编译测试，同样 **0 错误出 PDF**</span>——TeX Live 的 pdfTeX **能识别裸 CR 为行尾**，换行符不是病根（规范化无害，但没必要）。

2. **误诊二：以为缺 `amsmath`。** 最小空文档 `\documentclass{sn-jnl}\begin{document}Hello\end{document}` 在 `\begin{document}` 报 `! Undefined control sequence`（`\allowdisplaybreaks`）——因为 cls 的 `\AtBeginDocument` 用了 amsmath 的命令而空文档没加载。<span style="color:#e67e22">但**正式稿第 12 行已 `\usepackage{amsmath}`**，这条报错与正式稿无关，是"最小样例"引入的干扰。</span>

3. **误诊三（最坑）：shell heredoc 把测试文件里的 `\\` 吃成了单个 `\`。** 用 `cat > t.tex <<'EOF' ... A & B \\ ...` 写测试文件时，表格行尾的 `\\`（TeX 的行分隔）被**吃成单个 `\`**，于是"连最朴素的 `article` 两列表格都报 `Extra alignment tab`"——<span style="color:#e74c3c">一度误判为"TeX 安装整体崩了"</span>。`od -c` 看字节才发现只剩一个反斜杠。<span style="color:#e74c3c">**教训：给 LaTeX 写测试文件必须用 Write 工具或 Python 写文件，绝不能用 shell heredoc（多层转义会吃掉 `\\`）。**</span>

4. **想当然地改了类文件。** 先动手规范化了 `sn-jnl.cls`，事后才验证它并非病根。教训：<span style="color:#2980b9">改动任何"非本次任务对象"的文件前，先用对照实验确认它真的是病根。</span>

---

## ✅ 七、验证结果

**编译指标**（`pdflatex` 连跑 3 遍后）：

| 指标 | 结果 |
|:--|:--|
| 错误数（`^!`） | **0** |
| LaTeX 警告数 | **0** |
| 未定义引用 | **0** |
| Overfull `\hbox`（超页宽） | **0** |
| 输出 | `manuscript.pdf`，**33 页**，8.52 MB |

**逐页目视验收**（`pdftoppm` 渲染后查看）：

| 对象 | 页 | 结果 |
|:--|:--:|:--|
| 表 1 配方与样品编号 | 6 | ✅ 6 列完整、无裁切 |
| 表 2 表征仪器、表 3 FTIR 归属 | 10 / 15 | ✅ 完整 |
| 图 4（S1：FTIR/XRD/TGA 三联） | 14 | ✅ 标注无干涉 |
| 图 6（S2：溶胀/保水四联） | 19 | ✅ 四联完整 |
| 图 7（S3：耐盐/缓释/力学/降解四联） | 21 | ✅ 四联完整 |
| 表 4 对比、图 8（S4：热图/雷达/柱状/照片） | 23 / 24 | ✅ 表 4 六列、图 8 四联完整 |
| 表 5 消融（8 列）、表 6 盆栽（7 列） | 24 / 26 | ✅ 全部列完整、无裁切、无溢页 |

---

## 💡 八、使用建议与遗留事项

- **sn-jnl（及多数 Springer Nature 模板）控表格宽度，禁用"装盒"宏**：<span style="color:#2980b9">**不要**用 `\resizebox` / `adjustbox` 缩表格</span>。正确做法：
  1. `\setlength{\tabcolsep}{2pt}`（或 3pt）收紧列间距；
  2. 按需降字号：`\footnotesize` → `\scriptsize`；
  3. 表头过长用 `makecell`（`\makecell[c]{上行\\下行}`）折行；
  4. 或用 `\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}...}` 拉伸到页宽。
- **识别口诀**：**sn-jnl 稿 + 表格处 `Missing \endgroup` / `Division by 0` / `threeparttable … ended by tabular` → 先查有没有 `\resizebox` / `adjustbox`。**
- **自检**：改完跑 `pdflatex` 看**是否 0 错 + 无 `Overfull \hbox`**；再 `pdftoppm` 渲染表格所在页目视确认无裁切。
- **✅ 遗留已闭环**：本次修复后，第二篇论文 LaTeX 稿的**图表替换 + 编译**全部完成（8 图 6 表，0 错 0 警 33 页）。
- **待办**：同步替换 **JPE Word 投稿稿**的图（与 LaTeX 保持一致，任务 #14）；`sn-jnl.cls.orig_cr`（换行备份）视需要清理。

---

## 🔗 相关笔记

- [[00-报错统计台账]] — 全局统计（本篇计入 **F22**）
- [[论文结构与写作顺序（SCI三区）]] — 本篇报错发生的任务背景（第二篇论文 JPE 投稿稿编译）
