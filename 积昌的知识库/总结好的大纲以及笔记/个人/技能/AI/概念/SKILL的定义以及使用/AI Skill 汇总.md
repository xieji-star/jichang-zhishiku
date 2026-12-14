---
title: "AI Skill 汇总（跨软件合并版）"
type: AI工具清单
date: 2026-12-08
author: 知识库整理
tags:
  - AI Skill
  - Skill
  - Claude Code
  - Codex
  - Antigravity
  - Gemini
  - mattpocock
  - Superpowers
  - deep-research
  - z-writing-editor
source:
  - "[[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/Claude Code 从 0 到 1 完全使用教程（Obsidian版）.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 入门与 GitHub 协作开发指南/Claude Code 入门与 GitHub 协作开发——完整使用指南（Obsidian版）.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex使用教程/Codex 零基础系统入门教程.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/SKILL的定义以及使用.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/skill调用指南.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/其他/2026-12-07-别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流，附完整提示词/2026-12-07-别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流，附完整提示词.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-28-有Google pro会员看过来，有用，真的太有用了/2026-11-28-有Google pro会员看过来，有用，真的太有用了.md]]"
created: 2026-12-08
updated: 2026-12-08
---

# AI Skill 汇总（跨软件合并版）

> [!summary] 概要
> 本文是 **Claude Code、Codex、Antigravity 三大 AI 软件目录 + SKILL 概念目录的 Skill 条目大合并**。三个软件目录里的 Skill 文档、概念目录里的机制与治理文章，去重后统一整理为一份：先讲 **Skill = 文件夹 + `SKILL.md`** 与三层按需加载，再按 **通用工具、工程开发、写作内容、设计前端、视频动效** 五类列出可安装 Skill——包括 `Find-Skill`、`Skill Creator`、`Superpowers`、`mattpocock/skills`（25 个成文技能里的 22 个主干）、`deep-research`、`z-writing-editor`、`article-gif`、WeSight 内置三件套、`gemini-frontend-design`、`vibe-motion/skills`、`gbro-collage-broll`、`ffmpeg-skill`、`rea-video` 等；最后附 **资源仓库、安装与触发规则、技能治理（Skill Shadowing）** 和**本地 61 个已装 Skill 的指路表**。<span style="color:#e67e22">**同一条目只记录一次；插件条目不在本文，请看三份对应的插件汇总。**</span>

