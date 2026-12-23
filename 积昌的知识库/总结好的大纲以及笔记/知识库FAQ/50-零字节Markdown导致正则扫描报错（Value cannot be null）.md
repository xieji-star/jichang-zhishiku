---
title: "零字节 Markdown 导致正则扫描报错（Value cannot be null）"
type: "知识库 FAQ / 报错修复"
date: 2026-12-23
created: 2026-12-23
updated: 2026-12-23
tags:
  - 知识库FAQ
  - PowerShell
  - 空值处理
  - 去重扫描
source: "2026-12-23 整理微信文件传输助手时的本地去重基线扫描"
---

# 🧩 零字节 Markdown 导致正则扫描报错（Value cannot be null）

> [!summary] 概要 / Summary
> **English:** A zero-byte placeholder file inside Obsidian's internal theme folder made `Get-Content -Raw` return `$null`; passing that value directly to a regular-expression API raised `Value cannot be null (Parameter 'input')`. The knowledge-base content was intact. The scan was fixed by excluding `.obsidian`, using a null-safe UTF-8 reader, and skipping empty text.
>
> **简体中文：** Obsidian 内部主题目录中的零字节占位文件使 `Get-Content -Raw` 返回 `$null`，再把它直接传给正则表达式接口就报出 `Value cannot be null (Parameter 'input')`。知识库正文没有损坏；通过排除 `.obsidian`、改用可安全处理空值的 UTF-8 读取方式并跳过空文本，扫描已恢复。

## 相关笔记

- [[00-报错统计台账]] — 本问题已登记为 F45。

## 索引

