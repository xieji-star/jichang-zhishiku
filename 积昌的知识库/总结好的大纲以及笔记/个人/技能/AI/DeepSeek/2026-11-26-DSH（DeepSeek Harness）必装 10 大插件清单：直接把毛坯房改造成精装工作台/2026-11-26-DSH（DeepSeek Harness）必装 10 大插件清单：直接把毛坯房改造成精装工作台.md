---
title: "DSH（DeepSeek Harness）必装 10 大插件清单：把毛坯房改造成精装工作台"
type: 其他
date: 2026-11-26
author: Gdplay玩AI草图
tags:
  - DeepSeek Harness
  - DSH
  - 插件
  - 插件清单
  - dshmarket
  - billion-context
  - dsh-better-sidebar
  - cc-safety-net
  - dsh-mnemon
source: "[[资料库/微信公众号文章/Gdplay玩AI草图/2026-11-26 - DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台]]"
url: "https://mp.weixin.qq.com/s/jQGirzwNo_-J2zpp-NRDmg"
created: 2026-11-29
updated: 2026-11-29
---

# DSH（DeepSeek Harness）必装 10 大插件清单：把毛坯房改造成精装工作台

> [!summary] 概要
> 本文整理自微信公众号「Gdplay玩AI草图」2026-11-26 的文章。作者把刚装好 DSH 的体验比作“拿到一套毛坯房”：界面干净得像刚格式化，识图、记忆、装插件都得自己补。文章先给出**四道筛选标准**（缺口优先、功能不重叠、装得上跑得动、权限说得清），再按三层推荐 10 个插件：**地基三件套**（dshmarket 插件市场、billion-context 上下文压缩、dsh-better-sidebar 侧边栏工作台）、**能力四件**（modlens 识图、dsh-free-search 免费联网、dsh-windows-mcp 桌面自动化、dsh-im 聊天工具接入）、**长期三件**（cc-safety-net 安全刹车、dsh-cost-meter 费用账本、dsh-mnemon 跨会话记忆）。最后给出三个常见误区与“第一晚／第二三天／一周后”的推荐安装顺序。每个插件都附了 `dsh plugin --profile web add <包名>` 安装命令与使用提醒。

> [!warning] 使用提醒
> **本文有两条高危插件**：dsh-windows-mcp 直接接管真实键盘鼠标，dsh-im 等于给本地 Agent 开公网入口——两者都必须配合白名单和 dsh-cost-meter／cc-safety-net 等护栏使用。**上下文压缩有代价**：billion-context 压掉的细节可能真的找不回来，重要结论要落本地文件。**下载量不能当唯一标准**：84 万下载里掺着大量 CI 与镜像流量。**插件不是越多越好**：改布局的会互相抢侧栏、快捷键会打架，出了问题甚至排查不出该卸载谁。

## 相关笔记

- [[2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目]] — DeepSeek 官方开源的 dsh-superagent 研究原型（基于 DSH 的主动式代码代理），代表 DSH 生态的官方动向，可与本文的插件生态对照看
- [[2026-11-08-DeepSeek Harness 必装 20 个插件]] — 20 个实用插件清单：本文的“十强”偏筛选标准，那篇偏“按需补充”，可对照挑插件
- [[2026-11-11-Deepseek Harness 进阶教程（一）]] — 单插件深挖：用 dsh-use-codex 把编码任务转包给本机 Codex CLI，可作为“能力扩展”的进阶案例
- [[2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！]] — 5 个热门插件：dsh-market（即本文 dshmarket）、billion-context、dsh-vision-router（识图，可与 modlens 对比）、ModSearch、dsh-media-desk
- [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：马具比喻、四种模式、四档权限、八条指令与插件实战
- [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】]] — DSH 进阶课：插件生态、界面美化、手机端互通与鲸鱼娘
- [[2026-11-04-DeepSeek harness 大肥鱼全攻略]] — 全流程整合：从安装、配模型、建人设到接入 QQ／微信／B 站／抖音
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Token、API Key、Agent 等基础概念，可配合本文的“省 Token”“API Key”等说法阅读

