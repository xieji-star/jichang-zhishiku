---
title: "DeepSeek Harness 必装 20 个插件：一次补齐 20 种实用能力"
type: 其他
date: 2026-11-08
author: Git源宝
tags:
  - DeepSeek Harness
  - DSH
  - 插件
  - 插件推荐
  - dsh-desktop-reasoning-slider
  - dsh-image-gen
  - dsh-minigames
source: "[[资料库/微信公众号文章/Git源宝/2026-11-08 - DeepSeek Harness 必装 20 个插件]]"
url: "https://mp.weixin.qq.com/s/OUv8LVIgdHUEHaKe9n78Sg"
created: 2026-11-29
updated: 2026-11-29
---

# DeepSeek Harness 必装 20 个插件

> [!summary] 概要
> 本文整理自微信公众号「Git源宝」2026-11-08 的文章。作者此前已整理过一批 DSH 插件（桌面客户端、浏览器控制、视觉工具、鲸鱼娘皮肤），这次又挑了 20 个偏实用的插件，每个都给出 GitHub 地址与界面截图。内容覆盖四大方向：**对话与输入体验**（推理滑杆、技能选择、输入历史、@ 文件、批注、撤回、聊天导出）、**能力扩展**（AI 生图、文档解析、联网搜索、操作桌面、iOS 模拟器、本地模型）、**稳定与安全**（自动续跑、MCP 面板、网络诊断、敏感信息脱敏），以及**用量与娱乐**（成本统计、小游戏、手机端优化）。文章定位是“插件补充包”，适合已经装好 DSH、想继续按需加能力的用户。

> [!warning] 使用提醒
> **20 个插件不必全装**：它们面向不同场景，装得越多，冲突风险和启动负担越大，建议先挑自己缺的能力。**注意平台与依赖限制**：dsh-computer-use 目前只支持 macOS；dsh-image-gen、dsh-plugin-mineru、dsh-local-ai 等需要额外的 API Key、外部服务或本地环境。**装完记得启用**，否则插件不会生效。

## 相关笔记

- [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：马具比喻、四种模式、四档权限、八条指令与插件实战，适合先补概念
- [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】]] — DSH 进阶课：插件生态（含 dsh-market 插件超市）、界面美化、手机端互通与鲸鱼娘
- [[2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！]] — 另一份插件清单：dsh-market、dsh-vision-router、billion-context、ModSearch、dsh-media-desk，可与本文的 20 个插件互补挑选
- [[2026-11-11-Deepseek Harness 进阶教程（一）]] — 单插件深挖：用 dsh-use-codex 把编码任务转包给本机 Codex CLI
- [[2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台]] — 带筛选标准的“十强清单”，可与本文对照看哪些插件真正值得装
- [[2026-11-04-DeepSeek harness 大肥鱼全攻略]] — 全流程整合：从安装、配模型、建人设到接入 QQ／微信／B 站／抖音
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Token 计费、API Key、Agent 等基础概念，可配合本文插件说明阅读

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| **dsh-desktop-reasoning-slider** | 推理等级滑杆与生效诊断（第 2.1 节） | <https://github.com/yeluoshuangyu/dsh-desktop-reasoning-slider> | 原文给出 |
| **dsh-image-gen** | 在 DSH 内做 AI 生图与图片创作（第 3.1 节） | <https://github.com/shanliuling/dsh-image-gen> | 原文给出 |
| **dsh-computer-use** | 让 AI 操作 macOS 桌面（第 3.4 节） | <https://github.com/Anionex/dsh-computer-use> | 原文给出 |
| **dsh-free-search** | 多引擎联网搜索（第 3.3 节） | <https://github.com/DDDMUC/dsh-free-search> | 原文给出 |
| **dsh-minigames** | 18 款离线小游戏面板（第 6.1 节） | <https://github.com/lhh010/dsh-minigames> | 原文给出 |
| **dsh-plugin-mineru** | MinerU 文档结构化解析（第 3.2 节） | <https://github.com/HuanLinOTO/dsh-plugin-mineru> | 原文给出 |
| **dsh-auto-continue** | 意外中断后自动续跑（第 4.1 节） | <https://github.com/HsiangNianian/dsh-auto-continue> | 原文给出 |
| **dsh-ios** | 接入 iOS 模拟器与真机（第 3.5 节） | <https://github.com/ZSeven-W/dsh-ios> | 原文给出 |
| **dsh-share** | 聊天记录导出为图片／Markdown（第 2.7 节） | <https://github.com/hellodigua/dsh-share> | 原文给出 |
| **dsh-meow-smooth** | 手机端通知与界面优化（第 6.2 节） | <https://github.com/Phant0Meow/dsh-meow-smooth> | 原文给出 |
| **dsh-skill-picker** | 输入框旁的技能选择入口（第 2.2 节） | <https://github.com/a735624258/dsh-skill-picker> | 原文给出 |
| **dsh-annotation** | 对 AI 回复添加批注（第 2.5 节） | <https://github.com/omdsh-dev/dsh-annotation> | 原文给出 |
| **dsh-composer-history** | 终端式输入历史与 Ctrl+R 搜索（第 2.3 节） | <https://github.com/PerryLink/dsh-composer-history> | 原文给出 |
| **dsh-at-file** | 输入 @ 引用工作区文件（第 2.4 节） | <https://github.com/FSMargoo/dsh-at-file> | 原文给出 |
| **dsh-local-ai** | 接入本地 Ollama 模型（第 3.6 节） | <https://github.com/PerryLink/dsh-local-ai> | 原文给出 |
| **dsh-cost-meter** | Token 消耗与费用统计（第 5 节） | <https://github.com/Han-1413141/dsh-cost-meter> | 原文给出 |
| **dsh-mask** | 请求前敏感信息脱敏（第 4.4 节） | <https://github.com/PerryLink/dsh-mask> | 原文给出 |
| **dsh-mcp-panel** | MCP 服务器可视化管理（第 4.2 节） | <https://github.com/PerryLink/dsh-mcp-panel> | 原文给出 |
| **dsh-network-settings** | 网络与代理配置诊断（第 4.3 节） | <https://github.com/kanneiren/dsh-network-settings> | 原文给出 |
| **dsh-recall-plugin** | 消息撤回并恢复工作区文件（第 2.6 节） | <https://github.com/limbo947/dsh-recall-plugin> | 原文给出 |
| 原文文章 | 微信公众号「Git源宝」原文 | <https://mp.weixin.qq.com/s/OUv8LVIgdHUEHaKe9n78Sg> | 原文链接 |

