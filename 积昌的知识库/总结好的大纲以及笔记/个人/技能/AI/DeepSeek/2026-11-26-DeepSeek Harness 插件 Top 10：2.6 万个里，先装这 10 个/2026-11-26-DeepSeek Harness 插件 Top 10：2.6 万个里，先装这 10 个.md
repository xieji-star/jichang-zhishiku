---
title: "DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个"
type: 其他
date: 2026-11-26
author: GIS开发与分享
tags:
  - DeepSeek Harness
  - DSH
  - 插件
  - 插件排行
  - GitHub Star
  - dsh-plugin
source: "[[微信公众号文章/GIS开发与分享/2026-11-26 - DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个]]"
url: "https://mp.weixin.qq.com/s/9znMMCGR9L94ZxHK1V-Zig"
created: 2026-12-08
updated: 2026-12-08
---

# DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个

> [!summary] 概要
> 本文整理自微信公众号「GIS开发与分享」2026-11-26 的文章。DeepSeek Harness（DSH）的插件生态已超过 **2.6 万个**，新手根本不知道该先装哪个。作者按 **GitHub Star 实打实排序**（2026 年 11 月 3 日数据），只收真正的 DSH 生态项目（本体仓库、蹭标签的通用项目、破甲类都不算），从第 10 名倒数揭晓：**awesome-dsh-plugin、learn-harness-engineering、distilly、dsh-desktop、DeepSeek-Reasonix、WeKnora、next-ai-draw-io、nuwa-skill、OpenViking，以及断层第一的 dsh-our-free-model**。文末另给出没进前十但值得知道的 5 个项目与通用安装方式。

> [!warning] 使用提醒
> - **<span style="color:#e74c3c">Star 高 ≠ 质量好、更 ≠ 安全</span>**：星数只代表社区关注度；文中排名是 2026-11-03 的快照，实时名次以 dsh-plugin 主题页为准。
> - **第 1 名 dsh-our-free-model 风险最高**：它号称「免登录、免 API Key、完全免费不限量」调用 DeepSeek V4.1 Flash、Kimi K3 等模型——<span style="color:#e74c3c">**这类"免费不限量"服务通常伴随限速、数据留存或违反服务条款的风险，切勿用主力账号与生产数据试水**</span>。
> - **安装插件 = 把陌生代码请进本机**：装前先看仓库 README 与权限声明，破甲类、来路不明的插件一律不装。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台|2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台]] — 同为 11-26 的「十大插件」但名单完全不同：那篇按**使用场景**（地基/能力/长期）推荐，本篇按 **GitHub Star** 排行，建议对照阅读
- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/2026-11-08-DeepSeek Harness 必装 20 个插件|2026-11-08-DeepSeek Harness 必装 20 个插件]] — 20 个实用插件清单，覆盖面更广
- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！/2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！|2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！]] — 另一份热门插件清单，其中 dsh-market 即本篇安装方式里提到的可视化市场
- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！/2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！|2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：四种模式、四档权限、八条指令与插件机制
- [[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目|2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目]] — DeepSeek 官方开源动向，与本篇的生态排行互为参照

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| dsh-plugin 主题页 | 2.6 万+ 插件的官方聚合入口，实时 Star 排名以此为准 | 原文未给出具体地址（以 GitHub 主题页实时为准） | 原文转述（未确认） |
| 原文链接 | 微信公众号「GIS开发与分享」原文 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/9znMMCGR9L94ZxHK1V-Zig) | 原文给出 |

## 索引