## 相关链接

> 原文只给出安装命令，未附各插件的 GitHub 地址；下表的“安装命令”均来自原文。dshmarket 与 billion-context 的仓库地址可另见 [[2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！#相关链接|11-13 笔记的相关链接表]]。

| 名称 | 用途 | 安装命令 | 来源 |
|:---|:---|:---|:---|
| **dshmarket** | 插件市场：搜索、安装、更新插件（第 2.1 节） | `dsh plugin --profile web add dshmarket` | 原文给出 |
| **billion-context** | 上下文压缩，撑长会话、省 Token（第 2.2 节） | `dsh plugin --profile web add billion-context` | 原文给出 |
| **dsh-better-sidebar** | 侧边栏工作台：文件、终端、Git、子代理（第 2.3 节） | `dsh plugin --profile web add dsh-better-sidebar` | 原文给出 |
| **modlens** | 识图：OCR、版面结构、语义 JSON（第 3.1 节） | `dsh plugin --profile web add @liustack/modlens` | 原文给出 |
| **dsh-free-search** | DuckDuckGo 免费联网搜索（第 3.2 节） | `dsh plugin --profile web add dsh-free-search` | 原文给出 |
| **dsh-windows-mcp** | Windows 桌面自动化：截屏、键鼠、窗口（第 3.3 节） | `dsh plugin --profile web add dsh-windows-mcp` | 原文给出 |
| **dsh-im** | 接入飞书、微信、QQ 等聊天工具（第 3.4 节） | `dsh plugin --profile web add @xmanrui/dsh-im` | 原文给出 |
| **cc-safety-net** | 破坏性命令执行前弹窗拦截（第 4.1 节） | `dsh plugin --profile web add cc-safety-net` | 原文给出 |
| **dsh-cost-meter** | API 花费统计与预算进度条（第 4.2 节） | `dsh plugin --profile web add dsh-cost-meter` | 原文给出 |
| **dsh-mnemon** | 跨会话三层长期记忆（第 4.3 节） | `dsh plugin --profile web add dsh-mnemon` | 原文给出 |
| 原文文章 | 微信公众号「Gdplay玩AI草图」原文 | <https://mp.weixin.qq.com/s/jQGirzwNo_-J2zpp-NRDmg> | 原文链接 |

## 索引

- 🔍 [[#1. 四道筛子：什么样的插件才配叫“必装”]] — 缺口优先、功能不重叠、装得上跑得动、权限说得清
- 🧱 [[#2. 地基三件套：dshmarket、billion-context、dsh-better-sidebar]] — 先解决“去哪装、记得住、有工作台”
- 🦾 [[#3. 能力四件：modlens、dsh-free-search、dsh-windows-mcp、dsh-im]] — 看图、联网、操作 Windows、手机派活
- 🛡️ [[#4. 长期三件：cc-safety-net、dsh-cost-meter、dsh-mnemon]] — 安全刹车、费用账本、跨会话记忆
- ⚠️ [[#5. 三个常见误区]] — 下载量第一、插件越多越强、过扫描就安全，都不成立
- 🗓️ [[#6. 推荐安装顺序]] — 第一晚、第二三天、一周后分别装什么
- 🧭 [[#7. 小结：先定标准，再谈必装]] — 榜单排优先级、功能互补控数量、权限清单排雷

## 1. 四道筛子：什么样的插件才配叫“必装”

作者开篇说得很直白：刚装好 DSH 多半会经历同一个落差——界面干净得像刚格式化。你贴一张报错截图进去，它会回你“我看不到图片”；聊到第三轮，它把第一轮的要求忘了；想装点什么，又不知道从哪下手。

这不是它不行。DSH 的设计口号是 **<span style="color:#2980b9">Everything is a Plugin</span>**：本体只给你一副毛坯骨架，长什么肉，全靠你自己装。所以给毛坯做精装修，真正的难点不是找名字，而是**定标准**。这篇文章给两样东西：一份按硬标准筛出来的十强清单，和一套以后自己挑插件的避坑指南。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/1.png|760]]
*▲ 图1：DSH 必装 10 插件——从毛坯房到精装工作台。*

作者筛这十个插件，用的是四道筛子：

- **缺口优先**：先问“没有它，这件事我做不做得成”。看图、联网、操作桌面属于“没有就做不成”；换皮肤和养桌宠属于“锦上添花”。
- **功能不重叠**：十个坑位要覆盖十种核心能力，不能三个插件都在管同一件事。
- **装得上、跑得动**：优先选通过沙盒安装实测（L4）、近期还在维护提交的，直接跳过半年没动静的“僵尸仓库”。
- **权限说得清**：凡是要 API Key（调用服务的密钥）、要读整块硬盘、要把本地 Agent 暴露到聊天群里的，必须把风险和权限边界讲明白。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/2.png|760]]
*▲ 图2：筛选插件的四道筛子。*

## 2. 地基三件套：dshmarket、billion-context、dsh-better-sidebar

这三个不是“功能最炫”的，而是**<span style="color:#e67e22">“不装后面干啥都别扭”的地基</span>**。它们分别解决三件事：去哪装、记得住、有个顺手的工作台。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/3.png|760]]
*▲ 图3：地基三件套。*

### 2.1 dshmarket：先把“去哪装”解决掉

它做的事非常朴素：把搜插件、装插件、更新插件这一整套动作搬进 DSH 图形界面里，不用背命令，也不用天天翻 GitHub。

数据上，它周下载 **293,468**、综合分 **70.5**、GitHub 星标 **12,430**，是整张榜单里星标最高的一个——论社区认可度，它几乎没有争议。

![[4.jpg|760]]
*▲ 图4：dshmarket 插件市场。*

- **安装命令**：`dsh plugin --profile web add dshmarket`
- **新手必避坑**：它的 npm 包名是 `dshmarket`，**<span style="color:#e74c3c">中间没有横杠</span>**。仓库名带横杠，包名不带；要是敲成 `dsh-market` 是装不上的。这是新手踩的第一个坑，也是最常见的一个。

### 2.2 billion-context：让它记得住，也让你省得住

它主打**<span style="color:#2980b9">上下文压缩</span>**：把长对话里冗余的部分智能压掉，让 100K 的窗口撑得更久，顺便省点 Token（模型处理文本的计量单位）费用。

数据上，它周下载 **848,080**，断层全榜第一，比第二名高出近两倍，属于“装的人真在天天用”那一类。

- **安装命令**：`dsh plugin --profile web add billion-context`
- **使用提醒**：适合一天要开好几个长会话、懒得每次重新交代背景的人。但压缩是有代价的——**<span style="color:#e74c3c">被压掉的细节就真找不回来了</span>**。重要结论和代码规范，随手让它落到本地文件里，别指望它一直替你记在脑子里。

### 2.3 dsh-better-sidebar：把聊天框改成工作台

装完它，DSH 才算脱离“网页聊天框”的形态：项目文件能直接看、直接改，终端是真的交互式终端，Git 面板能看分支状态，子代理也能挂上去。它还把 `ctx.betterSidebar` 服务开放给第三方，别的插件可以直接往侧边栏注册自己的标签页。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/5.png|760]]
*▲ 图5：dsh-better-sidebar 的侧边栏工作台。*

- **安装命令**：`dsh plugin --profile web add dsh-better-sidebar`
- **使用提醒**：**<span style="color:#e74c3c">千万别和同样改全局布局的插件（比如 Codex 风格的整套 UI）混装</span>**。两个插件都在抢侧边栏地盘，界面一崩你根本分不清是谁干的。

## 3. 能力四件：modlens、dsh-free-search、dsh-windows-mcp、dsh-im

前三件是地基，下面这四件是手脚。它们各自补齐一个 DSH 出厂时缺失的硬能力，而且互不重叠。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/6.png|760]]
*▲ 图6：能力四件。*

### 3.1 modlens：给纯文本模型接一双眼睛

DeepSeek 模型本身是纯文本的，你把截图粘进对话框，它接不住——不是它笨，是它压根没长眼睛。`modlens` 做的就是这座桥：粘贴图片，自动输出带 **OCR**（光学字符识别）文字、版面结构和语义理解的**<span style="color:#2980b9">结构化 JSON</span>**。

- **安装命令**：`dsh plugin --profile web add @liustack/modlens`
- **实用场景**：报错长截图、复杂数据表格、产品设计稿，以前只能一个字一个字敲进去，现在直接 `Ctrl+V`。
- **两条边界**：第一，它不是让原模型长出了视觉，而是外挂了一个视觉引擎，安装后要去设置里配好 Claude、Codex 或 Grok 之类的视觉后端才能转起来；第二，它给你的是图片里的“原料”，理解得对不对还得你自己把关。

### 3.2 dsh-free-search：零成本的联网搜索

后端直接走 **<span style="color:#2980b9">DuckDuckGo</span>**，不需要申请任何 API Key，装完就能联网搜资料。周下载 39,301、星标 1,169，特别适合不想为了一个搜索额度再绑卡开账单的人。

- **安装命令**：`dsh plugin --profile web add dsh-free-search`
- **使用提醒**：**<span style="color:#e74c3c">免费有免费的代价</span>**。中文长尾词和刚刚发生的国内动态容易漏掉，涉及具体数据、政策或价格的结论，最好自己点开原链接核一遍。它的核心价值是“能连上网”，不是“搜完就不用动脑子”。

### 3.3 dsh-windows-mcp：让它在 Windows 上真的动手

它给 DSH 接上了 Windows 桌面自动化能力：能截取实时屏幕，用真实的鼠标点击、键盘输入和窗口切换完成任务。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/7.jpg|760]]
*▲ 图7：dsh-windows-mcp 的桌面自动化。*

- **安装命令**：`dsh plugin --profile web add dsh-windows-mcp`
- **高危预警**：适合想把“帮我改一下这个表格”“把这个本地软件里的数据导出来”落到实处的人。但这也是**<span style="color:#e74c3c">本文权限最大的一条</span>**——给 Agent 交出真键鼠，等于把家门钥匙递过去。务必和下一节的安全护栏插件一起装，头几次用建议盯着屏幕看它操作。

### 3.4 dsh-im：出门在外，用手机给电脑派活

扫个码就能把飞书、微信、企业微信、钉钉、QQ、Telegram 等聊天工具接进 DSH，直接用手机给家里的电脑派活。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/8.jpg|760]]
*▲ 图8：dsh-im 的聊天工具接入。*

- **安装命令**：`dsh plugin --profile web add @xmanrui/dsh-im`
- **实用场景**：出门吃饭突然想到一个修改点，掏出手机在聊天框里发一句话，家里的电脑接着干。
- **安全边界**：**<span style="color:#e74c3c">它等于给本地 Agent 开了一个公网入口</span>**。装好后第一时间用自带的白名单卡死“谁能发指令”，千万别图省事直接拉进几十人的工作大群。

## 4. 长期三件：cc-safety-net、dsh-cost-meter、dsh-mnemon

前面七个装完，DSH 已经能帮你干不少重活了。剩下这三个，刚装上时没什么存在感，用满一个月之后才会感叹“真香”。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/9.png|760]]
*▲ 图9：长期三件——安全、账本、记忆。*