> [!warning] 使用提醒
> - <span style="color:#e74c3c">**别把 Skill 和插件混为一谈**：Skill 是“一个文件夹 + 一份说明文档”，插件则是把 Skill / SubAgent / Hook / MCP 打包起来的集装箱；三份插件汇总见 [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 插件汇总|Claude Code 插件汇总]]、[[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总|Codex 插件汇总]]、[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总|Antigravity 插件汇总]]。
> - **装之前先读 SKILL.md**：`.md` 文件是可读纯文本，<span style="color:#e67e22">**先看清它会读写哪些文件、调用哪些命令，再决定装不装**</span>；本地已有 `/skill安全审查` 可在安装前扫描风险。
> - **同名不等于同源**：<span style="color:#e74c3c">**Claude Code 生态的 `Frontend-Design` 与 Gemini 官方的 `gemini-frontend-design` 是两个不同 Skill**</span>，本文分开记录，不要混装、混记。
> - **mattpocock 两条安装路线只能二选一**：插件市场与 `npx` 都装会让每个技能多出一份；走 `npx` 路线时<span style="color:#2980b9">**“初始化的那个”必须勾选，装完还要跑 `/setup-matt-pocock-skills`**</span>。
> - **技能库不是越大越好**：Databricks 实测 52 个技能就掉 8%、202 个掉 21%——<span style="color:#e67e22">**先少装、按项目装、定期清理**</span>，比一次性装齐全更划算。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/SKILL的定义以及使用|SKILL 的定义以及使用]] — Skill 结构、三层按需加载与秋之 Skill Creator 的概念手册
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/skill调用指南|Skill 调用指南]] — 本地 61 个已装 Skill 的逐条介绍与调用方法；本文第十一节只做分类指路
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！|2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！]] — Skill Shadowing 与技能断舍离的完整论证
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？|27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？]] — mattpocock/skills 的深度拆解与安装路线
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill|让 Neon 变得更强，推荐两个官方 Skill]] — deep-research、gemini-frontend-design 与 article-gif 提示词
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）|Codex + Obsidian 公众号创作工作流（WeSight 开源插件）]] — 甲木/小李排版、10 万+标题、数据分析三款内置 Skill 的出处
- [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 插件汇总|Claude Code 插件汇总]]、[[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总|Codex 插件汇总]]、[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总|Antigravity 插件汇总]] — 插件内容的统一去处

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| **mattpocock/skills** | 25 个成文工程技能、54 个条目、MIT 协议 | [github.com/mattpocock/skills](https://github.com/mattpocock/skills) | 原文给出 |
| **google-gemini/demolab** | Gemini 官方示例仓库，`deep-research` 与 `gemini-frontend-design` 所在 | github.com/google-gemini/demolab（由安装命令推断，原文未单独给出完整地址） | 原文给出（命令中） |
| **vibe-motion/skills** | 动效 + 声音 Skill 套件（2059 Star） | [github.com/vibe-motion/skills](https://github.com/vibe-motion/skills) | 原文给出 |
| **gbro-collage-broll** | 黄底报纸网点拼贴 B-roll Skill | [github.com/pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 原文给出 |
| **ffmpeg-skill** | 把 FFmpeg 常用操作封装成 Skill，用中文指挥 AI 剪视频 | [github.com/kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 原文给出 |
| **rea-video** | 视频逐镜头拆解：构图、运镜、灯光、生成方式判定 | [github.com/JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | 原文给出 |
| **skills.sh** | 技能注册站：54 个 mattpocock 技能、合计 2500 万+ 安装量 | 原文仅提及站点名，未给链接 | 原文提及 |
| **lobehub** | Skill 合集网站，可按分类查找或看精选推荐 | 原文仅提及站点名，未给链接 | 原文提及 |
| 安装命令（mattpocock·插件市场） | 订阅式、只读、随作者更新 | `claude plugins install mattpocock-skills` | 原文给出 |
| 安装命令（mattpocock·npx） | 技能文件复制进项目，可自行修改 | `npx skills@latest add mattpocock/skills` | 原文给出 |
| 安装命令（deep-research） | Gemini 官方深度调研 Skill | `npx skills add google-gemini/demolab --skill deep-research -g -y` | 原文给出 |
| 安装命令（gemini-frontend-design） | Gemini 官方前端设计 Skill | `npx skills add google-gemini/demolab --skill gemini-frontend-design -g -y` | 原文给出 |
| 安装命令（z-writing-editor） | 把 4 步编辑流做成 Skill | `npx skills add tjxj/z-skills --skill z-writing-editor` | 原文给出 |

## 索引

- 🧩 [[#一、Skill 机制速览]] — 文件夹 + SKILL.md 与三层按需加载
- 🛠️ [[#二、通用工具类 Skill]] — Find-Skill、官方 Skill Creator 与秋之改良版
- 🏗️ [[#三、工程开发类 Skill]] — Superpowers、卡帕西 Skill 与 mattpocock 全套纪律
- ✍️ [[#四、写作内容类 Skill]] — 深度调研、4 步编辑流、动图与公众号三件套
- 🎨 [[#五、设计前端类 Skill]] — Frontend-Design 与 Gemini 官方同名不同源
- 🎬 [[#六、视频动效类 Skill]] — 动效、B-roll、FFmpeg 剪辑与镜头拆解
- ⚙️ [[#七、各工具的内置 Skill 与命令]] — /simplify、/learn 与各软件支持边界
- 📦 [[#八、资源仓库与技能市场]] — 官方仓库、社区技能站与 Star 快照
- 📥 [[#九、安装与触发规则]] — 放哪、怎么装、怎么叫起来
- 🧹 [[#十、技能治理：别让技能库把 AI 变笨]] — 过期、冲突、遮蔽与断舍离
- 🗂️ [[#十一、本地已装 Skill 索引（指路）]] — 61 个本地 Skill 的分类速查入口
- 📚 [[#十二、来源文档]] — 本汇总的合并出处

## 一、Skill 机制速览

**Skill（技能包）** 的本质是一个**文件夹 + 一份 `SKILL.md`**，写明 AI 做某一类活时该走什么顺序。它跟每次开对话都要加载一遍的项目说明文件不一样——<span style="color:#2980b9">**只在被触发的那一次进上下文，平时不占位置。**</span>

### 1.1 文件夹结构

```
my-skill/
├── SKILL.md       ← 必需：元信息 + 指令
├── references/    ← 可选：按需加载的参考资料
├── scripts/       ← 可选：可执行脚本（AI 只执行不读取）
└── assets/        ← 可选：资源文件（图片等）
```

### 1.2 三层按需加载（渐进式披露）

| 层级 | 名称 | 加载时机 |
|:---:|:---|:---|
| **第 1 层** | **Metadata（元信息）** | **始终加载**——每次对话 AI 都会看到所有 Skill 的 name + description |
| **第 2 层** | **Instructions（指令）** | **触发时加载**——当 AI 判断需要用到该 Skill 时，加载完整 `SKILL.md` |
| **第 3 层** | **Resources（资源）** | **按需加载**——references 在需要查阅时加载，scripts 只执行不读取 |

<span style="color:#e67e22">**这套设计的前提是“目录要短、描述要准”**</span>——技能库一膨胀，第 1 层就会反过来变成负担，详见第十节。

### 1.3 Skill 与插件、MCP 的关系

- **Skill**：一份说明文档，教 AI 某类活的做法；
- **MCP**：给 AI 挂载外部工具与数据源的协议；
- **插件**：把 Skill、CLI、MCP 甚至 SubAgent、Hook 打包在一起的“集装箱”。

<span style="color:#2980b9">**装一个插件可能一次得到 Skill + MCP + Hook，也可能只有其中一样；而本文只收 Skill 本身。**</span>

## 二、通用工具类 Skill

### 2.1 Find-Skill（查找和安装技能）

| 项目 | 内容 |
|:---|:---|
| **功能** | 查找并安装来自 Agent Skill 开放生态的技能；找不到的也可以直接把链接发给 AI 代装 |
| **获取方式** | 在 Claude Code 中把 GitHub 链接给它安装；在 Codex 中先装 `find-skill`，之后用自然语言让它下载 |
| **记录口径** | 该 Skill 在《Claude Code 从 0 到 1》与《Codex 零基础系统入门教程》两处出现，**合并为一条** |

💡 <span style="color:#2980b9">**它是“找技能的技能”**：先装上它，后续装社区 Skill 就不必每次手扒仓库。</span>

### 2.2 Skill Creator（官方）

- **功能**：通过问答引导你创建自己的 Skill，或优化已有 Skill；
- **来源与安装**：《Claude Code 入门与 GitHub 协作开发指南》把它列为新手必装之一，按原文口径用 `/plugin install 技能名` 安装（原文未单独给出仓库地址）；
- **进阶用法**：<span style="color:#e67e22">**把整个技能库交给它做“纯文本审查”，揪出过期补丁、冲突规则与职责重叠**</span>——具体清理提示词见第十节；
- **记录口径**：该 Skill 在《入门与 GitHub 协作开发指南》《管得越多》《Claude Code 从 0 到 1》等多处出现，**合并为一条**。

### 2.3 秋之 Skill Creator（改良版）

- **定位**：基于 Skill Creator 改良的**交互式、小白友好**创建工具，用选择题一步步追问，按上下键即可完成；
- **安装**：下载后放进 `.claude/skills/` 文件夹；
- **使用**：在 Claude Code 里说“我要创建一个 Skill”，或直接用斜杠命令调用；问完会核对方案，确认后自动生成全部 Skill 文件，并拟几个测试案例跑一遍。

> [!note] 与官方 Skill Creator 的区别
> 官方版是通用问答式创建；秋之版是<span style="color:#2980b9">**在官方版基础上做选择题交互改良**</span>的本地工具。两者同名不同物，**分开记录、按需选用**。

## 三、工程开发类 Skill

### 3.1 Superpowers（工程方法论的“总教头”）

**新手版三件套**（《Claude Code 入门与 GitHub 协作开发指南》口径，按 `/plugin install 技能名` 安装）：

| 命令 | 作用 |
|:---|:---|
| `/brainstorm` | 苏格拉底式提问，帮你理清需求 |
| `/write-plan` | 把任务拆解为 2~5 分钟的小任务 |
| `/execute-plan` | 按计划执行 |

**本地整合版**：知识库 `.claude/skills/代码设计/` 聚合入口已把 `superpowers` 整合为**引擎 A（方法论层）**，内含 **14 个子技能**：`brainstorming`、`writing-plans`、`executing-plans`、`subagent-driven-development`、`dispatching-parallel-agents`、`test-driven-development`、`systematic-debugging`、`verification-before-completion`、`requesting-code-review`、`receiving-code-review`、`using-git-worktrees`、`finishing-a-development-branch`、`writing-skills`、`using-superpowers`；引擎 B（`oh-my-claudecode`）负责 19 个专业 Agent 的编排。

> ⚠️ 《管得越多》提醒：<span style="color:#e74c3c">**旧版 Superpowers 曾与 GPT-6 Astra 起冲突，导致模型“分不清东西南北”、Token 消耗反而上升**</span>；新模型下使用前建议先跑小任务验证，必要时按第十节做清理或换用新版。

### 3.2 卡帕西 Skill（Claude Code 生态推荐）

- **功能**：基于卡帕西经验总结，提升编码表现；
- **获取方式**：《Claude Code 从 0 到 1》推荐表口径——把 GitHub 链接给 Claude Code 安装；
- <span style="color:#e67e22">**原文只给了名称与用途，未给仓库地址**</span>，安装时请按名称在 GitHub 检索并核对来源。

### 3.3 mattpocock/skills（25 个成文技能，四个核心动作）

**先纠正数字**：Star 27 万+、Fork 2 万+、MIT 协议；技能注册站 skills.sh 上挂着 **54 个技能、合计 2500 万+ 安装量**，但<span style="color:#e74c3c">**真正配了文档页的只有 25 个（工程类 18 个、生产力类 7 个）**</span>，`misc/`（4 个）与 `in-progress/`（9 个）不出文档、不承诺明天还在。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/img_3.png|760]]

*▲ 图1：mattpocock/skills 仓库页实时截图——Star 数、Fork 数与目录结构一览。*

**四个可复用的内核动作**（其余技能都是它们的入口）：

1. **动手前把问题问干净**；
2. **一次只推进一小片**；
3. **出问题先造复现再谈原因**；
4. **持续把模块做深**。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/img_4.png|760]]

*▲ 图2：盘问的循环——AI 一次只抛一个问题，你答完它再抛下一个，直到需求里的岔路全部摊开。*

**22 个主干技能（去重后按用途分组）：**

| 用途 | 技能 | 一句话说明 |
|:---|:---|:---|
| 需求盘问 | `grilling` | “盘问”动作的原语，被多个技能调用 |
| 需求盘问 | `grill-me` | AI 反过来一次问你一个问题，直到需求岔路全部摊开（安装量第一，120 万次） |
| 需求盘问 | `grill-with-docs` | 边问边收拾项目术语，写进 `CONTEXT.md`；文件全文只有一行，安装 110 万次 |
| 需求盘问 | `ask-matt` | 50 多个技能不知道挑哪个时，描述项目让它替你挑 |
| 规格与工单 | `to-spec` | 把对话收成规格文档丢进 issue 跟踪器 |
| 规格与工单 | `to-tickets` | 把规格切成一张张工单，写清谁挡着谁 |
| 规格与工单 | `triage` | issue 堆积时按状态机逐个过一遍 |
| 实现纪律 | `implement` | 照规格或工单动手，期间按 `/tdd` 节奏推进 |
| 实现纪律 | `tdd` | 红绿循环：先写注定跑不过的测试，再写刚好变绿的实现 |
| 排错与审查 | `diagnosing-bugs` | 先造一条能稳定复现的命令并亲手跑通，做不到就不许猜原因 |
| 排错与审查 | `code-review` | 提交前两条线：守项目规范 + 是否真实现了需求 |
| 架构体检 | `improve-codebase-architecture` | 扫整个仓库挑出值得收拾的模块，生成 HTML 报告；是“体检”不是“抢救” |
| 术语与设计 | `domain-modeling` | 打磨项目术语，统一叫法 |
| 术语与设计 | `codebase-design` | 提供描述“深模块”的词汇 |
| 决策与调研 | `wayfinder` | 一个会话装不下的活，画成挂在 issue 跟踪器上的决策地图 |
| 决策与调研 | `research` | 派后台代理查一手来源，写带引用的 Markdown 报告 |
| 其他 | `wizard` | 生成交互式 bash 脚本，把只有人才能做的步骤走完 |
| 其他 | `wait-what` | 某条消息看不懂时，要求对方用简化技术英语配项目术语重讲 |
| 其他 | `to-questionnaire` | 只盘问“寄给谁、想拿回什么”，不碰主题内容 |
| 其他 | `resolving-merge-conflicts` | 逐个冲突块按意图解决，必须做完整个合并 |
| 旁支 | `handoff` | 会话太长时把进度压成交接文档，换会话继续 |
| 旁支 | `prototype` | 说不清的问题做一次性原型，看完就扔，不许半成品留在仓库 |

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/img_5.png|760]]

*▲ 图3：排错的六个阶段——先复现、再谈原因，全程以证据为准绳。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/img_6.png|760]]

*▲ 图4：深模块与浅模块的对照——接口复杂度与实现复杂度的两种关系。*

**五步主干流程**：

1. `/grill-with-docs`：需求聊到没有暗礁；
2. `/to-spec`：收成规格文档丢进 issue 跟踪器；
3. `/to-tickets`：切成工单，写清先后顺序；
4. `/implement`：照规格或工单动手，内部按 `/tdd` 推进；
5. `/code-review`：收尾前再过一道。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/img_7.png|760]]

*▲ 图5：从讨论到提交的全流程——五步主干技能各管一段，交接点清晰。*

<span style="color:#2980b9">**两条安装路线（二选一）：**</span>

- **路线一：Claude Code 插件市场**（订阅式、只读，随作者更新）：

  ```bash
  claude plugins install mattpocock-skills
  ```

- **路线二：npx 命令行**（技能文件复制进项目，可自行修改）：

  ```bash
  npx skills@latest add mattpocock/skills
  ```

  装的时候会勾选技能，<span style="color:#e67e22">**“初始化的那个”必须勾上**</span>；以后拉更新跑 `npx skills update`；
- **初始化**：装完还要跑一次 `/setup-matt-pocock-skills`（一个仓库做一次），回答三件事——issue 放哪里（GitHub / Linear / 本地文件）、分诊打什么标签、文档存哪个目录。<span style="color:#e74c3c">**这一步不走，其他技能没有地方落笔。**</span>

**什么时候别用**：<span style="color:#e67e22">**快速糊个 demo、写个用完就删的小脚本，这套东西是纯负担**</span>；先挑一两个最对症的试，作者本人也是从 `/grill-with-docs` 入门的。

## 四、写作内容类 Skill

### 4.1 deep-research（Gemini 官方 · 深度调研流水线）

- **来源**：Gemini 官方 GitHub 仓库 `google-gemini/demolab`；
- **体量**：只有 21 行，原文称“消灭了 90% 以上的常见错误”；
- **五步流水线**：
  1. 按题量拆解，不盲搜、不重复（简单问题直答；宽泛课题拆 3–5 个互不重叠的子问题）；
  2. 并行隔离采集 + 硬预算熔断（每路 8–12 步上限，到顶交回“已核验结论 + 缺口”）；
  3. 强制一手信源，关键数字必须带精确原文摘录，不拿搜索摘要当事实；
  4. 防掉队熔断 + 克制补查（卡死分支果断取消，只在关键盲区补查 1 轮）；
  5. 可追溯交付 + 诚实暴露未解项（顶部 2 句摘要、行内可点击引用、保留 Unresolved）。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill/img_1.gif|760]]

*▲ 图1：deep-research 的动图说明（文章原配图，由 Neon 生成）——简单问题直接答；复杂课题走四步：拆问题 → 并行查·限步数 → 验真 & 防卡死 → 汇总写报告。*

- **安装**：

  ```text
  npx skills add google-gemini/demolab --skill deep-research -g -y
  ```

<span style="color:#e67e22">**`-g` 是全局安装、`-y` 是跳过确认，执行前确认本机有 Node/npx，并先看清 Skill 内容再装。**</span>

### 4.2 z-writing-editor（4 步编辑流落地版）

- **来源**：公众号作者老章自制，把 Anthropic 工程负责人 Felix Rieseberg 的「思考陪练 + 冷酷编辑」方法论做成了可直接安装的 Skill；
- **核心机制**：
  1. **严格禁代写边界**：聊观点、搭骨架锁死禁止输出正文；初稿阶段主动退场；审稿阶段绝不擅自通篇覆盖重写；
  2. **文件状态机接力**：`01-thinking.md` → `02-outline.md` → `03-draft.md` → `04-review.md` → `05-revised.md`，跨天中断可续接；
  3. **独立子代理冷酷审稿**：进入 Stage 4 自动拉起零历史上下文的 Subagent，按斯蒂芬·金 10% 定律瘦身，并用 Python 脚本校验削减比例与水词密度。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-07-别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流，附完整提示词/img_1.png|760]]

*▲ 图1：z-skills 仓库中的 z-writing-editor Skill——包含 agents、references、scripts 三个目录与 README.md、SKILL.md。*

- **安装**：

  ```text
  npx skills add tjxj/z-skills --skill z-writing-editor
  ```

- **提醒**：<span style="color:#e74c3c">**第 3 步初稿必须自己写，这是唯一不能外包的环节**</span>；第 4 步务必新开会话，避免模型顺着上下文一味附和。

### 4.3 article-gif（提示词自建 Skill）

- **来源**：Neon 文作者没有直接分享 Skill 文件，而是分享了**让 AI 自己制作这个 Skill 的提示词**；
- **用途**：把文章里的技术原理、工作流程或对比案例做成轻量、清晰、适合公众号嵌入的 GIF 动图；
- **硬规矩**：两阶段协作（先拆解设计、确认后再写代码）、构图服从题材、中学生一眼看懂、10–13 秒无运镜 + 结尾 2–2.5 秒定格；
- **技术要点**：<span style="color:#2980b9">**用 `window.renderAt(t)` 按时间精确计算每一帧，而不是录屏 CSS 动画**</span>；零 npm 依赖的 `render.mjs` 通过 CDP 驱动本机 Chrome/Edge，15 fps 抓帧后用 ffmpeg 两遍调色板压成 250–600 KB 的 GIF。

### 4.4 WeSight 内置三款 Skill（公众号创作三件套）

| Skill | 功能 | 收费 |
|:---|:---|:---|
| **甲木 / 小李排版 Skill** | 公众号排版样式，插件默认集成，所有人免费可用 | 免费 |
| **10 万+ 风格标题 Skill** | 基于数据反馈持续调优的 Harness 提炼，勾选后提升标题点击潜力 | 增值服务 |
| **数据分析 Skill** | 基于“内容炼金台”，发布后查看实时阅读与互动数据，形成「数据 → 优化标题/内容」闭环 | 每次消耗 1 积分 |

📌 三款 Skill 都集成在 Obsidian 插件 WeSight 中，**不是独立仓库**；插件本体与积分规则见 [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总|Codex 插件汇总]]。<span style="color:#e67e22">**本文只记 Skill 能力归属，不重复插件安装步骤。**</span>

**三件套相关配图（源自 WeSight 原文，图 11–17 为实时排版与标题/封面生成，图 23 为发布后数据追踪）：**

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_11.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_12.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_13.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_14.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_15.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_16.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_17.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_23.png|760]]

## 五、设计前端类 Skill

### 5.1 Frontend-Design（Claude Code 生态）

- **功能**：创建生产级、设计精良的前端界面；
- **获取方式**：《Claude Code 从 0 到 1》推荐表口径——把 GitHub 链接给 Claude Code 安装；
- <span style="color:#e67e22">**原文只给了名称与用途，未给仓库地址**</span>，安装时按名称检索并核对来源。

### 5.2 gemini-frontend-design（Gemini 官方）

- **来源**：`google-gemini/demolab`；
- **定位**：遵循 **less is more**，专治“AI 味网页”；
- **硬规矩**：
  - 禁止常见的 AI 配色、AI 小药丸标签、强行上编号、假 Live 圆点等套路；
  - <span style="color:#e67e22">**控制页面字体不超过 2 种，字号不超过 3 档**</span>；
  - 最终出品前会**拉起本地浏览器和手机版预览**，确保视觉没有大毛病。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill/img_2.gif|760]]

*▲ 图2：frontend-design 的动图说明（文章原配图，由 Neon 生成）——不靠堆特效，靠四条硬规矩：选对首屏与配色、狠砍塑料装饰、锁死字体与字号、双端真机自检。*

- **安装**：

  ```text
  npx skills add google-gemini/demolab --skill gemini-frontend-design -g -y
  ```

> [!warning] 同名不同源，别混记
> **Frontend-Design**（Claude Code 生态推荐，来源未给仓库）与 **gemini-frontend-design**（Gemini 官方 demolab）是<span style="color:#e74c3c">**两个不同 Skill**</span>；前者没有安装命令，后者有明确的 npx 安装命令。<span style="color:#2980b9">**选择时按所用模型生态来挑，不要以为装了一个就等于有了另一个。**</span>

## 六、视频动效类 Skill

| Skill | 来源 / 地址 | 功能与装法 | 备注 |
|:---|:---|:---|:---|
| **vibe-motion/skills** | [github.com/vibe-motion/skills](https://github.com/vibe-motion/skills) | 动效 + 声音 Skill 套件：聚光灯、K 线、3D 地球等单点动效，以及配音效与 BGM 的 sound skill | **2059 Star**；<span style="color:#e67e22">**只装到当前项目，别装全局**</span> |
| **gbro-collage-broll** | [github.com/pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | 狗哥开源的黄底报纸网点拼贴定格感 B-roll Skill | 用于吐槽/讽刺句的拼贴画面 |
| **ffmpeg-skill** | [github.com/kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 把 FFmpeg 常用操作封装成 Skill，用中文指挥 AI 剪视频，并自带成片检查流程与本地 HTML 审阅页 | 适合批量处理视频的人 |
| **rea-video** | [github.com/JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | 把任何视频逐镜头拆成“可复刻的拍摄方案”：构图、运镜、灯光、生成方式判定，输出 HTML/PDF 报告 + `VIDEO.md` | 内容创作者、视频研究者 |

**ffmpeg-skill 配图（原 DeepSeek 文章图 9–10）：**

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/img_9.png|760]]

*▲ 图9：ffmpeg-skill 的项目主页——"给你的编码代理配备一个视频编辑器"。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/img_10.png|760]]

*▲ 图10：ffmpeg-skill 生成的本地 HTML 审阅页——画面、字幕、时间轴与处理结果一屏可见。*

**rea-video 配图（原 DeepSeek 文章图 2–4）：**

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/img_2.png|760]]

*▲ 图2：rea-video 的拆解示例——按镜头列出内容、素材构成与生成方式。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/img_3.png|760]]

*▲ 图3：拆解报告中的逐镜头分析表——时间、景别、画面内容、运镜、生成占比一目了然。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/img_4.png|760]]

*▲ 图4：rea-video 的 GitHub 仓库主页——"对任何视频进行逆向工程，逐个镜头：拍摄、AI 生成还是代码制作？"*

📌 《Antigravity + Gemini 4 自动化剪辑教程》特别强调：<span style="color:#2980b9">**视频类 Skill 装在项目里，别装全局**——避免不做视频的项目也背着一堆无关 Skill。</span>

📌 同篇教程里出现的 **HyperFrames**（HeyGen 的网页逐帧拍视频框架）、**Editroom**（23MB 开源剪辑软件）、**hyperframes-launches**（发布片源码）、**video-shotcraft**（镜头配方卡）、**SeeCut**（口播自动剪辑管线）属于**工具 / 框架 / 案例库，不是 Skill 文件**，本文不把它们计作 Skill；需要时按教程原文使用。

**原教程配图（图 1–10，按原文顺序，帮助理解视频类 Skill 的使用场景）：**

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_1.jpg]]

*▲ 图1：Gemini 4 Neon 的双执行路径——代码渲染动效与接口操控剪辑软件。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_2.jpg]]

