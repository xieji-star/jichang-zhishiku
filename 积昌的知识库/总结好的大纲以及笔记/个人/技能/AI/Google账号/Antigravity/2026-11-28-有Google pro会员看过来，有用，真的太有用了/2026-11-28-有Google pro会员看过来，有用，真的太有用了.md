---
title: "有Google pro会员看过来，有用，真的太有用了"
type: AI工具清单
date: 2026-11-28
author: AI 零零发
tags:
  - Gemini 4 Neon
  - Antigravity
  - Swarm
  - AI Agent
  - MCP
  - Skills
  - Google 开源
source: "[[微信公众号文章/AI 零零发/2026-11-28 - 有Google pro会员看过来，有用，真的太有用了]]"
url: "https://mp.weixin.qq.com/s/r_nt2fwQlfYltwgYki53_Q"
created: 2026-12-08
updated: 2026-12-08
---

# 有Google pro会员看过来，有用，真的太有用了

> [!summary] 概要
> 本文整理自微信公众号「AI 零零发」2026-11-28 的文章。作者给使用 **Gemini 4 Neon + Antigravity** 的用户列出了一份「让 Swarm（蜂群多 Agent）真正变成一支工程团队」的清单：**20 个 Google 系开源仓库**，按五类组织——Gemini 基础工具（gemini-cli、gemini-api-cli、cookbook、gemini-skills）、构建 AI Agent（adk-python、adk-recipes、agents-cli、agent-starter-pack）、专业技能 Skills（agent-skills、google/skills、stitch-skills、elephant-goldfish-model）、多 Agent 编排（ax、A2A、agentmesh、genkit）、实用工具（chrome-devtools-mcp、mcp-toolbox、langextract、mantis）。作者建议不要全装，优先从 **Antigravity CLI + adk-python + agent-skills** 三个方向入手。

> [!warning] 使用提醒
> - **原文的 GitHub 地址全部被截断**（形如 `github.com/google-gemini/…`），本笔记无法还原完整链接；安装前请按仓库名在 GitHub 搜索并核对官方仓库。
> - Star 数为 **2026-11-28 原文快照**，每天都在变；<span style="color:#e74c3c">**Star 高 ≠ 适合你**，先看自己的项目缺什么再装**</span>。
> - 作者明确提醒：<span style="color:#e74c3c">**不要一上来就把 20 个项目全部装进去**</span>——工具越多，配置冲突与维护成本越高。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/2026-12-06-卧槽！Antigravity用户全体起立！！|2026-12-06-卧槽！Antigravity用户全体起立！！]] — Antigravity 新解锁的 Cua Driver 桌面控制能力，可与本篇的工程化清单配合使用
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式|2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式]] — 先搞懂 `/swarm` 蜂群模式怎么开、额度怎么算，再回来用本篇的仓库给 Swarm 搭工程能力
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）|2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）]] — Antigravity 常用插件清单，与本篇的 Google 系仓库形成互补
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！/2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！|2026-11-14-管得越多，AI 越蠢？Skills 正在让 AI 精神分裂！]] — 本篇重点推荐 agent-skills，先理解 Skills 过多带来的副作用，再按需安装
- [[总结好的大纲以及笔记/个人/技能/AI/其他/2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍/2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍|2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍]] — 同样以 Antigravity 的 `/swarm` 多 Agent 并行作为核心工作流
- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个/2026-11-26-DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个|2026-11-26-DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个]] — 另一个生态的「插件 Top 10」清单，可对照两份榜单的筛选思路

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| Gemini 4 Neon AI Agents Swarms（图示） | Google 的 Swarm 参考架构图：协调者、共享消息板、Worker、Verifier，与三个模型档位 | 原文配图（见下图） | 原文给出 |
| 20 个仓库 | 原文只给出截断地址（`github.com/…`），完整仓库名见下方分类清单 | 按仓库名在 GitHub 检索 | 原文给出（截断） |
| 原文链接 | 微信公众号「AI 零零发」原文 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/r_nt2fwQlfYltwgYki53_Q) | 原文给出 |

## 索引