### 4.1 cc-safety-net：给破坏性命令装一道刹车

它会在工具调用真正执行前拦一道：遇到破坏性的 Git 操作（比如强推、硬回滚）、批量删文件或敏感目录访问，先卡住弹窗问你确认。

- **安装命令**：`dsh plugin --profile web add cc-safety-net`
- **为什么必装**：对话越长，Agent 越容易“迷之自信”。**<span style="color:#e74c3c">一条 `rm -rf` 或者一次 `git reset --hard`，代价不是重开一轮对话，而是重干一整天。</span>**

### 4.2 dsh-cost-meter：把每天的账算清楚

实时统计当日、本月、单次会话的 API 花费，外加一条**<span style="color:#e67e22">预算进度条</span>**，快超标时心里有数。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/10.png|760]]
*▲ 图10：dsh-cost-meter 的费用面板。*

- **安装命令**：`dsh plugin --profile web add dsh-cost-meter`
- **选型对比**：算账这件事上作者选它进十强，顺便提一嘴同赛道的 `whale-widget`（余额鲸鱼挂件，周下载 50,556、星标 4,571）——一只小鲸鱼蹲在屏幕右下角显示余额和波谷电价优惠，胜在好看、有情绪价值。**<span style="color:#e67e22">要细账选 `cost-meter`，要颜值选小鲸鱼，二选一即可</span>**；同一个角落摆两个计费器纯粹占地方。

