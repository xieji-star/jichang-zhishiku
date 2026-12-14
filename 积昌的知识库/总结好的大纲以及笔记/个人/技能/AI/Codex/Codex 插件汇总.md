---
title: "Codex 插件汇总"
type: AI工具清单
date: 2026-12-08
author: 知识库整理
tags:
  - Codex
  - 插件
  - Plugin
  - WeSight
  - Codex++
  - Browser Use
  - Computer Use
  - Netlify
source:
  - "[[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex使用教程/Codex 零基础系统入门教程.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex模型配置大全/Codex++使用教程.md]]"
created: 2026-12-08
updated: 2026-12-08
---

# Codex 插件汇总

> [!summary] 概要
> 本文是 **Codex 专属插件汇总**，合并自 Codex 目录下《Codex 零基础系统入门教程》《Codex + Obsidian 公众号创作工作流（WeSight 开源插件）》《Codex++ 使用教程》三篇笔记中与插件有关的内容。核心信息：Codex 自带**内置插件系统**——官方提供 **Browser Use（浏览器操控）、Computer Use（电脑操控，仅 Mac）、Chrome 浏览器（接管已登录浏览器）** 三款内置插件，外加 **Netlify** 部署插件；生态侧还有跨工具的 **WeSight**（Obsidian 公众号创作插件，内置三款 Skill）与桌面端增强工具 **Codex++**（非插件，靠 CDP 注入补齐插件解锁、API 中转等能力）。<span style="color:#e67e22">**同一条目只在本表记录一次；find-skill、Skill Creator 等 Skill 条目已统一收录进 AI Skill 汇总，本文不重复。**</span>