*▲ 图2：原生读视频 vs 逐帧截图看视频的理解差异。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_3.jpg]]

*▲ 图3：Gemini 4 系列模型分工对比。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_4.jpg]]

*▲ 图4：Editroom 界面与 40+ MCP 工具按钮架构。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_5.jpg]]

*▲ 图5：AI 通过 MCP 并发操作多条轨道的实时时间轴效果。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_6.jpg]]

*▲ 图6：Neon 截图自检发现文字碰撞与空白帧并自动返工。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_7.jpg]]

*▲ 图7：上方为狗哥原片，下方为 Neon 看完后拆解风格剪出的 18 秒成片。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_8.jpg]]

*▲ 图8：AI 截图自检发现贴纸挡眼并自动调整位置的返工前后对比。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_9.jpg]]

*▲ 图9：Gemini 4 Neon 三种剪法选型与组合拳速查图。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/img_10.jpg]]

*▲ 图10：用 Gemini 4 Neon 剪片的 6 个开工前必看注意事项。*

## 七、各工具的内置 Skill 与命令

| 工具 | 内置 / 命令 | 作用 |
|:---|:---|:---|
| **Claude Code** | `/simplify`（内置 Skill） | 代码审核，适合定期跑 |
| **Antigravity** | `/learn` | 自动复盘当前对话，生成 `learning_proposal.md` 学习提案，询问哪些存成全局 Skill、哪条写成格式 Rule 放进 `GEMINI.md`，确认后自动落盘 |
| **Codex** | `find-skill` + 自定义 Skill 流程 | 先装 find-skill 找到社区技能；自定义 Skill 有两种方式：直接对话创建、先跑通流程再让它生成 |
| **Gemini / Antigravity** | `/plan`、`/goal`、`/compact`、`/swarm` 等 | 属于斜杠命令而非 Skill，但与 Skill 配合使用；完整命令表见《买了 Gemini 4 还在单线聊天？》原文 |