## 索引

- 🧭 [[#1. 先看全貌：20 个插件一览]] — 一张表看清 20 个插件各自解决什么问题
- 💬 [[#2. 模型与对话体验]] — 推理滑杆、技能选择、输入历史、@ 文件、批注、撤回、导出
- 🛠️ [[#3. 能力扩展：从“会聊天”到“能干活”]] — 生图、文档解析、联网搜索、操作桌面、iOS 模拟器、本地模型
- 🛡️ [[#4. 稳定与安全：自动续跑、MCP、网络与脱敏]] — 中断续跑、MCP 管理、网络诊断、敏感信息脱敏
- 💰 [[#5. 用量与成本：dsh-cost-meter]] — 按会话与模型统计 Token 与费用
- 🎮 [[#6. 娱乐与移动端：小游戏与手机优化]] — 18 款离线小游戏与手机端通知
- ⚙️ [[#7. 安装与使用建议]] — 按需安装、先装什么、注意哪些坑

## 1. 先看全貌：20 个插件一览

作者在前言里交代了背景：**<span style="color:#2980b9">DSH 的大部分能力都靠插件堆出来</span>**，此前已经整理过桌面客户端、浏览器控制、视觉工具和鲸鱼娘皮肤，这次又挑了 20 个“都比较实用”的插件。

**<span style="color:#e67e22">这 20 个插件不必全装，按需挑选即可。</span>** 先看总表建立印象，再跳到对应小节看细节：

| # | 插件 | 一句话用途 |
|:---:|:---|:---|
| 1 | dsh-desktop-reasoning-slider | 在聊天界面直接调推理档位 |
| 2 | dsh-image-gen | 在 DSH 里做 AI 生图与图片创作 |
| 3 | dsh-computer-use | 让 AI 操作 macOS 桌面 |
| 4 | dsh-free-search | 多引擎联网搜索 |
| 5 | dsh-minigames | 18 款离线小游戏面板 |
| 6 | dsh-plugin-mineru | 复杂文档结构化解析 |
| 7 | dsh-auto-continue | 意外中断后自动续跑 |
| 8 | dsh-ios | 接入 iOS 模拟器与真机 |
| 9 | dsh-share | 聊天记录导出与分享 |
| 10 | dsh-meow-smooth | 手机端通知与界面优化 |
| 11 | dsh-skill-picker | 输入框旁的技能选择入口 |
| 12 | dsh-annotation | 对 AI 回复添加批注 |
| 13 | dsh-composer-history | 终端式输入历史 |
| 14 | dsh-at-file | 输入 @ 引用工作区文件 |
| 15 | dsh-local-ai | 接入本地 Ollama 模型 |
| 16 | dsh-cost-meter | Token 消耗与费用统计 |
| 17 | dsh-mask | 请求前敏感信息脱敏 |
| 18 | dsh-mcp-panel | MCP 服务器可视化管理 |
| 19 | dsh-network-settings | 网络与代理配置诊断 |
| 20 | dsh-recall-plugin | 消息撤回并恢复工作区文件 |

## 2. 模型与对话体验

这一组插件不改 DSH 的“本事”，而是改你每天和它打交道的方式：调档位、选技能、翻历史、引文件、写批注、撤回消息、导出对话。

### 2.1 dsh-desktop-reasoning-slider：推理档位滑杆

这个插件给 DSH Desktop 增加了**<span style="color:#2980b9">推理等级调节滑杆</span>**，可以直接在聊天界面切换当前模型支持的推理档位，不用反复进入设置页面。

它还提供**生效诊断**，方便查看档位是否成功更新到 DSH 会话。另外作者做了一个闪电按钮，可以为下一条消息附加一次性的子代理使用偏好提示。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/1.png|760]]
*▲ 图1：dsh-desktop-reasoning-slider 的推理档位滑杆。*

### 2.2 dsh-skill-picker：输入框旁的技能入口

这个插件直接在聊天输入框旁边增加了**<span style="color:#2980b9">技能选择入口</span>**。点击之后，可以从已经安装的技能（Skill）中进行选择，再自动插入对应的调用指令，省去记技能名的麻烦。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/12.png|760]]
*▲ 图2：dsh-skill-picker 的技能选择入口。*

### 2.3 dsh-composer-history：终端式输入历史

这个插件给聊天输入框增加了类似终端的输入历史功能：

- 支持用方向键查找之前发送过的内容；
- 支持 **<span style="color:#2980b9">Ctrl+R 反向搜索历史输入</span>**；
- 还能恢复未发送的草稿、保留光标位置，以及按照工作区查找相关输入记录。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/14.png|760]]
*▲ 图3：dsh-composer-history 的输入历史界面。*

### 2.4 dsh-at-file：@ 引用工作区文件

这个插件给 DSH 增加**<span style="color:#2980b9">文件引用能力</span>**：在聊天输入框里输入 `@`，就可以搜索当前工作区里的文件；找到需要的文件后，可以直接将路径插入消息中。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/15.png|760]]
*▲ 图4：dsh-at-file 的 @ 文件搜索。*

### 2.5 dsh-annotation：对话批注

这个插件提供的是对话批注功能：可以直接选中 AI 回复中的某段文字，然后添加修改意见。**<span style="color:#e67e22">批注会随着下一条消息一起提交给 Agent</span>**，比重新描述“上面第几段哪里不对”更省事。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/13.png|760]]
*▲ 图5：dsh-annotation 的对话批注。*

### 2.6 dsh-recall-plugin：消息撤回

这个插件给 DSH 增加了消息撤回功能：

- 可以将**聊天记录和工作区文件一起**恢复到指定消息发送之前的状态；
- 撤回后，原来的消息和附件会重新回到输入框，修改后可以再次发送；
- 原来的会话也会保留，不会直接删除历史记录。

> 🔴 **<span style="color:#e74c3c">注意撤回范围包含工作区文件：它不只是“删掉一条消息”，还会把文件改动一起回退。</span>** 用在工作区里之前，先确认没有其他重要改动被一并撤销。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/21.png|760]]
*▲ 图6：dsh-recall-plugin 的撤回效果。*

### 2.7 dsh-share：聊天记录导出与分享

这个插件主要用来导出和分享 DSH 的聊天记录：

- 支持选择单轮或者多轮对话，将聊天内容导出为图片或 Markdown 文件；
- 可以一次性整理较长的对话，不用手动截取多张图片再拼接；
- 导出时还能**<span style="color:#2980b9">保留 Markdown 排版</span>**，包括标题、代码块、列表等内容。

图片格式方便直接发送给朋友，或者分享到社交平台；Markdown 则适合保存到本地，后续继续编辑、整理成笔记或文章。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/10.png|760]]
*▲ 图7：dsh-share 的导出选项。*