> [!warning] 使用提醒
> - <span style="color:#e74c3c">**Computer Use 目前仅支持 Mac**</span>，Windows 用户只能使用 Browser Use 与 Chrome 插件；原文也坦言这两项功能的操作效率“还稍微有点低”。
> - **WeSight 安装需全程开启网络代理**：Obsidian 第三方社区插件市场在国内网络下无法直连；<span style="color:#e67e22">**其增值功能（自动同步草稿箱、带排版分享、10 万+标题 Skill、数据分析 Skill）按积分计费，新用户赠送 30 积分**</span>。
> - **Codex++ 是社区开源项目、非官方工具**：它不修改 Codex 安装文件，而是通过 CDP 在运行时注入；<span style="color:#2980b9">**安装后必须从 Codex++ 入口启动，增强才会生效**</span>，下载请只认 GitHub Releases 页面。
> - 原文只在自动化示例里顺带提到“**邮箱插件**”，没有给出插件名、安装方式与界面截图，<span style="color:#e74c3c">**本文按“原文提及、未展开”如实记录，不替原文补细节**</span>。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 插件汇总|Claude Code 插件汇总]] — Claude Code 的插件机制与 3 款推荐插件；两篇可对照「插件打包 Skill/SubAgent/Hook/MCP」的共同定义
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总|Antigravity 插件汇总]] — Antigravity 的 5 款开源增强插件与 Cua Driver MCP 扩展
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总（跨软件合并版）]] — find-skill、Skill Creator、WeSight 内置三款 Skill 等条目的统一去处
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex使用教程/Codex 零基础系统入门教程|Codex 零基础系统入门教程]] — 内置插件、Netlify 部署与插件栏操作的主要出处
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）|Codex + Obsidian 公众号创作工作流（WeSight 开源插件）]] — WeSight 的完整功能与安装说明
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex模型配置大全/Codex++使用教程|Codex++ 使用教程]] — Codex++ 的安装、用户脚本与 Provider 同步细节

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| **WeSight（wesight-obsidian）** | 苍何开源的 Obsidian 公众号创作插件，支持接入 Codex 与 Claude Code / 第三方 API | [github.com/freestylefly/wesight-obsidian](https://github.com/freestylefly/wesight-obsidian) | 原文给出 |
| **Codex++** | 社区开源增强启动器：插件解锁、会话删除、API 中转、Markdown 导出等 | [github.com/BigPizzaV3/CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) | 原文给出 |
| **Browser Use** | Codex 内置浏览器操控插件 | 内置插件，无独立地址 | 内置 |
| **Computer Use** | Codex 内置电脑操控插件（仅 Mac） | 内置插件，无独立地址 | 内置 |
| **Chrome 浏览器** | Codex 内置插件，接管已登录的 Chrome | 内置插件，无独立地址 | 内置 |
| **Netlify** | Codex 插件栏内的部署插件 | 插件栏内置入口，无独立地址 | 内置 |
| 原文 1 | 《Codex 零基础系统入门教程》 | 知识库内笔记 | 知识库内文档 |
| 原文 2 | 《Codex + Obsidian 公众号创作工作流（WeSight 开源插件）》 | 知识库内笔记 | 知识库内文档 |
| 原文 3 | 《Codex++ 使用教程》 | 知识库内笔记 | 知识库内文档 |

## 索引

- 📦 [[#一、Codex 插件系统速览]] — 插件栏在哪、内置与生态插件怎么分层
- 🌐 [[#二、三大内置插件：Browser Use、Computer Use、Chrome 浏览器]] — 浏览器操控、电脑操控与后台多页面
- 🚀 [[#三、Netlify：一句话把网站部署上线]] — 安装、授权与拿链接的三步
- 🔌 [[#四、连接类能力与邮箱插件]] — 邮箱插件原文提及、GitHub 与飞书各走各的接入方式
- 🖋️ [[#五、WeSight：Codex + Obsidian 公众号创作插件]] — 开源免费 + 积分增值，内置三款 Skill
- 🧰 [[#六、Codex++：非插件的桌面端增强工具]] — CDP 注入、插件解锁、API 中转与 Provider 同步
- 🧭 [[#七、选择与避坑建议]] — 先内置后外部，留意 Mac 限制与积分消耗
- 📚 [[#八、来源文档]] — 本汇总的合并出处

## 一、Codex 插件系统速览

Codex 的插件是**官方内置的能力入口**，与 Claude Code「插件打包 Skill/SubAgent/Hook/MCP」的定位不同：<span style="color:#2980b9">**Codex 的内置插件更像“即插即用的外部能力适配器”——浏览器、电脑、部署、连接各管一摊，装了就能在对话里直接调用。**</span>

- **入口**：插件栏（原文以「在插件栏找到 Netlify，点击安装」描述操作路径）；
- **安装**：内置插件点一下即可，无需命令行；生态插件（如 WeSight）则走各自的分发渠道；
- **调用**：装好后直接用自然语言描述任务，由 Codex 判断调用哪个插件；
- **边界**：<span style="color:#e67e22">**同一能力尽量只留一个插件**——Browser Use 与 Chrome 浏览器都能操控网页，按“要不要接管已登录浏览器”二选一即可。</span>

原文对插件系统的整体评价是：功能丰富度上，Codex 有浏览器操控、Computer Use、内置 DALL-E 生图模型；<span style="color:#e74c3c">**但浏览器与电脑操控的效率仍偏低，真正每天都会用的是 Skill 系统**</span>（Skill 条目见 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总]]）。

## 二、三大内置插件：Browser Use、Computer Use、Chrome 浏览器

| 插件名 | 功能 | 关键边界 |
|:---|:---|:---|
| **Browser Use** | 操控浏览器：点击、翻页、截图、填写表单等 | 打开独立浏览器执行任务 |
| **Computer Use** | 操控电脑上的 APP，例如放歌、操作音乐软件、让剪映加音乐 | 📌 **目前仅支持 Mac** |
| **Chrome 浏览器** | 控制自己已登录的浏览器，可在后台执行多页面操作 | 不打开新浏览器，不占用整个浏览器 |

**Browser Use 示例（MBTI 测试）**：让 Codex 打开 MBTI 测试页面，鼠标在屏幕上自己移动、自己看题填答案、自己翻页，一通操作后出结果——<span style="color:#2980b9">**这段演示直观展示了“浏览器插件 = 让 AI 替你点鼠标”**</span>。

**Chrome 插件**：<span style="color:#e67e22">**控制用户自己已登录的浏览器（不打开新浏览器），好处是可以在后台执行多个页面的操作，用户还能继续用浏览器干别的。**</span>

**Computer Use 示例（Mac）**：让它“帮我放一首 99 年最火的歌”“用我的微信给 QQ 发条微信”。原文备注：微信现在可能严防 AI 操作会失败，但确实能成功操作音乐软件，还可以操作剪映给项目加音乐。

📌 原文同时提醒：<span style="color:#e74c3c">**这两个功能的操作效率还稍微有点低**</span>，媒体演示看着新鲜，日常真正高频的还是 Skill 系统。

## 三、Netlify：一句话把网站部署上线

Netlify 是原文给出的**部署类插件**，适合把 Codex 做好的网页项目快速发布到公网，且原文注明「适合国内访问」。

**三步流程：**

1. 在插件栏找到 **Netlify**，点击安装；
2. 告诉 Codex 想用 Netlify 把网站部署上去；
3. Codex 会引导完成登录授权，搞定后会提供一个链接，发出去别人就能访问。

> 📌 想换成自己的域名？直接问 Codex 教你怎么操作即可。

<span style="color:#2980b9">**Netlify 的价值在于把“部署”从一串命令行配置变成一句自然语言**——适合演示页、作品集、活动落地页这类轻量站点。</span>

## 四、连接类能力与邮箱插件

原文在「自动化定时任务」的进阶示例里写道：**“当邮箱插件、GitHub、飞书都连上 Codex 后”**，可以每天下午 6 点汇总日历会议、GitHub 提交记录和邮箱回复，生成一份工作日报。其中：

- **邮箱插件**：<span style="color:#e74c3c">**原文仅提及名称，未给出插件名、安装步骤与截图，本文不展开、不补写**</span>；
- **GitHub**：书面示例按“连接能力”使用，未说明是插件还是账号连接器；
- **飞书**：原文明确走的是 **飞书 CLI**——装好后 Codex 就能操作飞书文档、发消息、建日历、做表格。<span style="color:#2980b9">**CLI 不属于插件，但效果等同给 Codex 挂上了一套飞书能力**</span>。

> [!note] 记录口径
> 本节的“邮箱插件”按原文口径保留为**提及项**；如果后续拿到它的具体名称与安装方式，再补充进本表，<span style="color:#e67e22">**不凭猜测补全**</span>。

## 五、WeSight：Codex + Obsidian 公众号创作插件

**WeSight** 是苍何开源的 **Obsidian 社区插件**（仓库 `freestylefly/wesight-obsidian`），把 Codex 集成进 Obsidian 的所见即所得编辑区，服务「创作 → 排版 → 发布 → 数据分析」的公众号图文闭环。<span style="color:#2980b9">**它本质不是纯 AI 代写，而是“人主导创作 + Agent 无缝协同”。**</span>

**工作流全貌（原文配图，图 1–7）：**

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_1.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_2.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_3.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_4.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_5.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_6.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_7.png|760]]

### 5.1 免费核心能力

- **Chat 辅助对话、实时排版、标题/封面生成、复制粘贴排版**均免费；
- 内置苍何自用的公众号排版样式，并集成**甲木和小李的排版 Skill**（所有人免费可用）；
- **上下文标题生成**：Codex 结合当前正文与本地 Obsidian 知识库生成备选标题（免费）；
- **一键封面生成**：插件内直接调用 Codex + GPT Image-2（免费）。

**免费能力相关配图（图 8–17：创作体验、实时排版、标题与封面生成）：**

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_8.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_9.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_10.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_11.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_12.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_13.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_14.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_15.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_16.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_17.png|760]]

### 5.2 积分制增值能力

| 增值能力 | 说明 | 计费 |
|:---|:---|:---|
| 一键同步草稿箱 | 发布后自动同步公众号后台，本地修改可实时更新草稿 | 消耗积分 |
| 分享到 WeSight | 他人可看到带完整排版的页面并就地评论（解决公众号预览无法批注的痛点） | 消耗 1 积分存储资源 |
| 10 万+ 风格标题 Skill | 基于数据反馈持续调优的 Harness 提炼，勾选后提升标题点击潜力 | 增值服务 |
| 数据分析 Skill | 发布后查看实时阅读与互动数据，形成「数据 → 优化标题/内容」闭环 | 每次消耗 1 积分 |

📌 新用户赠送 **30 积分**；月会员最高赠送 **100 积分（15.9 元）**。<span style="color:#e67e22">**三款内置 Skill（甲木/小李排版、10 万+标题、数据分析）的机制说明统一放在 AI Skill 汇总，本文只做功能归属记录。**</span>

**增值能力相关配图（图 18–23：推送、带排版分享与发布后数据追踪）：**

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_18.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_19.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_20.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_21.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_22.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_23.png|760]]

### 5.3 安装与模型配置

1. 在 Obsidian 打开「设置 → 第三方插件 → 社区插件市场」（⚠️ **全程需开启网络代理**）；
2. 搜索 `WeSight` 并安装启用（开源仓库：`https://github.com/freestylefly/wesight-obsidian`）；
3. 点击插件「选项」进入配置，选择 **Codex**——WeSight 会自动检测本机是否已安装 Codex，检测通过即可直接调用（含本地 Skill）；
4. 如需 Claude Code / 第三方 API：在插件内选择 Claude Code，填写第三方 API 地址与密钥，之后可在面板中自由切换模型。

**安装与模型配置配图（图 24–28）：**

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_24.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_25.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_26.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_27.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总/附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/img_28.png|760]]

## 六、Codex++：非插件的桌面端增强工具

**Codex++** 是社区开源的 **Codex 桌面端外部增强启动器与管理工具**（仓库 `BigPizzaV3/CodexPlusPlus`）。它**不修改 Codex 原始安装文件**，而是通过 **Chromium DevTools Protocol（CDP，Chrome 远程调试协议）** 在运行时动态注入增强脚本。<span style="color:#e74c3c">**严格说它不是插件，而是“给 Codex 桌面端打补丁”的外挂工具，因此单列一节、不计入插件清单。**</span>

| 能力 | 说明 |
|:---|:---|
| **插件解锁** | API Key 模式下恢复插件入口，原本被禁用的插件功能可正常使用 |
| **会话删除** | 悬停会话即出现删除按钮，改善会话管理 |
| **API 中转注入** | 支持接入 DeepSeek、GLM、Kimi 等第三方大模型 |
| **Markdown 导出** | 把对话记录导出为 Markdown 文件，便于存档分享 |
| **供应商配置** | 灵活切换和管理多个模型供应商（Provider） |
| **用户脚本系统** | 类似 Tampermonkey（油猴），支持自定义 UI 与功能 |
| **Provider 同步** | 切换 API 后旧会话不消失，保持会话连续性 |
| **Zed 编辑器集成** | 支持远程 SSH 环境下的文件编辑 |

**安装与启动：**

1. 从 GitHub `https://github.com/BigPizzaV3/CodexPlusPlus` 的 **Releases** 页面下载；
2. 安装 Codex++ 增强工具；
3. **必须通过桌面的 Codex++ 图标启动**——<span style="color:#e67e22">**请勿直接启动原版 Codex，否则增强功能不生效**</span>；
4. 如需配置供应商，打开 **Codex++ 管理工具**。

> 📌 原文结论：Codex++ 适合**使用 API Key 模式、想接入国产大模型降低成本**的开发者，在其场景下属于“必装级”增强工具；但它会接管启动入口，<span style="color:#2980b9">**介意“非官方注入”的用户应自行评估后再装**</span>。

## 七、选择与避坑建议

- **先内置、后外部**：浏览器/电脑/部署先用官方内置插件，确有缺口再装 WeSight 这类生态插件；
- **按能力缺口挑，不按新鲜感挑**：<span style="color:#e67e22">**Browser Use 与 Chrome 插件只用一个**（要接管登录态用 Chrome，要独立自动化用 Browser Use）；Computer Use 只有 Mac 能用；
- **WeSight 只服务公众号图文**：不做公众号就别为它开代理、装 Obsidian 插件；
- **Codex++ 只解决桌面端短板**：API Key 模式插件被禁、频繁切换供应商、需要导出 Markdown 时再上；
- **付费能力先看积分**：WeSight 的自动同步、分享、10 万+标题、数据分析都要积分，<span style="color:#2980b9">**先用免费能力跑通工作流，再决定要不要充值**</span>；
- <span style="color:#e74c3c">**第三方插件与增强工具一律先读 README 与 Releases 说明，核对来源与权限后再装**</span>。

## 八、来源文档

| 来源文档 | 贡献内容 |
|:---|:---|
| [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex使用教程/Codex 零基础系统入门教程\|Codex 零基础系统入门教程]] | 内置插件三件套（Browser Use / Computer Use / Chrome）、Netlify 部署、邮箱插件与飞书 CLI 的提及、插件调用示例 |
| [[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）\|Codex + Obsidian 公众号创作工作流（WeSight 开源插件）]] | WeSight 的免费/积分能力划分、内置三款 Skill、安装与 Codex / Claude Code 模型配置 |
| [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex模型配置大全/Codex++使用教程\|Codex++ 使用教程]] | Codex++ 的定位、CDP 注入原理、八项增强能力、安装启动与常见问题 |

> [!note] 整理说明
> 本文合并自 Codex 目录下三篇笔记的插件相关内容，已做去重：`Browser Use`、`Computer Use`、`Chrome 浏览器` 三款内置插件各记录一次；`Netlify` 记录一次；`WeSight` 与其三款内置 Skill 只在此处做功能归属，Skill 机制说明统一指向 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总]]；`Codex++` 作为“非插件增强工具”单列，避免与插件清单混淆。原始文档保持不动，供查阅完整上下文。**附件归档**：来源笔记《Codex + Obsidian 公众号创作工作流（WeSight 开源插件）》的 28 张配图已全部复制进本文档同目录的 `附件/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/`，并按原文位置嵌入第五节（图 1–28）；另外两篇来源笔记原文无配图。
