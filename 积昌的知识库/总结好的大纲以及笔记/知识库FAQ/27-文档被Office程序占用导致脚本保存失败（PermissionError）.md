---
title: "27-文档被 Office 程序占用导致脚本保存失败（PermissionError）"
type: "知识库 FAQ / 报错归档"
date: 2026-10-01
created: 2026-10-01
updated: 2026-10-01
tags:
  - 报错归档
  - 文件被占用
  - PermissionError
  - Word
  - docx
  - python-docx
  - 文档一致性
source: "第二篇论文初稿（中文版）Word 重新生成时触发；由「知识库报错修复」skill 归档"
---

# 27 文档被 Office 程序占用导致脚本保存失败

> [!summary] 📊 报错统计速览（截至 2026-10-01）
> **本文档累计报错事件**：<span style="color:#e74c3c">**1 次**</span>（原始 1 次 + 复发 0 次）
>
> | 根因 | 台账累计 | 主要发生地 |
> |:--|:--:|:--|
> | 目标文件被 Office 程序占用、脚本覆盖写入被拒（PermissionError） | <span style="color:#e74c3c">**1**</span> | 第二篇论文初稿 Word 生成（`论文初稿（中文版）.docx`） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!abstract] 📝 概要
> 用脚本（python-docx）**覆盖生成**一份 Word 文档时，若该文档**正被 Word（WINWORD.EXE）打开**，Python 会抛 <span style="color:#e74c3c">**`PermissionError: [Errno 13] Permission denied`**</span>，保存失败。<span style="color:#2980b9">根因不在脚本、也不在文件本身，而在 Windows 的**文件独占锁**：Word 打开文档时会持锁并留下 `~$<文件名>.docx` 锁文件，任何「以写模式重新打开同名文件」的尝试都会被拒。</span> 处置有两条路：① 关闭 Word 后重跑（写入正名）；② 脚本**兜底另存**为 `..._修订版.docx`（内容不丢，但需用户手工取舍）。本篇记录该故障的完整诊断、两种处置与自检方法。

## 🔍 快速索引