## 3. 能力扩展：从“会聊天”到“能干活”

这一组插件给 DSH 补上出厂时没有的硬能力：生图、读文档、上网、操作桌面、碰 iOS、跑本地模型。

### 3.1 dsh-image-gen：在聊天窗口里直接生图

这是一个给 DSH 增加 AI 生图能力的插件。安装配置之后，可以直接在聊天窗口里生成图片，也支持上传参考图进行编辑，不用频繁切换到其他生图网站。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/2.png|760]]
*▲ 图8：dsh-image-gen 在聊天窗口中生图。*

除了基本的文生图、图生图，开发者还做了一个图片创作工作台，里面集成了图库管理、多模型对比、批量生成以及提示词管理等功能。

项目还**<span style="color:#e67e22">内置了 500 多条提示词</span>**，支持连接 <span style="color:#2980b9">**ComfyUI**</span>（本地可视化生图工作流工具），也可以配置不同的云端生图服务。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/3.png|760]]
*▲ 图9：dsh-image-gen 的图片创作工作台。*

### 3.2 dsh-plugin-mineru：复杂文档的结构化解析

这个插件能让 DSH 更好地读取和分析复杂文档：接入 **<span style="color:#2980b9">MinerU</span>**（文档结构化解析工具）后，可以**<span style="color:#2980b9">先对文档进行结构化解析，再把结果交给 DSH 处理</span>**。