- 📋 [[#一、榜单口径：为什么需要一个排行榜]] — 2.6 万个插件里按 Star 排名的筛选规则
- 🏆 [[#二、Top 10 完整榜单（第 10 → 第 1 名）]] — 十个插件的定位与一句话点评
- 🧭 [[#三、没进前十但值得知道]] — 可视化市场、Web 聚合、浏览器与记忆层项目
- 🔧 [[#四、安装方式与使用建议]] — 通用安装姿势与挑选原则

## 一、榜单口径：为什么需要一个排行榜

DSH 插件生态已经 **2.6 万+ 个**，新手面对这个数字直接懵：先装哪个？

作者的筛选标准很明确：

- 按 **GitHub Star 实打实排序**（2026 年 11 月 3 日数据）；
- 只收**真正的 DSH 生态项目**：<span style="color:#2980b9">本体仓库不算、蹭标签的通用项目不算、破甲类不推荐</span>；
- 从第 10 名**倒数**揭晓，越往后越重要。

📌 **一句话结论**：<span style="color:#e67e22">**生态已经大到需要排行榜了——这本身就是 DeepSeek Harness「一切皆插件」跑通的证明。**</span>

## 二、Top 10 完整榜单（第 10 → 第 1 名）

| 名次 | 插件 | Star | 一句话定位 |
|:---:|:---|:---:|:---|
| 10 | **awesome-dsh-plugin** | 2.2 万 | 社区维护的插件精选清单，按用途分类，淘插件的索引 |
| 9 | **learn-harness-engineering** | 2.3 万 | 从 0 到 1 的新手教程，插件机制与开发流程一次讲透 |
| 8 | **distilly** | 2.6 万 | 把牛人的思维方式蒸馏成可复用的 Skill |
| 7 | **dsh-desktop** | 3.5 万 | 社区版现代化桌面端，「桌面本身也是插件」 |
| 6 | **DeepSeek-Reasonix** | 3.6 万 | 专啃复杂工程任务的编程 Agent，与 Harness 分工协作 |
| 5 | **WeKnora** | 3.6 万 | 腾讯开源的 LLM 知识平台：RAG + Agent + 自动维护 Wiki |
| 4 | **next-ai-draw-io** | 3.7 万 | 跟 AI 聊天画 draw.io 图，架构图/流程图说句话就生成 |
| 3 | **nuwa-skill** | 3.7 万 | 「女娲」Skill：蒸馏任何人的思维方式的更偏中文版 |
| 2 | **OpenViking** | 4.1 万 | 火山引擎的自进化上下文数据库，统一 Agent 记忆、知识 RAG 与 Skills |
| 1 | **dsh-our-free-model** | 5.9 万 | 号称免登录免 API Key 用前沿模型，新手零成本练手（风险最高） |

### 2.1 各插件要点

- **第 10 名 · awesome-dsh-plugin**：官方 2.6 万个没分类，这个清单按用途整理好——<span style="color:#2980b9">淘插件先看它，省得大海捞针</span>。
- **第 9 名 · learn-harness-engineering**：副标题就是「Harness engineering beginner tutorial, from 0 to 1」，被称为新手村的毕业考试。
- **第 8 名 · distilly**：「Distill how they think」——看上谁的决策模式，就蒸馏下来装进自己的 Agent。
- **第 7 名 · dsh-desktop**：践行「万物皆插件，桌面本身也是插件」；<span style="color:#e67e22">觉得官方桌面端不够顺手就换它</span>。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个/附件/img_3.jpg|760]]
*▲ 图1：DSH Desktop 官方介绍页——基于 DeepSeek Harness 构建的开源桌面客户端，社区独立维护，并非 DeepSeek 官方产品。*

- **第 6 名 · DeepSeek-Reasonix**：<span style="color:#2980b9">Harness 负责调度，Reasonix 负责写代码</span>，组合起来才是完全体。
- **第 5 名 · WeKnora**：腾讯开源的 LLM 知识平台——把原始文档变成可查询的 RAG（检索增强生成）、会推理的 Agent、自动维护的 Wiki；做企业知识库的直接抄作业。
- **第 4 名 · next-ai-draw-io**：跟 AI 聊天画 draw.io 图，架构图、流程图不用再拖方块，说句话就生成，还能接着改。
- **第 3 名 · nuwa-skill**：「女娲」Skill 蒸馏心智模型、决策启发式、表达 DNA，与第 8 名 distilly 同类赛道，<span style="color:#2980b9">更偏中文语境</span>。
- **第 2 名 · OpenViking**：火山引擎的自进化上下文数据库，统一 Agent 记忆、知识 RAG 和 Skills——Agent 记性不好、知识接不上就装它。
- **第 1 名 · dsh-our-free-model**：断层第一，号称装上就能**免登录、免 API Key** 用 DeepSeek V4.1 Flash、Kimi K3 等前沿模型，自述「完全免费不限量」。<span style="color:#e74c3c">作者定位是「新手零成本练手神器」——先拿它把 Harness 玩熟，正式用再配自己的 Key；使用前务必评估数据与合规风险。</span>

## 三、没进前十但值得知道

- **dsh-market**（1 万 Star）：插件的**可视化市场**，浏览、搜索、一键安装，淘插件的入口；
- **dsh-web**（1 万 Star）：Web 插件聚合生态；
- **BrowserSkill**（1 万 Star，腾讯）：让 Agent 用你真实登录过的浏览器，不打断你的工作；
- **EverOS / MemOS**：两个记忆层项目（1 万+ Star），Agent 长期记忆方案。

## 四、安装方式与使用建议

**通用安装姿势**：在 Harness 的插件管理里点「添加插件」，输入包名、GitHub 仓库地址或本地目录都能装；或者先装 **dsh-market**，可视化一键安装。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个/附件/img_4.jpg|760]]
*▲ 图2：dsh-market 插件市场界面（v1.67.0）——Discover 分类浏览、搜索与一键安装。*

📌 **挑选原则**：

1. **按缺口装，不按 Star 装**——先问自己「没有它，这件事我做不成吗」；
2. **新手的合理顺序**：awesome-dsh-plugin / learn-harness-engineering 打底 → dsh-market 装插件 → 按需求补 WeKnora、OpenViking 等能力型项目；
3. **先小规模试用再进工作流**，尤其是「免费不限量」类服务与接管真实环境的插件（BrowserSkill 等）。

> [!note] 原文出处
> 微信公众号「GIS开发与分享」《DeepSeek Harness 插件 Top 10：2.6 万个里，先装这 10 个》，2026-11-26。Star 数据为原文给出的 2026-11-03 快照，排名与功能描述会随时间变化，请以仓库最新说明为准。
