---
title: "DeepSeek 又开源了！分享 6 个万 Star 开源项目"
type: 其他
date: 2026-12-01
author: Git源宝
tags:
  - 开源项目
  - GitHub
  - DeepSeek
  - DeepSeek Harness
  - AI工具
  - 视频处理
  - 下载工具
source: "[[资料库/微信公众号文章/Git源宝/2026-12-01 - DeepSeek 又开源了！分享 6 个万 Star 开源项目]]"
url: "https://mp.weixin.qq.com/s/MvOTfPckPS_EEdUKndqJGA"
created: 2026-12-01
updated: 2026-12-01
---

# DeepSeek 又开源了！分享 6 个万 Star 开源项目

> [!summary] 概要
> 本文整理自微信公众号「Git源宝」2026-12-01 的文章。作者挑了 6 个在 GitHub 上均超过 1 万 Star 的开源项目：DeepSeek 官方开源的 **dsh-superagent-prototype**（研究"让 AI 自己干活、少占用人的注意力"的主动式代码代理）、把视频逐镜头拆解的 **rea-video**、让 Windows 双击安装安卓 App 的 **ApkStart**、免费开源的 IDM 替代 **Mister Download Manager**、用中文指挥 AI 剪视频的 **ffmpeg-skill**，以及给话题做"过去 30 天"调研报告的 **Last30Days**。每个项目都附了作者的一句话体验与局限提醒。

> [!warning] 使用提醒
> - **高 Star ≠ 适合所有人**：6 个项目的用途差异很大（AI 协作 / 视频分析 / 安卓兼容 / 下载 / 剪辑 / 舆情调研），先看自己的工作流缺不缺这块能力，再决定装不装。
> - **安装开源项目属于"把陌生代码请进电脑"**：务必先读 README 确认依赖与权限，谨慎执行来历不明的安装脚本。
> - 文中 Star 数与功能描述为 **2026-12-01 原文快照**，项目迭代很快，一切以仓库最新说明为准。

## 相关笔记

