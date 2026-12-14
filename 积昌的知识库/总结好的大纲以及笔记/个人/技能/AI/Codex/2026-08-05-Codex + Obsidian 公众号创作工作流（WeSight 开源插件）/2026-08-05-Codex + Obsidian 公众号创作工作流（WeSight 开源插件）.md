---
title: "Codex + Obsidian 公众号创作工作流（WeSight 开源插件）"
type: 其他
date: 2026-08-05
author: 苍何
tags:
  - Codex
  - Obsidian
  - 公众号运营
  - 工作流
  - WeSight
  - GPT-Image-2
  - 飞书CLI
source: "资料库/微信公众号文章/苍何/2026-08-05 - 几千人催我的 Codex +Obsidian 公众号创作工作流，开源了！.md（原文已删除）"
url: "https://mp.weixin.qq.com/s/19ULCcKx7U2wnpN-baKDDg"
created: 2026-12-02
updated: 2026-12-02
---

# Codex + Obsidian 公众号创作工作流（WeSight 开源插件）

> [!summary] 概要
> 本文整理自微信公众号「苍何」（2026-08-05），介绍其开源的 Obsidian 插件 **WeSight**（`freestylefly/wesight-obsidian`）与 **Codex + Obsidian** 公众号全流程创作闭环：在本地 **LLM Wiki** 知识库中实现 **所见即所得写作 → AI 侧边栏润色插句 → 爆款标题与 GPT Image-2 封面生成 → 多主题实时排版（含甲木/小李排版 Skill）→ 一键同步公众号草稿箱 / 飞书 / WeSight 审阅 → 数据回流追踪**。文末附插件安装及接入 Codex / Claude Code 第三方 API 的配置步骤。

> [!note] 费用与开源说明
> 插件本体**开源且核心功能免费**（Chat 辅助对话、实时排版、标题/封面生成、复制粘贴排版等均免费）；仅涉及服务端存储或接口成本的增值能力（自动同步草稿箱、WeSight 在线带排版评论分享、发布后数据追踪、专属爆款标题库）采用积分制（新用户赠送 **30 积分**）。

## 相关笔记

- [[自动维护知识库/wiki/AI与技术工具/Codex模型配置|Codex 模型配置]] — Codex 模型与 API 配置参考
- [[Codex 零基础系统入门教程|Codex 零基础系统入门教程]] — Codex 基础上手与命令参考
- [[自动维护知识库/wiki/AI与技术工具/SKILL技能包|SKILL 技能包]] — 文中「排版 Skill」「标题 Skill」「数据分析 Skill」的底层机制
- [[自动维护知识库/wiki/自媒体运营/内容创作方法论|内容创作方法论]] — 自媒体图文选题、标题与创作方法论对照
- [[自动维护知识库/wiki/AI与技术工具/飞书智能助手|飞书智能助手]] — 文中提到通过飞书 CLI 一键同步 Obsidian 笔记到飞书
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Agent、API、Harness 等基础概念速查

## 相关链接

| 名称 | 用途说明 | 链接 |
|:---|:---|:---|
| **WeSight（wesight-obsidian）** | 苍何开源的 Obsidian 公众号创作与 Codex 集成插件 | [GitHub](https://github.com/freestylefly/wesight-obsidian) |
| 原文链接 | 微信公众号「苍何」原文 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/19ULCcKx7U2wnpN-baKDDg) |

## 索引

- 🧩 [[#一、工作流全貌：为什么选 Codex + Obsidian]] — 本地 Markdown 知识库 + GPT Image-2 生图闭环
- ✍️ [[#二、核心创作体验：所见即所得 + 侧边栏 AI 协作]] — 边写边对话插句、润色与信息检索
- 🎨 [[#三、标题、排版与封面：数据驱动的自动化三件套]] — 爆款标题 Skill、多主题实时排版与封面生成
- 🚀 [[#四、发布、审阅与数据回流闭环]] — 一键草稿箱、飞书 CLI / WeSight 评论审阅与数据追踪
- ⚙️ [[#五、插件安装与模型配置（Codex / Claude Code）]] — 社区插件安装及第三方 API 切换指南

---

## 一、工作流全貌：为什么选 Codex + Obsidian

对于公众号图文创作，有四个核心元素可以借助 **Agent**（能自主调用工具完成任务的 AI 代理，详见 [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]]）快速落地：**标题、封面、排版、配图**。借助 **Codex + Obsidian**，可以实现从「创作 → 排版 → 发布 → 数据分析」的完整闭环。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_1.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_2.png|760]]

### 1.1 为什么底层选择 Obsidian

- **本地化与 AI 友好**：所有笔记均以 **Markdown** 格式存储在本地，隐私安全且天然最适合 AI 读写。
- 💡 **<span style="color:#2980b9">LLM Wiki 知识库资产：把 Obsidian 当作长期沉淀的本地知识库（Wiki），让它成为你和 Agent 共同调用的宝贵上下文资产</span>**。
- **建库准备**：前往 `obsidian.md` 下载并新建一个 Vault（仓库）；⚠️ **<span style="color:#e74c3c">访问 Obsidian 第三方插件市场时全程需开启网络代理</span>**。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_3.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_4.png|760]]

### 1.2 为什么核心引擎选择 Codex

- 除了读取本地知识库与笔记上下文外，Codex 内置了 **GPT Image-2** 生图能力，可直接承担公众号封面设计与文章插图生成（作者个人开源提示词项目在 GitHub 已有 📊 **<span style="color:#e67e22">9.2k Star</span>**）。
- **爆款封面复刻流**：参考爆款封面 → 提取提示词 → 交给 Codex 用 GPT Image-2 生成封面。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_5.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_6.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_7.png|760]]

---

## 二、核心创作体验：所见即所得 + 侧边栏 AI 协作

虽然可以通过命令行（CLI）或在 Codex App 中接入 Obsidian，但图文创作仍以人工主导写作为主，需要**所见即所得的文字编辑区**。因此作者将 Codex 集成进 Obsidian 插件 **WeSight** 中：

- **右侧 Chat 协同区**：在编辑文章的同时，可直接在右侧对话区让 Codex 进行**润色、信息检索、文案优化**。
- **上下文就地插入**：选中或定位到文章某处，直接对右侧 Codex 下达指令（如「在文中这里添加一句话」），Codex 会自动把生成内容直接插入当前光标/文章位置。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_8.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_9.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_10.png|760]]

---

## 三、标题、排版与封面：数据驱动的自动化三件套

### 3.1 实时公众号排版（免第三方排版器）

- 🔥 **<span style="color:#e74c3c">在 Obsidian 内即可实时预览公众号排版效果，无需再打开第三方排版工具</span>**。
- **内置免费主题与 Skill**：插件默认内置了苍何自用的公众号排版样式，同时集成了**甲木和小李的排版 Skill**（关于 Skill 机制见 [[自动维护知识库/wiki/AI与技术工具/SKILL技能包|SKILL 技能包]]），所有人免费可用。
- **AI 自定义主题**：支持让 Codex 基于文章内容实时生成或自定义专属主题排版。
- **元数据面板**：预览区右侧可直接填写与修改作者、标题、封面与摘要。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_11.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_12.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_13.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_14.png|760]]