- 支持 PDF、图片、Word、PPT、Excel 等格式；
- 具备文字识别（OCR）、表格提取、公式解析和复杂版面识别等能力；
- 还能将解析结果转换成 Markdown 或 JSON（结构化数据格式）。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/7.png|760]]
*▲ 图10：dsh-plugin-mineru 的解析流程。*

### 3.3 dsh-free-search：给 DSH 装上联网搜索

这个插件给 DSH 增加了网络搜索能力：

- 支持多个搜索引擎，其中**<span style="color:#e67e22">部分搜索方式不需要单独申请 API Key</span>**（调用服务的密钥）；
- 安装配置后，Agent 可以调用搜索工具获取网络信息。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/5.png|760]]
*▲ 图11：dsh-free-search 的搜索配置。*

### 3.4 dsh-computer-use：让 AI 操作 macOS 桌面

它可以让 DeepSeek Harness 获得一定的电脑操作能力。**<span style="color:#e74c3c">目前只支持 macOS</span>**，通过系统的辅助功能接口，获取窗口、按钮和其他界面元素的信息，再根据 Agent 的指令执行操作。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/4.png|760]]
*▲ 图12：dsh-computer-use 的界面元素识别。*

### 3.5 dsh-ios：把 iOS 模拟器接进对话

它把 iOS 模拟器的操作能力接进了 DSH 对话。项目提供了一组工具，让 Agent 能启动模拟器、构建应用、识别界面元素、点击操作并检查结果。同时还能**<span style="color:#2980b9">通过数据线连接 iPhone</span>**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/9.png|760]]
*▲ 图13：dsh-ios 的模拟器操作能力。*

### 3.6 dsh-local-ai：接入本地 Ollama 模型

这个插件可以把本地 **Ollama**（本地大模型运行工具）模型接入 DSH：

- 提供本地模型发现、下载、删除和信息查看等功能；
- 支持按照任务类型或者关键词选择本地模型；
- 另外还有**<span style="color:#2980b9">云端回退机制</span>**——如果当前任务不适合由本地模型处理，或者本地模型无法正常完成，可以根据配置尝试切换到云端。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/16.png|760]]
*▲ 图14：dsh-local-ai 的本地模型管理。*

## 4. 稳定与安全：自动续跑、MCP、网络与脱敏

### 4.1 dsh-auto-continue：意外中断后自动续跑

它主要解决 Agent 意外中断后，需要手动让它继续执行的问题。插件可以识别部分非人为中断情况，并尝试自动发送继续执行的指令。