> 💡 <span style="color:#2980b9">**`/learn` 的价值在于“以后都不用再教一遍”**：它把踩过的坑与你立下的规矩整理成可落盘的 Skill / Rule，是 Antigravity 里最接近“自动长记性”的机制。</span>

## 八、资源仓库与技能市场

| 名称 | Star 快照 | 用途 | 链接 / 获取 |
|:---|:---:|:---|:---|
| **mattpocock/skills** | 27 万+ | 25 个成文工程技能，四个核心动作 | [github.com/mattpocock/skills](https://github.com/mattpocock/skills) |
| **google-gemini/demolab** | — | `deep-research`、`gemini-frontend-design` 所在官方示例仓库 | github.com/google-gemini/demolab（命令推断） |
| **gemini-skills** | 4.8K | 针对 Gemini API、SDK 与智能体交互设计的 Skills | 原文地址截断，按仓库名检索 |
| **agent-skills** | 120.7K | 谷歌工程师 Addy Osmani 打造的生产级工程 Skills，覆盖需求、架构、开发、测试、审查与交付 | 原文地址截断，按仓库名检索；**清单里最推荐优先研究** |
| **google/skills** | 24.7K | 谷歌官方 Skills 集合，教智能体正确使用 Google Cloud、Firebase 等产品 | 原文地址截断，按仓库名检索 |
| **stitch-skills** | 13.5K | 配合 Google Stitch MCP 使用的设计技能库 | 原文地址截断，按仓库名检索 |
| **elephant-goldfish-model** | 23.3K | **大象 / 金鱼协作模式**：大象保留完整上下文做设计，金鱼独立审查找漏洞 | 原文地址截断；它是**协作模式而非 Skill 文件** |
| **skills.sh** | — | 技能注册站：mattpocock 54 个技能、2500 万+ 安装量 | 原文仅提及站点名 |
| **lobehub** | — | Skill 合集网站，可按分类查找或看精选推荐 | 原文仅提及站点名 |

> [!note] 记录口径
> Star 数为 **2026-11-28 / 2026-12-01 等原文快照**，每天都在变；《有 Google pro 会员看过来》原文的 GitHub 地址**全部被截断**（形如 `github.com/google-gemini/…`），<span style="color:#e74c3c">**本表没有擅自补全链接，安装前请按仓库名在 GitHub 检索并核对官方仓库**</span>。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-28-有Google pro会员看过来，有用，真的太有用了/img_1.jpg|760]]