### 4.3 dsh-mnemon：跨会话的三层记忆系统

记忆类插件在市场里有几十个，名字带 memory 的一抓一大把。这款是榜单里周下载最高的一个（34,077、星标 1,003），做的是可组合的**<span style="color:#2980b9">三层视图长期记忆</span>**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台/附件/11.png|760]]
*▲ 图11：dsh-mnemon 的记忆系统。*

- **安装命令**：`dsh plugin --profile web add dsh-mnemon`
- **核心价值**：它决定了用了一个月后，你手里的 Agent 是“越用越懂你的老搭档”，还是“每次新开窗口都要从头做自我介绍的实习生”。

## 5. 三个常见误区

- **“下载量第一就是闭眼装”**——不成立。84 万下载里掺着大量 CI（持续集成，这里指自动化产生的下载流量）和镜像流量。真正该问的是：你的日常工作流缺不缺这块能力。
- **“插件装得越多越强”**——不成立。改布局的互相抢侧栏，快捷键会打架，启动还会变慢；一旦报错，你连该卸载谁都排查不出来。**<span style="color:#e67e22">把十个插件用透，远胜过五十个装一半。</span>**
- **“过了平台扫描就绝对安全”**——不成立。dsh.so 的 L4、L5 认证只能证明“能装上、跑得通”，**<span style="color:#e74c3c">不代表“它不会偷读你的环境变量”</span>**。所以，安装前看一眼 README 申请了哪些权限，比迷信评分管用得多。