但**<span style="color:#e74c3c">它不是单纯地无限重复发送“继续”</span>**：开发者加入了错误分类、重试次数限制、冷却时间和循环保护。对于已经出现明显错误、继续执行也无法解决的情况，可以停止自动重试。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/8.png|760]]
*▲ 图15：dsh-auto-continue 的续跑设置。*

### 4.2 dsh-mcp-panel：MCP 可视化面板

这个插件给 DSH 的 **MCP**（Model Context Protocol，模型上下文协议，用来接入外部工具与数据源）功能增加了一套**<span style="color:#2980b9">可视化管理界面</span>**：

- 查看已经配置的 MCP 服务器；
- 检查连接状态；
- 管理相关配置；
- 测试工具调用。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/19.png|760]]
*▲ 图16：dsh-mcp-panel 的 MCP 管理界面。*

### 4.3 dsh-network-settings：网络与代理诊断

这个插件主要用于检查 DSH 的网络和代理配置，支持 <span style="color:#2980b9">**Windows、WSL 和 macOS**</span> 等环境。它可以帮助检查网络连接状态、检测代理设置，并提供部分配置修复功能。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/20.png|760]]
*▲ 图17：dsh-network-settings 的诊断结果。*

### 4.4 dsh-mask：请求前自动脱敏

这个插件主要用于敏感信息脱敏：它会在请求发送给模型之前，识别并替换部分个人信息，包括姓名、手机号、邮箱、身份证号、银行卡号、地址以及部分密钥信息。

> ⚠️ **<span style="color:#e74c3c">脱敏是“减少暴露”，不是“绝对安全”：插件只能按规则识别常见字段，不保证覆盖所有敏感内容；真正涉及机密的资料，仍应自己判断能否上传。</span>**

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/18.png|760]]
*▲ 图18：dsh-mask 的脱敏规则。*

## 5. 用量与成本：dsh-cost-meter

这个插件主要用于查看 DSH 的 Token（模型处理文本的计量单位）消耗和费用：

- 按照会话、模型等维度统计用量，并根据价格配置估算成本；
- 支持预算管理、部分模型服务商余额查询，以及 **<span style="color:#e67e22">Coding Plan 套餐额度展示</span>**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/17.png|760]]
*▲ 图19：dsh-cost-meter 的用量与费用面板。*

## 6. 娱乐与移动端：小游戏与手机优化

### 6.1 dsh-minigames：18 款离线小游戏

作者“极力推荐”，因为真的是摸鱼神器：开发者直接给 DSH 做了一个小游戏面板，就在界面右侧，不需要打开网站就能玩。

目前提供 **<span style="color:#e67e22">18 款离线小游戏</span>**，包括俄罗斯方块、扫雷、2048、数独、坦克大战、吃豆人等。而且它还提供了可扩展的游戏注册机制，后续可以继续增加游戏。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/6.png|760]]
*▲ 图20：dsh-minigames 的小游戏面板。*

### 6.2 dsh-meow-smooth：手机端体验优化

这个插件主要改善 DSH 在手机端的使用体验：增加了**<span style="color:#2980b9">移动端通知功能</span>**，同时优化了手机上的部分界面布局和交互。还有手机和电脑端的通知支持，让用户更方便地了解任务状态。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-08-DeepSeek Harness 必装 20 个插件/附件/11.png|760]]
*▲ 图21：dsh-meow-smooth 的移动端通知。*

## 7. 安装与使用建议

- **通用安装方式**：打开「添加插件」→ 填入包名 → 点击安装 → **<span style="color:#e74c3c">安装后记得启用</span>**。DSH 的三种插件安装方式可参考 [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！#7. 插件实战：记忆、插件市场与视频课程地图|基础课第 7 节「插件实战」]]。
- **按需安装**：**<span style="color:#e67e22">插件多不等于任务完成得好</span>**，先有需求，再装对应能力；同时装多个改界面、抢快捷键的插件容易冲突。
- **优先确认依赖**：需要 API Key、外部服务或特定平台（如 macOS）的插件，先看 README 再装。
- **作者补充**：他原本打算写逆向教程，但觉得内容太灰色，最终放弃；插件如有安装或使用问题，可以在原文评论区讨论。

> [!note] 原文出处
> 微信公众号「Git源宝」《DeepSeek Harness 必装 20 个插件》，2026-11-08。