*▲ 图1：Google 的「Gemini 4 Neon AI Agents Swarms」参考架构图——协调者（Coordinator）保留上下文、共享消息板（Shared message board）、多个 Worker 各自干净上下文、Verifier 被隔离后独立校验另一模型给出的结果；右下角列出 Neon / Hydrogen / Carbon 三个模型档位。*

## 九、安装与触发规则

### 9.1 Claude Code

- **安装位置**：

  | 类型 | 路径 |
  |:---|:---|
  | 全局 Skill | `~/.claude/skills/` |
  | 项目级 Skill | `项目目录/.claude/skills/` |

- **查找顺序**：先项目级，再全局级；项目级可覆盖同名全局 Skill；
- **触发方式**：
  - 自动触发：CC 根据元信息判断；
  - **斜杠强制触发**：`/技能名称`，100% 可靠（<span style="color:#2980b9">**推荐**</span>）；
  - 提示词明确指定：在对话中明确要求使用某个 Skill；
- **Skill 类扩展安装写法**（原文口径）：`/plugin install 技能名`（仅当前项目）、`/plugin install --global 技能名`（全局，不推荐）。

### 9.2 Codex

- 先装 `find-skill`，之后用自然语言让它下载社区 Skill；find-skill 找不到的，直接把链接发给它代装；
- 自定义 Skill 两条路：**直接对话创建**（讨论打磨）与**先跑通流程再生成**（推荐）；
- MCP 设置在「设置 → MCP 服务器」，最好的方式仍是把想装的 MCP 链接交给 Codex 自己装。

