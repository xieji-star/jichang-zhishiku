---
title: "5 个超火的 DeepSeek Harness 插件：从插件市场到自媒体工作台"
type: 其他
date: 2026-11-13
author: 分享迷
tags:
  - DeepSeek Harness
  - DSH
  - 插件
  - dsh-market
  - 视觉识别
  - 上下文压缩
  - 联网搜索
  - 自媒体工具
source: "[[资料库/微信公众号文章/分享迷/2026-11-13 - 5个超火的DeepSeek Harness插件，这才是完全体！]]"
url: "https://mp.weixin.qq.com/s/tvdx0X7LWy_T3uUmXXpjqQ"
created: 2026-11-27
updated: 2026-11-27
---

# 5 个超火的 DeepSeek Harness 插件：这才是完全体

> [!summary] 概要
> 本文整理自微信公众号「分享迷」2026-11-13 的文章。DeepSeek Harness（简称 DSH，网友昵称「大肥鱼」）是一个以插件为核心的 Agent，本文推荐了 5 个实用、普通用户也能上手的插件：插件市场 **dsh-market**、免 Key 视觉插件 **dsh-vision-router**、上下文压缩插件 **billion-context**、联网搜索插件 **ModSearch**，以及官方推荐的自媒体工作台 **dsh-media-desk**。每个插件都给出了包名与 GitHub 地址，安装方式统一为「添加插件 → 填包名 → 安装 → 启用」。前 4 个偏基础、适合新手，第 5 个更适合内容创作者。

> [!warning] 使用提醒
> **免 Key 不等于完全离线**：dsh-vision-router 默认会把图片发送到云端视觉服务，涉及隐私的截图不要随便上传。**dsh-media-desk 的图片生成需要额外配置 API**，且它不是自动发布工具，最终发布仍需自己操作。插件安装后一定要记得启用。

## 相关笔记

- [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：马具比喻、四种模式、四档权限、八条指令与插件实战，适合先补概念
- [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】]] — DSH 进阶课：插件生态（含 dsh-market 插件超市）、界面美化、手机端互通与鲸鱼娘
- [[2026-11-04-DeepSeek harness 大肥鱼全攻略]] — **全流程整合教程**：本文的插件只是其中一环，那篇从安装、配模型、建人设一路讲到 QQ／微信／B 站／抖音接入
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Token 计费、Agent 工具等基础概念，可配合本文的 Token / API Key 等名词阅读

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| **dsh-market**（插件市场） | 给 DSH 装一个「应用商店」，浏览、搜索、安装社区插件（见第 2 节） | <https://github.com/dsh-market/dsh-market> | 原文给出 |
| **dsh-vision-router**（视觉识别） | 开箱即用的识图插件，默认免 Key 视觉链路（见第 3 节） | <https://github.com/ysr666/dsh-vision-router> | 原文给出 |
| **billion-context**（上下文压缩） | 分层、增量式压缩对话，支撑超长任务（见第 4 节） | <https://github.com/ranxianglei/billion-context> | 原文给出 |
| **ModSearch**（联网搜索） | 搜索网页与 X 内容、抓取指定网页正文，免注册免 API Key（见第 5 节） | <https://github.com/liustack/modsearch> | 原文给出 |
| **dsh-media-desk**（自媒体工作台） | 灵感管理、内容创作、图片生成、内容管理一站式工作台（见第 6 节） | <https://github.com/woniuniuniu/dsh-media-desk> | 原文给出 |
| 原文文章 | 微信公众号「分享迷」原文 | <https://mp.weixin.qq.com/s/tvdx0X7LWy_T3uUmXXpjqQ> | 原文链接 |

## 索引