- 🧨 [[#一、报错概况]] — 报错原文与触发场景
- 🧠 [[#二、根因分析（三层）]] — 文件独占锁，非脚本缺陷
- 📊 [[#三、诊断数据]] — 进程、锁文件、报错栈
- 🛠️ [[#四、修复过程]] — 兜底另存 + 关闭 Word 后写正名
- 🧰 [[#五、技术栈]] — 涉及的组件与命令
- ⚠️ [[#六、遇到的问题（踩坑）]] — 覆盖保存、删除、移动都会被锁拦
- ✅ [[#七、验证结果]] — 两份 docx 的一致性核对
- 💡 [[#八、使用建议与遗留事项]] — 先关闭再重跑；禁止硬删锁文件

---

## 🧨 一、报错概况

**报错原文**（Python 栈末段）：

```text
  File "...\docx\opc\phys_pkg.py", line 109, in __init__
    self._zipf = ZipFile(pkg_file, "w", compression=ZIP_DEFLATED)
  File "...\zipfile.py", line 1383, in __init__
    self.fp = io.open(file, filemode)
PermissionError: [Errno 13] Permission denied: '论文初稿（中文版）.docx'
```

**触发场景**：按水导方法论重写初稿后，用 `_gen_zh.py`（python-docx 脚本）**覆盖生成** `论文初稿（中文版）.docx`；此前用户已在 **Word** 中打开该文件阅读，<span style="color:#e67e22">同一文件被两个进程同时以「写」的意图访问</span>，脚本侧被拒。

> [!note] 📌 同根因的其他报错形态
> 「文件被占用」这一根因，在不同操作下会表现为**完全不同的报错文案**（与 [[12-GitHub推送被Secret-Scanning拦截（快照含API密钥）|F14]] 的 `Device or resource busy` 同源）：
> - **覆盖写入** → `PermissionError: [Errno 13] Permission denied`（本篇）；
> - **删除目录** → `Device or resource busy`（见 F14）；
> - **移动/重命名** → 目标被占用时同样报 `PermissionError`（Windows 上移动会覆盖目标时尤其如此）。
> 因此**不要被报错文案误导**，以「是否有其他进程持有该文件」为判别主线。

---

## 🧠 二、根因分析（三层）

| 层 | 结论 | 证据 |
|:--:|:--|:--|
| **① 文件层** | **无问题**——目标 docx 未损坏、体积正常（186 KB），可被 Word 正常打开 | Word 本身就是打开方；旧版内容完整可读 |
| **② 环境层** | <span style="color:#e74c3c">**根因所在**：`WINWORD.EXE`（Word）正打开该 docx，持有**独占文件锁**</span> | `tasklist` 见 `WINWORD.EXE PID 32216`；同目录存在锁文件 `~$初稿（中文版）.docx`（162 B） |
| **③ 工具/会话层** | 无问题——脚本与 python-docx 均正常（英文版 docx 同脚本、同会话**一次写成功**） | 同一脚本先写 `论文初稿（全文）.docx` 成功，再写中文版被拒 |

> [!important] 💡 一句话
> <span style="color:#2980b9">**这不是「脚本 bug」，而是 Windows 的文件占用机制**：Word 打开文档 = 独占锁 + `~$` 锁文件；任何覆盖写、删除、跨文件移动都会被系统拒绝，直到 Word 关闭。</span>

**什么是 `~$` 锁文件（owner file）？** Word（及 Excel/PowerPoint）打开文档时，会在**同目录**生成一个以 `~$` 开头的隐藏文件，记录 <span style="color:#e67e22">「谁打开了它」</span>。只要该文件存在，就说明有 Office 进程持有此文档——**它是判断「文件是否被占用」最快的信号**，比逐个查进程更直接。

---

## 📊 三、诊断数据

| 观测项 | 结果 |
|:--|:--|
| 报错对象 | `论文初稿（中文版）.docx`（186 828 B） |
| 报错时刻 | 2026-10-01 22:26 |
| 锁文件 | `~$初稿（中文版）.docx`（162 B，确认存在） |
| 占用进程 | `WINWORD.EXE` PID **32216**（Console 会话，内存约 528 MB） |
| 同会话对照 | 英文版 `论文初稿（全文）.docx` 同脚本**写成功**（未被占用）→ 排除脚本/环境问题 |
| 报错栈定位 | `python-docx → opc/phys_pkg.py → zipfile`，即**打开目标文件用于写入**这一步被拒 |

---

## 🛠️ 四、修复过程

### 4.1 立即处置（本次采用）：脚本兜底另存

在生成脚本里把「保存」改为**先试正名、失败则另存**，<span style="color:#2980b9">保证内容不丢、任务不被卡死</span>：

```python
out = "论文初稿（中文版）.docx"
try:
    doc.save(out)
except PermissionError:
    out = "论文初稿（中文版）_修订版.docx"
    doc.save(out)
    print('NOTE: canonical file locked by Word; wrote fallback instead.')
```

本次结果：正名被锁 → 兜底写入 <span style="color:#e67e22">`论文初稿（中文版）_修订版.docx`</span> 成功。

### 4.2 根治：关闭 Word 后重跑

1. 在 Word 中**关闭** `论文初稿（中文版）.docx`（锁文件 `~$…` 随之消失）；
2. 重跑生成脚本 → 正名写入成功；
3. 按用户指令再决定是否清理 `_修订版.docx`（<span style="color:#e74c3c">删除需用户明确指令</span>）。

---

## 🧰 五、技术栈

- **Python 3.13** + **python-docx**（`docx`）——生成 Word；
- **Windows 文件锁机制**（Office owner file `~$`）——故障来源；
- 命令：`tasklist | findstr WINWORD`（查占用进程）、`ls ~$*.docx`（查锁文件）。

---

## ⚠️ 六、遇到的问题（踩坑）

1. **覆盖写被拒后，删除 / 移动同样会被拒**——别以为换 `os.replace()` 或 `shutil.move()` 能绕过，Windows 上移动覆盖同一目标文件一样报 `PermissionError`；<span style="color:#e74c3c">被占用时唯一可靠动作是「换文件名写」或「等占用方释放」</span>。
2. **不要硬删 `~$` 锁文件**——它随 Office 关闭自动消失；手工强删可能造成 Office 状态错乱，也不解决「进程仍持锁」的事实。
3. **英文版成功 ≠ 中文版也能成功**——两个 docx 是**不同文件**，锁是「按文件」的；<span style="color:#e67e22">同批次生成时必须逐个判断，不能假设「一份能写、全域能写」</span>。

---

## ✅ 七、验证结果

| 交付物 | 段落数 | 表格数 | 黄底高亮 run 数 |
|:--|:--:|:--:|:--:|
| `论文初稿（全文）.docx`（英文） | 198 | 6 | 220 |
| `论文初稿（中文版）_修订版.docx`（中文） | 198 | 6 | 220 |

中英两版**段落数、表格数、高亮数据点数完全一致**，确认重写后的内容已同步进两个 Word 文档。

---

## 💡 八、使用建议与遗留事项

- **惯例**：凡「脚本生成 Word/Excel 并覆盖已有文件」的任务，**先确认目标文件未在 Office 中打开**；脚本侧一律带「兜底另存」，避免任务整体失败。
- **识别口诀**：<span style="color:#2980b9">**见 `~$` 锁文件 = 有 Office 进程持锁**</span>；`PermissionError`（写）/ `Device or resource busy`（删）多为同一根因。
- **✅ 遗留已闭环（2026-10-01 22:30）**：用户关闭 Word 后，`~$` 锁文件随之消失、文件独占测试通过；重跑 `_gen_zh.py` **正名写入成功**（日志 `saved: 论文初稿（中文版）.docx | chapters: 7`，无兜底提示）。三份 docx 内容统计一致：**198 段 / 6 表 / 220 高亮 run（正文 154 + 表格 66）**。
- **待办**：`论文初稿（中文版）_修订版.docx` 与正名内容已完全一致（187777 B），成为冗余副本，**其去留待用户明确指令**再处理（涉及删除，不擅自动手）。

---

## 🔗 相关笔记

- [[00-报错统计台账]] — 全局统计（本篇计入 **F21**）
- [[12-GitHub推送被Secret-Scanning拦截（快照含API密钥）]] — 同源根因（F14 `Device or resource busy`，文件被占用）
- [[论文结构与写作顺序（SCI三区）]] — 本篇报错发生的任务背景（论文初稿 Word 生成）