### 9.3 Antigravity

- 用 `/learn` 复盘生成 Skill / Rule 提案，点 **Proceed** 自动落盘；
- 视频类等场景型 Skill **只装到当前项目**，别装全局；
- 插件与 Skill 分开管理：插件走 `/plugin` 类入口，Skill 走 `/learn` 或项目目录。

### 9.4 通用原则

1. <span style="color:#e67e22">**先少装，用够再加**</span>——起步只装一两个最对症的；
2. **按项目装，不要全局装**——保持每个项目的工作台干净；
3. **用斜杠命令强制触发**，不要等自动识别；
4. **安装前读 `SKILL.md`**，涉及外部服务、脚本执行、密钥读取的尤其要看清楚；
5. 本地可用 `/skill安全审查`（NVIDIA SkillSpector）在安装前扫描 prompt 注入、数据外泄、恶意代码等风险：<span style="color:#e74c3c">**SAFE 允许安装；CAUTION 展示风险点后询问；RISKY / MALICIOUS 直接拒绝安装**</span>。

## 十、技能治理：别让技能库把 AI 变笨

> [!danger] 核心结论
> **装了一堆 Skill 的 AI，反而可能比什么都不装的 AI 更笨。** OpenAI 与 Anthropic 近期不约而同地劝用户给技能库“大扫除”——不是 Skill 没用，而是<span style="color:#e74c3c">**很多 Skill 已经跟不上模型**</span>。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/1.png|560]]