- 🐟 [[#1. 认识 DSH：插件为核心的 Agent]] — 大肥鱼是什么，为什么插件是它的扩展方式
- 🛍️ [[#2. dsh-market：插件市场]] — 像应用商店一样浏览、搜索、安装插件
- 👁️ [[#3. dsh-vision-router：让 AI 拥有一双眼睛]] — 免 Key 视觉链路，读图、识文、看界面
- 🗜️ [[#4. billion-context：上下文压缩神器]] — 分层增量压缩，长任务不丢上下文
- 🔎 [[#5. ModSearch：联网搜索能力]] — 搜网页、搜 X、抓正文
- 🎬 [[#6. dsh-media-desk：自媒体人工作台]] — 灵感、创作、配图、内容管理一站式
- ⚙️ [[#7. 如何安装插件：填包名 + 记得启用]] — 添加插件填包名，装完必须启用
- 🧭 [[#8. 选装建议与小结]] — 新手先装哪几个，哪些能力未来可能内置

## 1. 认识 DSH：插件为核心的 Agent

> 💡 **<span style="color:#2980b9">DeepSeek Harness（简称 DSH，网友叫它「大肥鱼」）是一个以插件为核心的 Agent</span>**，很多能力都可以通过插件来扩展。

从桌面端上线到现在，作者已经用了一段时间，陆续整理了一些不错的插件，比如让 AI 拥有长期记忆、自动搜索网页、识别图片等。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/1.png|760]]
*▲ 图1：本文推荐的 5 个 DeepSeek Harness 插件。*

这次推荐的都是作者认为比较实用、普通用户也能用得上的功能。原本打算分享 10 个，发现太长了，先来 5 个——**尤其是刚接触 DeepSeek Harness 的朋友，可以先从这几个开始玩**。

DSH 的基本概念、安装、模式与权限，可先看 [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！|DSH 超详细教程]]；插件、Skill、MCP 的区别与插件超市的用法，见 [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】#4. 插件生态：插件、Skill、MCP 到底是什么|DSH 进阶教程 · 第 4 节「插件生态」]]。

## 2. dsh-market：插件市场

**包名：** `dshmarket`

以插件为核心的 Agent，第一个要推荐的自然是插件市场——**dsh-market 相当于给大肥鱼装了一个应用商店**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/2.png|760]]
*▲ 图2：dsh-market 插件。*

以前想给 Harness 增加某项能力，可能需要自己去 GitHub 搜索项目，再研究安装命令、配置文件；有了它就简单多了。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/3.png|760]]
*▲ 图3：在插件市场中浏览与搜索插件。*

安装之后，可以直接浏览社区插件：

- 按分类查找、搜索插件，涵盖工具、记忆、视觉、开发、效率等多个方向；
- 查看插件介绍、安装和更新。

虽然新版桌面端已经有插件发现「自定义插件索引」，但需要自己填入插件源。

> 🔥 **<span style="color:#e74c3c">如果你不知道该给大肥鱼装什么插件，先装 dsh-market 准没错。</span>**

> 📌 **<span style="color:#e67e22">新版桌面端的「自定义插件索引」仍需手动填插件源</span>**，这也是 dsh-market 仍然值得装的原因。

仓库地址：<https://github.com/dsh-market/dsh-market>（该插件在 [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】#4. 插件生态：插件、Skill、MCP 到底是什么|进阶课第 4 节]] 中也介绍过）。

## 3. dsh-vision-router：让 AI 拥有一双眼睛

**包名：** `dsh-vision-router`

第二个推荐的是视觉插件，**让 DeepSeek Harness 能够读懂图片**。

之前比较有名的是 ModLens，不过它需要额外配置视觉模型的 API Key（调用视觉服务的密钥），对刚接触的小白来说多少有点门槛。所以作者更推荐 dsh-vision-router，它最大的优势是：

> 💡 **<span style="color:#2980b9">开箱即用，默认提供免 Key 的免费视觉链路</span>**

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/4.png|760]]
*▲ 图4：dsh-vision-router 插件。*

安装之后，输入框旁边会多出一个识图开关。打开后就可以直接给 AI 发送图片，让它帮你：

- 分析截图；
- 识别文字；
- 理解界面布局；
- 甚至定位图片中的具体元素。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/5.png|760]]
*▲ 图5：输入框旁新增的识图开关。*

> ⚠️ **<span style="color:#e74c3c">免 Key 不代表完全离线：默认视觉链路会把图片发送到云端视觉服务，涉及隐私的截图不要随便上传。</span>**

仓库地址：<https://github.com/ysr666/dsh-vision-router>

## 4. billion-context：上下文压缩神器

**包名：** `billion-context`

一个项目聊得越久，上下文就越长。聊到后面会出现两个问题：

- 消耗的 Token（模型处理文本的计量单位，越长越费）越来越多；
- 可能因为上下文窗口（模型一次能「记住」的对话长度上限）限制，之前的内容被压缩甚至丢失。

billion-context 就是专门解决这个问题的，它的目标是**让一个 Agent 能够持续进行超长时间的工作，而不必一直被上下文窗口限制**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/6.png|760]]
*▲ 图6：billion-context 插件。*

它可以理解为一个上下文压缩插件，但**并不是简单地把早期对话删掉**：

- 采用分层、增量式的压缩机制，把已经消耗的对话整理成摘要；
- 当后续任务需要查看之前的细节时，还可以通过搜索和解压机制找回相关内容。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/7.png|760]]
*▲ 图7：billion-context 的压缩机制示意。*

> 🔥 **<span style="color:#e74c3c">如果你经常让大肥鱼分析大型项目、连续修改代码，或一个任务需要反复聊很多轮，这个插件值得安装。</span>**

仓库地址：<https://github.com/ranxianglei/billion-context>

## 5. ModSearch：联网搜索能力

**包名：** `@liustack/modsearch`

这个插件解决的是一个非常实际的问题：**让 AI 能够主动上网查资料**。

虽然现在很多 AI 产品都自带联网搜索，但在 Harness 里使用的模型，不一定都拥有原生联网能力——ModSearch 就是专门为此准备的。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/8.png|760]]
*▲ 图8：ModSearch 插件。*