### 3.2 数据驱动的爆款标题与封面生成

- **上下文标题生成**：Codex 会结合当前文章正文与本地 Obsidian 知识库自动生成备选标题（该功能免费）。
- **Harness 数据驱动标题 Skill**：💡 **<span style="color:#2980b9">基于数据反馈持续调优的 Harness（智能体约束与优化闭环）提炼出「10 万+ 风格标题 Skill」</span>**，勾选后可进一步提升标题点击潜力（此项属增值服务）。
- **一键封面生成**：封面同样支持在插件内直接调用 Codex + GPT Image-2 生成（免费）。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_15.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_16.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_17.png|760]]

---

## 四、发布、审阅与数据回流闭环

### 4.1 两种推送到公众号的方式

1. **一键同步草稿箱**：确认排版、标题、封面后点击发布，自动同步至公众号后台草稿箱；且后续在 Obsidian 本地修改正文，也能实时同步更新到公众号草稿（📊 **<span style="color:#e67e22">自动同步会消耗积分，新用户赠送 30 免费积分</span>**）。
2. **零成本复制粘贴**：点击「复制」，到公众号后台新建图文直接粘贴，完整排版样式会原封不动带过去（完全免费）。

![[img_18.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_19.png|760]]

### 4.2 改稿协同：飞书同步 vs WeSight 带排版分享

点击笔记右上角「分享」按钮，支持两种外部审阅方式：

- **一键分享到飞书**：安装授权 **飞书 CLI**（命令行工具，飞书集成参考 [[自动维护知识库/wiki/AI与技术工具/飞书智能助手|飞书智能助手]]）后，可将本地笔记一键同步到飞书分享；但飞书同步**无法保留公众号排版格式**。
- **分享到 WeSight（推荐审阅）**：解决公众号预览无法直接批注评论（需截图沟通）的痛点——💡 **<span style="color:#2980b9">分享到 WeSight 后，他人可直接看到带完整排版的页面并就地评论</span>**（📊 **<span style="color:#e67e22">消耗 1 积分存储资源</span>**）。

![[img_20.png|760]]

![[img_21.png|760]]

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_22.png|760]]

### 4.3 发布后数据实时追踪

- 基于作者开发的「内容炼金台」与**数据分析 Skill**，文章发布后可在插件内直接查看实时阅读与互动数据（📊 **<span style="color:#e67e22">每次消耗 1 积分，月会员最高赠送 100 积分（15.9 元）</span>**），形成「数据 → 优化标题/内容」的正向闭环。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_23.png|760]]

---

## 五、插件安装与模型配置（Codex / Claude Code）

### 5.1 安装 WeSight 插件

1. 在 Obsidian 左侧打开「设置 → 第三方插件 → 社区插件市场」（需先开启代理）。
2. 搜索 `WeSight` 并安装启用（开源仓库地址：`https://github.com/freestylefly/wesight-obsidian`）。

![[总结好的大纲以及笔记/个人/技能/AI/Codex/2026-08-05-Codex + Obsidian 公众号创作工作流（WeSight 开源插件）/附件/img_24.png|760]]

![[img_25.png|760]]

### 5.2 接入 Codex 与 Claude Code（支持第三方 API）

1. **接入 Codex**：点击插件「选项」进入配置，选择 Codex 模型；WeSight 会自动检测本机是否已安装 Codex（配置细节见 [[自动维护知识库/wiki/AI与技术工具/Codex模型配置|Codex 模型配置]]），检测通过即可直接调用（含本地 Skill）。
2. **接入 Claude Code / 第三方 API**：如需使用自定义 **API**（Application Programming Interface，应用程序接口），可在插件内选择 Claude Code 并直接填写第三方 API 地址与密钥，之后即可在面板中随时自由切换模型。

![[img_26.png|760]]

![[img_27.png|760]]

![[img_28.png|760]]

- 🔥 **<span style="color:#e74c3c">核心价值总结：WeSight 的本质不是纯 AI 代写，而是「人主导创作 + Agent 无缝协同」——把标题、排版、封面、同步、数据追踪这些枯燥耗时的工作交给 Agent</span>**。