*▲ 图1：OpenAI 官方博客《Rethinking skills and prompts for GPT-6 Astra》——副标题直接点题："重新审视技能描述、AGENTS.md 和任务提示词，避免上下文膨胀"。*

### 10.1 四个根因

| 根因 | 说明 |
|:---|:---|
| **① 经验过期** | 旧模型缺的能力，新模型早已内建，旧 Skill 成了“学步车” |
| **② 互相冲突** | 触发范围写太宽、指令自相矛盾，把模型逼成“精神分裂” |
| **③ 上下文被挤爆** | 能接收多少信息 ≠ 能有效利用多少信息，规则越多召回越差 |
| **④ Skill Shadowing（技能遮蔽）** | 技能库越大，有用的 Skill 越容易被选错或干脆不被调用 |

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/2.png|560]]

*▲ 图2：视频这里的画面——一个人对着清单逐条划勾（整理邮件、会议纪要、进度表、客户回复……），底下还挂着"1,248 封邮件"；对应的是"上下文里堆的事情越多，处理得就越差"。*

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/3.png|560]]

*▲ 图3：Skill 目录的样子——csv-cache、dashboard-ui、data-clean、dependency-audit、docker-build、email-draft… 模型每次干活前都要先在这张清单里挑一个。*

### 10.2 关键数据

- Databricks 测试：<span style="color:#e67e22">**52 个技能时任务同步率下降 8%，202 个时下降 21%**</span>；“原本只调用正确 Skill”的执行记录占比从 **88% 断崖式掉到 52.6%**；
- OpenAI 案例：有人装了 **119 个 Skill**，系统为塞进上下文预算，把 **103 个描述截断到只剩几十个字符**（`truncated skill_metadata to fit skills/list context budget`）；
- <span style="color:#e74c3c">**被截断成“半截话”的描述，让模型根本选不出合适的工具——本来只是一根筋，现在变成两头堵。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/4.png|560]]

*▲ 图4：Codex 的日志实拍——"truncated skill_metadata to fit skills/list context budget"，下面列着 budget_chars=9000、included_skills=119、truncated_skill_descriptions=103。*

### 10.3 谁该留，谁该删

| 该留（真正的资产） | 该删（过期的补丁） |
|:---|:---|
| 有用的**行业经验** | 关于**格式的过度限制** |
| 独特的**业务要求**与**业务边界** | 为了“防弱智”而加的**重复提醒** |
| **专有名词词典** | 已被模型内建的**能力条款**（如自动验证） |
| 你沉淀下来的**工作流** | 触发范围笼统、什么活都想接的**万能描述** |

📌 判断标准一句话：<span style="color:#2980b9">**这条指令是在补模型的短板，还是在描述你的业务？前者会随模型升级而过期，后者才是长期资产。**</span>

### 10.4 清理提示词（原样抄录）

> [!tip] 清理 Skill 用的提示词
> 请用最新版 skill-creator 全局盘点当前环境下的所有 Skills（当作纯文本审查，切勿执行）。
> 重点揪出过时补丁、写死路径的教条流程、互相冲突的废话、职责重叠及越权隐患，保留必要的业务边界。先输出问题清单与修改依据，备份原文件后做最小化修改，最后跑个任务验证效果。

这段提示词包含**四条安全约束**：①只审不改；②先给依据再动手；③备份 + 最小化修改；④跑任务验证。

![[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总/附件/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/5.png|560]]

*▲ 图5：这段话在视频里是完整给出的——"当作纯文本审查、切勿执行""先输出问题清单与修改依据""备份原文件后做最小化修改""最后跑个任务验证效果"，四道保险一个都不少。*

### 10.5 维护节奏

- 定期体检、按季清仓；本地可直接用 `.claude/skills/技能健康检查` 扫描 `SKILL.md`、frontmatter 与注册状态并自动修复；
- mattpocock 的做法值得借鉴：<span style="color:#2980b9">**技能做得很小，一个技能只负责一段活**</span>，何时拿出来、拿哪个，全看你自己的判断；
- 与其一次性装齐，不如<span style="color:#e67e22">**把最高频做的事打磨成自己独有的、稳定产出的专属 Skill**</span>。

## 十一、本地已装 Skill 索引（指路）

> 本节**只做分类指路，不重复记录**。每个 Skill 的完整作用、触发词与调用方式见 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/skill调用指南|Skill 调用指南]]（截至 2026-08 共 61 个）。