安装之后，可以让 AI 做三件事：

1. 搜索网页；
2. 搜索 X 平台内容；
3. 抓取指定网页的正文。

例如：**搜索最近有哪些值得关注的开源项目**。

> 💡 **<span style="color:#2980b9">它默认提供免注册、免 API Key 的搜索链路</span>**，对经常需要搜集资料、研究开源项目的朋友非常实用。

仓库地址：<https://github.com/liustack/modsearch>

## 6. dsh-media-desk：自媒体人工作台

**包名：** `dsh-media-desk`

这个插件作者觉得特别有意思，而且**得到了官方的推荐**，很多人应该都能用得上。

![[9.gif|760]]
*▲ 图9：dsh-media-desk 插件（动图）。*

这是专门为内容创作者打造的一套自媒体工作台。安装之后，DeepSeek Harness 里会多出一个独立的自媒体工作台。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/附件/10.png|760]]
*▲ 图10：自媒体工作台界面。*

它涉及的功能包括：

- 灵感管理；
- 内容创作；
- 图片生成；
- 内容管理。

对每天都要更新内容的自媒体人来说，这种工作流确实比较实用。

> ⚠️ **<span style="color:#e74c3c">插件本身免费开源，但图片生成需要配置 API；它也不是自动发布工具，最终发布仍然需要自己操作。</span>**

仓库地址：<https://github.com/woniuniuniu/dsh-media-desk>

## 7. 如何安装插件：填包名 + 记得启用

文章在每个插件下面都留了包名，它是有作用的——DSH 的插件安装方式很简单：

1. 打开「添加插件」；
2. 把包名填入；
3. 点击安装；
4. **安装后记得启用**。

![[11.gif|760]]
*▲ 图11：添加插件并填入包名的安装演示（动图）。*

> ⚠️ **<span style="color:#e74c3c">安装后一定要启用，否则插件不会生效。</span>**

DSH 的三种插件安装方式与插件实战，可参考 [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！#7. 插件实战：记忆、插件市场与视频课程地图|基础课第 7 节「插件实战」]]。

## 8. 选装建议与小结

| 插件 | 包名 | 核心能力 | 适合谁 |
|:---|:---|:---|:---|
| dsh-market | `dshmarket` | 插件市场：浏览、搜索、安装社区插件 | 所有新手，先装它 |
| dsh-vision-router | `dsh-vision-router` | 免 Key 识图：截图分析、文字识别、界面理解 | 经常处理截图、图片的人 |
| billion-context | `billion-context` | 上下文压缩：长任务不丢上下文 | 分析大项目、连续改代码的人 |
| ModSearch | `@liustack/modsearch` | 联网搜索：搜网页、搜 X、抓正文 | 经常查资料、研究开源项目的人 |
| dsh-media-desk | `dsh-media-desk` | 自媒体工作台：灵感、创作、配图、管理 | 内容创作者、自媒体人 |

作者的选装建议：

- **前 4 个都很基础，也确实很常用，比较适合刚接触 DSH 的新手**；
- 第 5 个自媒体工作台更适合内容创作者；
- DSH 本身也在快速迭代，部分插件提供的基础能力，未来可能直接成为内置功能；
- 后续如果发现好用或值得单独分享的插件，作者会继续整理。

> 💡 **<span style="color:#2980b9">插件多不等于任务完成得好：先有需求，再装对应能力。</span>**

---

> [!note] 原文出处
> 微信公众号「分享迷」《5个超火的DeepSeek Harness插件，这才是完全体！》，2026-11-13。