- 🧭 [[#一、这份清单是什么]] — 给 Neon + Antigravity 用户的 Swarm 工程化清单
- 🛠️ [[#二、Gemini 基础工具（4 个）]] — CLI、API CLI、cookbook 与官方 Skills
- 🤖 [[#三、构建 AI Agent（4 个）]] — ADK 框架、案例库、agents-cli 与生产模板
- 🎯 [[#四、给 Agent 装上专业技能（4 个）]] — agent-skills、官方 Skills、Stitch 与大象-金鱼模式
- 🕸️ [[#五、多 Agent 编排与协作（4 个）]] — ax、A2A、agentmesh、genkit
- 🔧 [[#六、给 Agent 配备实用工具（4 个）]] — Chrome 调试、数据库、结构化提取与安全
- 🚀 [[#七、推荐组合：先装这三个方向]] — Antigravity CLI + adk-python + agent-skills

## 一、这份清单是什么

作者把这份清单直接定位给**正在用 Gemini 4 Neon 的用户**：<span style="color:#2980b9">先把这篇帖子丢给你的 Antigravity</span>——想让你的 Swarm（蜂群多 Agent）真正变成一支工程团队，建议先研究这 20 个仓库。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-28-有Google pro会员看过来，有用，真的太有用了/附件/img_1.jpg|760]]
*▲ 图1：Google 的「Gemini 4 Neon AI Agents Swarms」参考架构图——协调者（Coordinator）保留上下文、共享消息板（Shared message board）、多个 Worker 各自干净上下文、Verifier 被隔离后独立校验另一模型给出的结果；右下角列出 Neon / Hydrogen / Carbon 三个模型档位。*

图里还点出一个重要理念：<span style="color:#2980b9">**One agent is a loop. A swarm is many loops held together by a protocol.**</span>（一个 Agent 是一个循环，Swarm 是被协议串起来的许多循环）——这份清单就是在补「协议与工程能力」这一层。

## 二、Gemini 基础工具（4 个）

- 💡 **gemini-cli**（109.2K Star🌟）：把 Gemini 带进终端的开源 AI 编程智能体，<span style="color:#e67e22">现主要面向企业 Code Assist 用户</span>，个人用户建议用 Antigravity CLI。
- **gemini-api-cli**（4.2K Star🌟）：谷歌实验性 API 命令行工具，让 Agent 直接调用 Gemini 的多模态能力。
- **cookbook**（18K Star🌟）：Gemini API 官方实战教程与代码示例合集——不知道怎么调 API，直接来这里抄作业。
- **gemini-skills**（4.8K Star🌟）：针对 Gemini API、SDK 与智能体交互设计的 Skills，让 AI 更准确使用谷歌模型与相关接口。

## 三、构建 AI Agent（4 个）

- 🔥 **adk-python**（22.4K Star🌟）：谷歌官方智能体开发框架，覆盖 Agent 构建、工具调用、任务编排、评估与部署。
- **adk-recipes**（10.7K Star🌟）：基于 ADK 的智能体实战案例库，收录现成设计模式、工作流与垂直场景插件。
- **agents-cli**（6.4K Star🌟）：让 Antigravity、Claude Code、Codex 等编程智能体掌握 Agent 开发、评估及云端部署的完整流程。
- **agent-starter-pack**（6.6K Star🌟）：面向生产环境的智能体开发模板，内置 CI/CD、性能评估与可观测性；<span style="color:#e67e22">目前已整合进 agents-cli，新项目建议用新版工具</span>。

## 四、给 Agent 装上专业技能（4 个）

- 🔥 **<span style="color:#e74c3c">agent-skills</span>**（120.7K Star🌟）：谷歌工程师 **Addy Osmani** 打造的生产级工程 Skills，覆盖需求分析、架构设计、代码开发、测试、审查与交付——作者在这份清单里<span style="color:#e74c3c">**最推荐优先研究这一个**</span>。
- **google/skills**（24.7K Star🌟）：谷歌官方 Skills 集合，让智能体掌握 Google Cloud、Firebase 等产品的正确用法。
- **stitch-skills**（13.5K Star🌟）：配合 Google Stitch MCP 使用的设计技能库，增强 Agent 的 UI 设计与前端开发能力。
- 💡 **elephant-goldfish-model**（23.3K Star🌟）：一个很有意思的工程协作模式——**大象 Agent** 保留完整上下文负责设计方案，**金鱼 Agent** 不受之前对话影响、独立审查设计，用不同视角发现设计漏洞。

## 五、多 Agent 编排与协作（4 个）

- **ax**（14.9K Star🌟）：谷歌开源的 Agent Executor 运行框架，负责任务编排与执行管理。
- 🔥 **A2A**（26.7K Star🌟）：由谷歌发起的开放智能体通信协议，让不同框架、不同平台构建的 Agent 相互通信与协作。
- **agentmesh**（1.5K Star🌟）：为 Agent 打造的私有通信网络，支持工具共享、智能体发现、身份验证与跨设备连接。
- **genkit**（6.6K Star🌟）：谷歌开发并用于生产的开源 AI 应用框架，支持 JavaScript、Python、Go 与 Dart。

## 六、给 Agent 配备实用工具（4 个）

- **chrome-devtools-mcp**（59.6K Star🌟）：让 Agent 直接操作 Chrome 开发者工具，完成网页调试、性能分析与自动化测试。
- **mcp-toolbox**（17K Star🌟）：面向数据库的开源 MCP 服务器，让智能体通过配置好的工具查询和操作数据库。
- **langextract**（39.4K Star🌟）：利用大模型从杂乱的非结构化文本中提取结构化数据，并把结果关联回原文，方便追溯验证。
- **mantis**（2.8K Star🌟）：面向 AI 编程智能体的安全工具包，用于在授权环境中发现、验证与修复代码安全漏洞。

## 七、推荐组合：先装这三个方向

作者的建议非常克制：**别一上来就把 20 个项目全部装进去**。优先从三个方向入手：

1. 🔥 **<span style="color:#e74c3c">Antigravity CLI</span>**：作为智能体交互入口；
2. 💡 **<span style="color:#2980b9">adk-python</span>**：负责构建智能体；
3. 🎯 **<span style="color:#e67e22">agent-skills</span>**：补齐智能体的专业工程能力。

📌 **最省事的用法**：<span style="color:#2980b9">直接把这篇帖子丢给 Antigravity，让它分析你的项目需要哪些工具和 Skills，再按需安装。</span>

> [!note] 原文出处
> 微信公众号「AI 零零发」《有Google pro会员看过来，有用，真的太有用了》，2026-11-28。Star 数据与仓库描述均为原文口径；原文 GitHub 地址为截断形式，本笔记未擅自补全链接。