| 分类 | 代表 Skill | 一句话用途 |
|:---|:---|:---|
| 基础工具 | `/技能创建工具`、`/Markdown排版工具`、`/提示词优化`、`/Excalidraw图表`、`/技能搜索` | 造技能、排版、润色提示词、画图、找社区技能 |
| 飞书办公套件 | 27 个 `lark-*`（消息、文档、表格、多维表格、日历、任务、审批等）+ `feishu-manual-takeover` | 飞书全功能操作与人工接管调度 |
| 流程编排 | `/企业微信总结` | 企业微信听课/会议文件整理 |
| 知识管理 | `/会议笔记整理`、`/LLM知识库` | 原始材料整理成 Obsidian 笔记；知识库 ingest / query / lint |
| 求职实习 | `/日报助手`、`/JD深度剖析`、`/模拟面试`、`/简历素材记录`、`/工作SOP与业务线整理` | 日报、JD 拆解、面试演练、素材沉淀、SOP 梳理 |
| 内容创作 | `/华哥脚本撰写`、`/国创赛导师`、`/gc-minimal-zine-poster`、`/travel-photo-abstraction` | 短视频脚本、竞赛辅导、极简海报、照片抽象艺术 |
| 前端设计 | `/前端设计` 聚合入口（含 `frontend-design`、`impeccable`、`ui-ux-pro-max`、`Taste Skill`） | 设计、评审、审计与反 AI 味 |
| 技能维护与安全 | `/技能健康检查`、`/skill安全审查` | 体检修复、安装前风险扫描 |
| 知识库维护 | `/知识库报错修复`、`/文档转换+排版`、`/PDF美化与排版`、`/AI咨询师` | 报错修复、去 AI 味与排版、PDF 三件套、反转提问 |
| 代码设计与方法论 | `/代码设计`（superpowers + oh-my-claudecode） | 代码相关任务的统一入口与 19 Agent 编排 |

<span style="color:#e67e22">**本地新增或删除 Skill 后，请同步更新 skill调用指南，而不是把新条目再抄进本文——本文只保留外部可安装 Skill 的合并记录。**</span>

## 十二、来源文档

| 来源文档 | 贡献内容 |
|:---|:---|
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/Claude Code 从 0 到 1 完全使用教程（Obsidian版）\|Claude Code 从 0 到 1 完全使用教程]] | Skill 定义、推荐清单（Find-Skill / Frontend-Design / Skill-Creator / 卡帕西 Skill）、安装位置、触发方式、`/simplify` |
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 入门与 GitHub 协作开发指南/Claude Code 入门与 GitHub 协作开发——完整使用指南（Obsidian版）\|Claude Code 入门与 GitHub 协作开发指南]] | Superpowers 三件套、Skill Creator、`/plugin install` 写法与“先少装”原则 |
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/关于MCP调用与子Agent的使用\|关于 MCP 调用与子 Agent 的使用]] | 插件 = Skills + CLI + MCP 打包的概念，Skill 与插件关系 |
| [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex使用教程/Codex 零基础系统入门教程\|Codex 零基础系统入门教程]] | find-skill 的安装与使用、自定义 Skill 的两种创建方式、MCP 设置 |
| [[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）\|Codex + Obsidian 公众号创作工作流（WeSight 开源插件）]] | 甲木/小李排版、10 万+标题、数据分析三款内置 Skill 与积分规则 |
| [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1\|Antigravity + Gemini 4 自动化剪辑教程 0-1]] | vibe-motion/skills、gbro-collage-broll、项目级安装原则 |
| [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？/2026-10-06-27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？\|27 万 Star、被安装超 1800 万次，这套顶级的 Skills 有多强？]] | mattpocock/skills 的 25 个成文技能、四个核心动作、五步主干流程、两条安装路线与初始化 |
| [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill/2026-12-02-让 Neon 变得更强，推荐两个官方 Skill\|让 Neon 变得更强，推荐两个官方 Skill]] | deep-research、gemini-frontend-design、article-gif 生成提示词 |
| [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！\|管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！]] | Skill Shadowing、四个根因、留删标准与清理提示词 |
| [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/SKILL的定义以及使用\|SKILL 的定义以及使用]] | 文件夹结构、三层按需加载、秋之 Skill Creator |
| [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/skill调用指南\|Skill 调用指南]] | 本地 61 个已装 Skill 的分类与逐条说明（本文第十一节指路） |
| [[总结好的大纲以及笔记/个人/技能/AI/其他/2026-12-07-别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流，附完整提示词/2026-12-07-别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流，附完整提示词\|别再让 AI 直接写文章了！Anthropic 工程师公开 4 步编辑流]] | z-writing-editor 的三层机制、安装命令与使用话术 |
| [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目\|DeepSeek 又开源了！分享 6 个万 Star 开源项目]] | ffmpeg-skill 与 rea-video 的功能与用途 |
| [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-28-有Google pro会员看过来，有用，真的太有用了/2026-11-28-有Google pro会员看过来，有用，真的太有用了\|有 Google pro 会员看过来，有用，真的太有用了]] | gemini-skills、agent-skills、google/skills、stitch-skills、elephant-goldfish-model 等仓库清单与 Star 快照 |

> [!note] 整理说明
> 本文合并自三大 AI 软件目录与 SKILL 概念目录中的 Skill 相关内容，已做去重：`Find-Skill` 在 Claude Code 与 Codex 两处出现，合并为 2.1 一条；`Skill Creator` 在《从 0 到 1》《入门与 GitHub》《管得越多》多处出现，合并为 2.2 一条，并把秋之改良版单列为 2.3；`Superpowers` 在入门指南、治理文章与本地 `代码设计` 聚合入口出现，合并为 3.1 一条；`甲木/小李排版`、`10 万+标题`、`数据分析` 三款只在 WeSight 出现，各记一次；`Frontend-Design` 与 `gemini-frontend-design` 因来源不同而分开记录。插件条目统一归入三份对应的插件汇总；本地 61 个已装 Skill 只在第十一节做分类指路，不重复展开。原始文档保持不动，供查阅完整上下文。**附件归档**：八篇带配图来源笔记的全部 63 张图片已按来源分文件夹复制进本文档同目录的 `附件/`，并按相关章节嵌入——27 万 Star 5 张（3.3）、Neon 2 张（4.1/5.2）、Anthropic 1 张（4.2）、WeSight 8 张（4.4）、DeepSeek 5 张（§六的 ffmpeg-skill 与 rea-video）、剪辑教程 10 张（§六）、Google pro 1 张（§八）、管得越多 5 张（§十）；WeSight 原文其余 20 张属于工作流全貌与插件安装内容，已在《Codex 插件汇总》中完整嵌入、本文不重复；DeepSeek 原文章的其余 6 张属于本文未收录的其他开源项目，未在正文嵌入、仍保留在附件文件夹中。