- 🚨 [[#1. 报错概况]] — 还原 PowerShell 报错原文与触发位置
- 🔍 [[#2. 三层根因分析]] — 区分零字节文件、扫描逻辑与 PowerShell 空值语义
- 🧪 [[#3. 诊断数据]] — 列出目录、文件大小与复现结果
- 🛠️ [[#4. 修复过程]] — 给出可复用的空值安全扫描写法
- ✅ [[#5. 验证结果]] — 汇总复扫结果与数据完整性
- 🛡️ [[#6. 使用建议与遗留事项]] — 说明后续扫描的防护规则与边界

## 1. 报错概况

### 1.1 报错原文

任务是在整理微信「文件传输助手」前，扫描本地笔记的 `source_url`、`source` 与 `title`，建立去重基线。命令在统计标题时抛出以下异常：

```text
MethodInvocationException:
Exception calling "Matches" with "2" argument(s):
"Value cannot be null. (Parameter 'input')"
```

- 🔥 **<span style="color:#e74c3c">直接触发点是 `[regex]::Matches($text, ...)`。</span>** 其中 `$text` 为空值，不是正则表达式本身有语法错误。
- ⚠️ **<span style="color:#e74c3c">报错不等于 Markdown 损坏。</span>** 后续逐文件使用 .NET UTF-8 读取并捕获异常，结果 `ERROR_COUNT=0`。
- 📌 **<span style="color:#2980b9">报错发生在知识库去重扫描阶段。</span>** 微信桌面端与小程序并未因此被修改。

## 2. 三层根因分析

| 层级 | 诊断结果 | 结论 |
|---|---|---|
| 文件层 | `自动维护知识库/.obsidian/themes/Wasp/未命名.md` 为 0 字节 | 🔍 **<span style="color:#2980b9">这是合法的编辑器主题占位文件</span>**，不是待整理资料 |
| 流程层 | 递归扫描包含 `.obsidian` 内部目录；读取后未判断 `$null`/空串 | 🔥 **<span style="color:#e74c3c">扫描边界过宽且缺少空值保护</span>** |
| 工具层 | Windows PowerShell 的 `Get-Content -Raw` 对零字节文件返回 `$null` | 📊 **<span style="color:#e67e22">`$null` 传入正则接口即触发参数异常</span>** |

### 2.1 为什么 `.obsidian` 不该进入内容基线

`.obsidian`（Obsidian 的应用配置与插件目录）包含主题、缓存和插件内部文件，并不是用户知识内容。把它们纳入 Markdown 基线既没有去重价值，也会增加解析噪声。

- 🛡️ **<span style="color:#e74c3c">内容扫描应排除 `.obsidian`。</span>**
- 💡 **<span style="color:#2980b9">零字节文件应被跳过而不是修改。</span>** 没有理由为了适配脚本而给主题占位文件写入内容。

## 3. 诊断数据

### 3.1 空文件定位

对 `总结好的大纲以及笔记/` 与 `自动维护知识库/` 的 Markdown 文件做只读检查，得到：

- 📊 **<span style="color:#e67e22">`ZERO_COUNT=1`</span>**：唯一零字节文件为 `自动维护知识库/.obsidian/themes/Wasp/未命名.md`。
- 📊 **<span style="color:#e67e22">`ERROR_COUNT=0`</span>**：改用 .NET 逐文件读取并捕获异常后，没有发现其他读取错误。
- ⭐ **<span style="color:#e74c3c">零字节文件只存在于编辑器内部主题目录。</span>** 未发现用户正文笔记为空。

### 3.2 复现链

1. 列出 Markdown 文件，未排除 `.obsidian`。
2. 对 `未命名.md` 执行 `Get-Content -Raw -Encoding UTF8`，得到 `$null`。
3. 未判断空值，直接把 `$null` 交给 `[regex]::Matches()`。
4. .NET 正则接口要求输入为非空字符串，抛出 `Value cannot be null. (Parameter 'input')`。

> [!note] 技术名词
> `$null` 是 PowerShell（微软的命令行自动化环境）中的“无值”对象；`[regex]::Matches()` 是 .NET 正则匹配方法，输入参数必须是字符串。

## 4. 修复过程

### 4.1 修复策略

- 🔥 **<span style="color:#e74c3c">排除 `.obsidian` 内部目录。</span>** 只扫描真正承载知识的 Markdown。
- 💡 **<span style="color:#2980b9">改用 `[System.IO.File]::ReadAllText()` 显式读取 UTF-8。</span>** 适合中文路径与中文内容。
- ⚠️ **<span style="color:#e74c3c">读取后先检查 `$null` 与长度。</span>** 空文本进入后续正则前直接跳过。
- 📌 **<span style="color:#2980b9">逐文件捕获异常并汇总。</span>** 单个损坏文件不会阻断整个基线统计。

### 4.2 可复用的安全写法

```powershell
$roots = @('总结好的大纲以及笔记', '自动维护知识库')
$errors = @()

foreach ($root in $roots) {
    Get-ChildItem -LiteralPath $root -Recurse -File -Filter '*.md' -Force |
        Where-Object { $_.FullName -notmatch '\\.obsidian\\' } |
        ForEach-Object {
            try {
                $text = [System.IO.File]::ReadAllText(
                    $_.FullName,
                    [System.Text.Encoding]::UTF8
                )
                if (-not [string]::IsNullOrEmpty($text)) {
                    $title = [regex]::Match(
                        $text,
                        '(?m)^title:\s*["'']?([^\r\n"'']+)'
                    )
                    # 继续提取 source_url / source / title
                }
            }
            catch {
                $errors += "$($_.FullName): $($_.Exception.Message)"
            }
        }
}
```

### 4.3 本次数据处理

- 🛠️ **<span style="color:#2980b9">未修改零字节占位文件。</span>** 它属于 Obsidian 主题内部资源，保留原状。
- 🛠️ **<span style="color:#2980b9">未修改任何被扫描的正文笔记。</span>** 修复只发生在本次命令的读取方式与筛选边界。
- 📊 **<span style="color:#e67e22">修复后的错误列表为空。</span>** `ERRORS=0`。

## 5. 验证结果

| 检查项 | 结果 | 判定 |
|---|---|---|
| 空文件定位 | 仅 `.obsidian/themes/Wasp/未命名.md`，0 字节 | ✅ 与报错链吻合 |
| 空值安全读取 | 遍历后 `ERROR_COUNT=0` | ✅ 其余 Markdown 可读 |
| 排除编辑器内部目录 | 不再读取 `.obsidian` | ✅ 边界正确 |
| 用户正文完整性 | 未发现零字节用户笔记 | ✅ 数据未受本次报错影响 |

- ✅ **<span style="color:#e74c3c">修复已通过只读复扫验证。</span>**
- 📊 **<span style="color:#e67e22">验证结果：`ERROR_COUNT=0`。</span>**
- 💡 **<span style="color:#2980b9">此类空值属于输入边界，不是知识内容损坏。</span>**

## 6. 使用建议与遗留事项

### 6.1 后续扫描规则

1. 扫描知识内容时排除 `.obsidian`、插件缓存等应用内部目录。
2. 对文件内容先检查非空，再进入正则、YAML 或 Markdown 解析器。
3. 批量读取时记录每个文件的异常，不要因为单个文件中断整轮任务。
4. 零字节编辑器占位文件不要为适配脚本而补内容；应通过边界筛选解决。

### 6.2 遗留事项

- 📌 **<span style="color:#2980b9">无需修复零字节主题占位文件。</span>** 它不是用户资料，保持原状最安全。
- ⚠️ **<span style="color:#e74c3c">若未来用户正文笔记出现零字节，应作为独立的数据问题处理。</span>** 届时不能仅跳过，需要从备份或来源恢复。
- ⭐ **<span style="color:#e74c3c">判断原则：先确认文件职责，再决定跳过、修复或恢复。</span>**

## 原始材料

- 本次没有生成额外附件或中间文件；备份为 [[原始文件备份/00-报错统计台账-20261223-before-error50.md]]。