## 6. 推荐安装顺序

如果你今晚就准备动手，按这个节奏装最稳：

- **第一晚**：`dshmarket` + `billion-context` + `modlens`。市场、记性、眼睛，这三件套当天晚上就能让你感觉出明显变化。
- **第二、三天**：`dsh-better-sidebar` + `dsh-free-search`。工作台布局和联网搜索需要结合你的习惯微调，慢一点没关系。
- **一周后**：`cc-safety-net` + `dsh-cost-meter` + `dsh-mnemon` + `dsh-im` + `dsh-windows-mcp`。安全锁、账本和远程控制，等你有了一定使用习惯后，再按需配好白名单和权限参数。

## 7. 小结：先定标准，再谈必装

说到底，榜单帮你排优先级，功能互补帮你控数量，权限清单帮你排雷。这三关都过了，才配叫“必装”。至于那些可爱的、炫酷的、评分虚高的花哨插件，等这十个用顺手了再慢慢折腾也不迟。

作者在文末留了一个互动问题：**你给 DSH 装过最香、或者装完最后悔的一个插件是哪个？**

> 💡 **<span style="color:#2980b9">这份清单最有价值的部分不是那十个名字，而是“四道筛子”：以后遇到新插件，先按缺口、重叠、可维护性、权限四关过一遍，再决定装不装。</span>**

> [!note] 原文出处
> 微信公众号「Gdplay玩AI草图」《DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台》，2026-11-26。