- [[2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台]] — 本文第 2 个项目的 dsh-superagent 基于 DeepSeek Harness（DSH）开发，先理解 DSH 的插件生态与筛选标准，再体验官方 Agent 原型更顺
- [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：马具比喻、四种模式、四档权限与八条指令，是读懂"官方自托管 Agent"的前置知识
- [[2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！]] — 同为"工具清单"风格：一批 DSH 插件评测，可与本文的"6 个项目清单"对照阅读
- [[自动维护知识库/wiki/AI与技术工具/SKILL技能包|SKILL 技能包]] — 本文的 ffmpeg-skill、last30days-skill 都是典型 Skill 形态，先了解 Skill 机制再安装
- [[自动维护知识库/wiki/AI与技术工具/子Agent与MCP配置|子 Agent 与 MCP 配置]] — 本文的下载器支持 MCP、多个项目都提供 MCP/Agent 接口，概念可在此速查
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Agent、API Key、Token 等基础概念

## 相关链接

| 名称 | 用途 / 一句话介绍 | 链接 | 来源 |
|:---|:---|:---|:---|
| dsh-superagent-prototype | DeepSeek 官方开源：让 AI 自己干活的主动式代码代理研究原型 | [GitHub](https://github.com/deepseek-ai/dsh-superagent-prototype) | 原文给出 |
| rea-video | 视频逐镜头拆解：构图、运镜、灯光、生成方式判定 | [GitHub](https://github.com/JuneYaooo/rea-video) | 原文给出 |
| ApkStart | Windows 像装普通软件一样安装、运行安卓 App | [GitHub](https://github.com/RoutineMiku/apkstart) | 原文给出 |
| Mister Download Manager | 免费开源的 IDM 替代：多线程、断点续传、支持 MCP | [GitHub](https://github.com/anefzaoui/misterdownloadmanager) | 原文给出 |
| ffmpeg-skill | 把 FFmpeg 常用操作封装成 Skill，用中文指挥 AI 剪视频 | [GitHub](https://github.com/kajisho5/ffmpeg-skill) | 原文给出 |
| Last30Days | 给定话题，搜集 Reddit / X / YouTube / GitHub 过去 30 天信息并成报 | [GitHub](https://github.com/mvanhorn/last30days-skill) | 原文给出 |
| 原文链接 | 微信公众号「Git源宝」原文 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/MvOTfPckPS_EEdUKndqJGA) | 原文链接 |

## 索引

- 📋 [[#一、六个项目总览]] — 一屏看清 6 个项目的定位与适用人群
- 🐳 [[#二、dsh-superagent-prototype：DeepSeek 官方的「AI 管 AI」]] — 派任务、提 PR、网页管理面板
- 🎬 [[#三、rea-video：把爆款视频拆成「可复刻的镜头清单」]] — 逐镜头分析 + HTML/PDF 报告 + VIDEO.md
- 📱 [[#四、ApkStart：Windows 双击装安卓 App]] — 桌面图标、独立窗口、共享文件夹
- ⬇️ [[#五、Mister Download Manager：开源免费的全能下载器]] — IDM 替代 + yt-dlp + MCP
- ✂️ [[#六、ffmpeg-skill：用中文指挥 AI 剪视频]] — 封装 FFmpeg + 成片检查 + 本地审阅页
- 📡 [[#七、Last30Days：给话题做一份「过去 30 天」调研报告]] — Reddit / X / YouTube / GitHub 一网打尽
- 🧭 [[#八、怎么挑、怎么装：三条实用建议]] — 选型思路、安装入口与风险提示

## 一、六个项目总览

| 项目 | 一句话定位 | 适合谁 | 仓库 |
|:---|:---|:---|:---|
| **dsh-superagent-prototype** | DeepSeek 官方"AI 管 AI"研究原型：在 GitHub / 飞书派活，它自己开会话、改代码、提 PR | 想体验"Agent 自动开发"与异步协作的人 | [GitHub](https://github.com/deepseek-ai/dsh-superagent-prototype) |
| **rea-video** | 把任何视频逐镜头拆成"可复刻的拍摄方案" | 内容创作者、视频研究者 | [GitHub](https://github.com/JuneYaooo/rea-video) |
| **ApkStart** | Windows 双击 APK 即装安卓应用，像普通软件一样运行 | 想在电脑上用安卓应用的人 | [GitHub](https://github.com/RoutineMiku/apkstart) |
| **Mister Download Manager** | 免费开源的 IDM 替代，多线程 + 断点续传 + MCP | 经常下载大文件、网络视频的人 | [GitHub](https://github.com/anefzaoui/misterdownloadmanager) |
| **ffmpeg-skill** | 把 FFmpeg 封装成 Skill，用中文让 AI 剪视频并自检成片 | 需要批量处理视频的人 | [GitHub](https://github.com/kajisho5/ffmpeg-skill) |
| **Last30Days** | 给定话题，搜集过去 30 天全网讨论并生成调研报告 | 追 AI 资讯、做选题调研的人 | [GitHub](https://github.com/mvanhorn/last30days-skill) |

> [!note] 关于 Star 数
> 原文称 6 个项目"每个在 GitHub 上都超过了 1 万 Star"，其中明确给出数字的是 dsh-superagent-prototype（2.4 万+）。Star 数实时变动，<span style="color:#2980b9">排名只代表社区关注度，不代表质量或安全性</span>。

## 二、dsh-superagent-prototype：DeepSeek 官方的「AI 管 AI」

DeepSeek 前段时间开源的**主动式代码代理**（Agent，能自己规划并执行任务的 AI 程序）研究项目，目前 2.4 万多 Star。

官方文档里有一个设计理念，作者觉得很值得琢磨：

> <span style="color:#2980b9">**"尽可能少地占用人的注意力，尽可能多地创造价值。"**</span>

接到任务后，AI 自己去干活；**任务完成了、遇到解决不了的问题、或者需要你做决定的时候，再来找你**。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_1.png|760]]
*▲ 图1：dsh-superagent 的项目说明——主动式代码代理，任务完成后回到对话里汇报结果。*

- **技术底座**：基于 DeepSeek Harness（DSH，DeepSeek 官方的"马具"Agent 框架）开发，<span style="color:#e67e22">目前主要用于 GitHub 仓库的开发协作</span>。
- **怎么派活**：配置好之后，可以在 **GitHub 或飞书**里给它安排开发任务。
- **它会做什么**：创建独立的会话和工作目录 → 修改代码 → 提交 PR（Pull Request，合并请求）→ 回到原来的对话里告诉你结果。
- **管理面板**：带一个网页面板，可以查看正在执行的任务，以及哪些事情需要人工处理。

> [!warning] 注意
> 原文明确说明这是 <span style="color:#e74c3c">**研究原型**</span>，并非开箱即用的生产力工具；原文档也提示"请将其视为研究代码，而非可用于生产环境的软件"，尝鲜前要有心理预期。

## 三、rea-video：把爆款视频拆成「可复刻的镜头清单」

刷到一条做得特别好的产品宣传片，想知道它到底是怎么做出来的？可以把视频交给 rea-video。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_2.png|760]]
*▲ 图2：rea-video 的拆解示例——按镜头列出内容、素材构成与生成方式。*

**它会按镜头逐个分析**：

- 构图、运镜、灯光、字幕、转场；
- 音乐和音效出现的时间点；
- 还会尝试判断哪些画面是**实拍**、哪些可能是 **AI 生成**、哪些是通过**代码制作**的。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_3.png|760]]
*▲ 图3：拆解报告中的逐镜头分析表——时间、景别、画面内容、运镜、生成占比一目了然。*

**输出两份东西**：

1. **HTML 或 PDF 格式的拆解报告**：方便人直接查看；
2. **VIDEO.md**：<span style="color:#e67e22">**专门给 Agent 阅读的格式**</span>，方便把拆解结果直接喂给 AI 复刻或二创。

**安装与使用**：电脑上需要 **Python 3.10+** 和 **FFmpeg**；直接把下面这段提示词交给 Codex 或 Claude Code（原文给出）：

> 帮我安装这个开源项目：https://github.com/JuneYaooo/rea-video
> 检查并安装所需的运行环境，分析我提供的视频，生成中文视频拆解报告和 VIDEO.md 文件。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_4.png|760]]
*▲ 图4：rea-video 的 GitHub 仓库主页——"对任何视频进行逆向工程，逐个镜头：拍摄、AI 生成还是代码制作？"*

> [!tip] 能力边界
> <span style="color:#2980b9">不额外接入视频模型，也能使用基础的离线分析功能</span>；想进一步提高效果，可以配置 Gemini、豆包等支持视频理解的模型，并生成每个镜头对应的参考提示词。

## 四、ApkStart：Windows 双击装安卓 App

让 Windows 电脑像安装普通软件一样，安装和运行安卓 App。

以前想在电脑上用安卓软件，通常得先装一个安卓模拟器，每次使用还要先开模拟器、再去里面找应用。ApkStart 把这个过程简化了：

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_5.png|760]]
*▲ 图5：ApkStart 的 GitHub 仓库页——开源免费，自带 QEMU 运行时。*

- **双击即装**：配置好运行环境后，直接双击 APK 文件（Android 应用安装包）就能安装安卓应用；
- **像普通软件一样用**：安卓 App 会出现在桌面和开始菜单，点击图标运行，以**独立窗口**显示、可调整窗口大小；
- **共享文件夹**：电脑和安卓之间支持共享目录——比如在安卓 App 里保存一张图片，通过共享目录就能在 Windows 上找到它；
- **ARM 兼容模式**：部分仅提供 ARM 架构版本的安卓应用，可以尝试开启兼容模式运行。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_6.png|760]]
*▲ 图6：ApkStart 首次运行界面——自动准备 adb 工具链、安卓运行时与系统镜像，无需手动装模拟器。*

> [!warning] 本质提醒
> <span style="color:#e74c3c">**它底层依然使用安卓模拟环境，只是把模拟器的操作过程隐藏了起来。**</span> 对性能敏感的应用（游戏、大型 App）别抱太高期待。

## 五、Mister Download Manager：开源免费的全能下载器

一个免费、开源的 **IDM**（Internet Download Manager，Windows 上最著名的收费下载工具）替代品。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_7.png|760]]
*▲ 图7：Mister Download Manager 的 GitHub 仓库页——用 Rust 编写，支持 Windows / Linux / macOS。*

**核心能力**：

- **多线程下载**：下载大文件时把文件分成多个部分同时下载；
- **断点续传**：中途断网或电脑重启，只要服务器支持续传，就能接着之前的进度下载；
- **浏览器扩展**：配合浏览器接管下载任务；
- **无广告、无需注册账号**；
- **扩展下载类型**：借助 yt-dlp 等开源工具下载网络视频，也支持磁力链接和种子下载。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_8.png|760]]
*▲ 图8：Mister Download Manager 的下载任务界面——分类管理、断点续传、实时传输速率。*

> [!tip] 亮点：支持 MCP
> <span style="color:#2980b9">它支持 MCP（Model Context Protocol，模型上下文协议，让 AI 能调用外部工具的开放协议）</span>——配置好之后，可以让 AI 帮你添加下载任务、查看下载进度、暂停下载。

平台支持：Windows 和 Linux，另提供 macOS 实验性版本。

## 六、ffmpeg-skill：用中文指挥 AI 剪视频

**FFmpeg**（最强大的开源音视频处理工具）功能很强——压缩、转格式、裁剪、加字幕都能做——就是命令和参数太多。

`ffmpeg-skill` 把这些常用操作封装好了，还专门设计了**一套检查成片的流程**：

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_9.png|760]]
*▲ 图9：ffmpeg-skill 的项目主页——"给你的编码代理配备一个视频编辑器"。*

- **用中文下指令**：安装到 Codex、Claude Code 等工具里，直接用中文告诉 AI 想怎么剪视频；
- **先读参数再动手**：AI 会先读取视频的时长、分辨率、帧率和音轨，再调用 FFmpeg 处理；
- **成片自检**：<span style="color:#e67e22">剪完以后，还会检查成片的实际参数是否符合要求</span>——不只是"跑完命令"，而是验证结果；
- **字幕**：想自动识别语音生成字幕，需要配置本地语音识别引擎；
- **本地审阅页**：剪辑完成后可以让 AI 生成一个本地 HTML 审阅页面，查看视频画面、字幕、时间轴以及每一步的处理结果；哪里不满意可以记录修改意见，再交给 AI 继续调整；
- **批量处理**：<span style="color:#2980b9">给几十个视频统一分辨率、压缩体积或者批量添加水印</span>。
- **延伸阅读**：如果希望让 AI 直接操作剪辑时间轴或用代码渲染动效，可对照阅读 [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1|超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1]]。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_10.png|760]]
*▲ 图10：ffmpeg-skill 生成的本地 HTML 审阅页——画面、字幕、时间轴与处理结果一屏可见。*

## 七、Last30Days：给话题做一份「过去 30 天」调研报告

适合经常关注 AI 资讯、科技热点的人。

**工作方式**：给它一个话题，它会去 **Reddit、X、YouTube、GitHub** 等平台搜集过去 30 天的相关信息，再结合**发布时间、点赞、评论**等数据，整理成一份调研报告。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-12-01-DeepSeek 又开源了！分享 6 个万 Star 开源项目/附件/img_11.png|760]]
*▲ 图11：Last30Days 输出的调研报告示例——按条目汇总各平台讨论热度与链接。*

**典型用法**：某个 AI 工具刚发布新版本——除了看官方更新说明，还能从报告里看出<span style="color:#e67e22">**网友最喜欢哪些功能、哪些问题被反复提到**</span>。这种"官方口径 + 社区口碑"的对照，是单看新闻得不到的。

**兼容性**：支持 Codex、Claude Code，也支持经常使用的 **DSH**（DeepSeek Harness）。

## 八、怎么挑、怎么装：三条实用建议

1. **按"缺口"挑，不按 Star 挑**：先问自己"没有它，这件事我做不做得成"——做视频拆解的选 rea-video，要下载管理的选 Mister Download Manager，别因为星多就全装。
2. **优先用 AI 代装**：这类项目大多给了"把仓库链接发给 Claude Code / Codex 让它装"的方式（如 rea-video 的提示词），比手动配环境省心；但 <span style="color:#e74c3c">**装之前先看一眼 README 要求了哪些权限和依赖**</span>，开源 ≠ 绝对安全。
3. **先小规模试用再进工作流**：尤其是官方明说是"研究原型"的项目（dsh-superagent-prototype），<span style="color:#e67e22">**在生产环境大规模采用前，务必自己评估稳定性**</span>。

> [!note] 原文出处
> 微信公众号「Git源宝」《DeepSeek 又开源了！分享 6 个万 Star 开源项目》，2026-12-01。原文末尾关于作者后续计划（游戏化学科 App 等）的内容属于个人推广，本笔记未收录。
