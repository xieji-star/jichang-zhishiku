---
title: "Deepseek Harness 进阶教程（一）：用 dsh-use-codex 把任务转包给 Codex"
type: 其他
date: 2026-11-11
author: Git源宝
tags:
  - DeepSeek Harness
  - DSH
  - 插件
  - dsh-use-codex
  - Codex
  - Codex CLI
  - 进阶教程
source: "[[资料库/微信公众号文章/Git源宝/2026-11-11 - Deepseek Harness 进阶教程（一）]]"
url: "https://mp.weixin.qq.com/s/KXQpCeWFlRGOR2UHiQtEBA"
created: 2026-11-29
updated: 2026-11-29
---

# Deepseek Harness 进阶教程（一）：用 dsh-use-codex 把任务转包给 Codex

> [!summary] 概要
> 本文整理自微信公众号「Git源宝」2026-11-11 的「进阶教程（一）」。和前几篇“给 DSH 加功能”的插件不同，这篇讲的是 **dsh-use-codex**：让 DSH 把代码任务**委派给本机安装的 Codex CLI** 执行，做完再把结果返回 DSH，而不是简单切换模型。文章给出完整落地流程：环境准备（DSH、Node.js 20+、Codex CLI，作者验证组合为 DSH `0.2.1-rc.2` + Node.js `22.x` + Codex CLI `0.166.0`）→ 安装与登录／中转配置 → 在插件市场安装 `dsh-use-codex` → 编辑 `cordis.patch.yml` 配置 Codex 路径与允许目录 → 用 `codex_status`／`codex_run` 验证 → 两个实战（生成待办事项网页、分析 GestaltX 开源项目）→ 开关委派与排错。作者结论：适合同时用 DSH 和 Codex 的人，但目前只能做一次性任务，算不上两个 AI 真正意义上的持续协作。

> [!warning] 使用提醒
> **改配置前先备份**：插件需要手动编辑 `cordis.patch.yml`，改坏了 DSH 可能读不到配置；务必先 `cp` 一份 `.bak`。**YAML 对缩进和空格极其严格**：`allowedRoots` 下的横杠 `-` 后面必须有空格，不能写成 `-/Users/...`。**权限先收紧**：`allowedRoots` 第一次只填测试目录，`allowDangerFullAccess` 保持 `false`，确认流程跑通再逐步放开。**文章以 macOS 为例**，路径（如 `/Users/...`、`/opt/homebrew/bin/codex`）和打开 profile 文件夹的 `open` 命令在 Windows 上要换成本地写法。

## 相关笔记

- [[2026-11-05-【全网最全】DeepSeek Harness超详细教程！50分钟吃透DSH，让SuperAgent给你干活！]] — DSH 基础课：模式、权限、斜杠指令与插件实战，先弄懂“插件”和“权限”再动手改配置
- [[2026-11-10-DeepSeek Harness 大肥鱼终极教程：新手进阶_插件生态_界面美化_手机端互通_全能鲸鱼娘【附完整文档】]] — DSH 进阶课：插件生态、插件市场（dsh-market）与界面美化，本文的“插件市场搜索安装”可对照第 4 节
- [[2026-11-08-DeepSeek Harness 必装 20 个插件]] — 20 个实用插件清单：本文是其中“单插件深挖”的补充，另有 dsh-local-ai、dsh-mcp-panel 等同类能力
- [[2026-11-13-5个超火的DeepSeek Harness插件，这才是完全体！]] — 5 个热门插件：插件市场、识图、上下文压缩、联网搜索、自媒体工作台
- [[2026-11-26-DSH（DeepSeek Harness）必装 10 大插件清单：直接把毛坯房改造成精装工作台]] — 带硬标准的十强清单：安全护栏、成本账本、记忆系统，可与本文的委派能力搭配
- [[2026-11-04-DeepSeek harness 大肥鱼全攻略]] — 全流程整合：从安装 DSH、配模型、建人设到接入各平台

## 相关链接

| 名称 | 用途 | 链接／命令 | 来源 |
|:---|:---|:---|:---|
| **dsh-use-codex** | 让 DSH 把任务委派给本机 Codex CLI（本文主角） | <https://github.com/chaorenzeng/dsh-use-codex> | 原文给出 |
| **Node.js** | JavaScript 运行环境，Codex CLI 的前置依赖 | <https://nodejs.org/en> | 原文给出 |
| **Codex CLI** | OpenAI 的命令行编程工具，插件实际调用它执行任务 | `npm install -g @openai/codex` | 原文给出（安装命令） |
| **GestaltX** | iOS 27.x 的 MobileGestalt 编辑工具，用作实战二的分析对象 | <https://github.com/huamidev/GestaltX> | 原文给出 |
| 原文文章 | 微信公众号「Git源宝」原文 | <https://mp.weixin.qq.com/s/KXQpCeWFlRGOR2UHiQtEBA> | 原文链接 |

## 索引

- 🧩 [[#1. dsh-use-codex 是什么]] — 让 DSH 把任务交给 Codex，做完再把结果带回来
- 🧰 [[#2. 前置准备：DSH、Node.js 与 Codex CLI]] — 版本要求、安装与登录／中转配置
- 📦 [[#3. 安装插件并配置 Codex 路径]] — 插件市场安装 + `cordis.patch.yml` 六项配置
- ✅ [[#4. 验证插件：codex_status 与 codex_run]] — 两条测试消息确认委派链路打通
- 🌐 [[#5. 实战一：让 Codex 开发一个待办事项网页]] — 在授权目录里生成 HTML／CSS／JS
- 🔍 [[#6. 实战二：让 Codex 分析 GestaltX 开源项目]] — 只读沙箱下的安全分析报告
- 🔁 [[#7. 开关委派与常见排错]] — 随时关闭／开启，两类报错的定位方法
- 🧭 [[#8. 适用人群与不足]] — 适合同时用 DSH 和 Codex 的人，但只支持一次性任务

## 1. dsh-use-codex 是什么

作者先回顾：之前给 DSH 装插件，基本都是增加新功能，比如调节模型等级、生成图片、操作浏览器，还有接入微信和 QQ；不过这些功能平时用到的并不多。这次说一个更实用的插件：**<span style="color:#2980b9">让 DSH 直接调用 Codex</span>**，用来处理代码、修改项目，甚至开发一个小工具。

它不是简单地切换模型，而是让 DSH 把任务交给 Codex 去执行；等 Codex 做完，再把结果返回到 DSH。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/1.png|760]]
*▲ 图1：DSH 把任务交给 Codex，再把结果返回当前会话。*

插件名字叫 `dsh-use-codex`，GitHub 地址为 <https://github.com/chaorenzeng/dsh-use-codex>。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/2.png|760]]
*▲ 图2：dsh-use-codex 的 GitHub 仓库。*

## 2. 前置准备：DSH、Node.js 与 Codex CLI

电脑需要安装好三样东西：**DSH、Codex CLI 和 Node.js**。开发者验证过的版本组合是 **<span style="color:#2980b9">DSH `0.2.1-rc.2`、Node.js `22.x`、Codex CLI `0.166.0`</span>**。倒不是说其他版本不能用，只是这套组合是他自己试过的，问题会小很多。

打开终端，依次输入以下命令，检查 Node.js、npm、Codex 的版本：

```bash
node -v
```

```bash
npm -v
```

```bash
codex --version
```

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/3.png|760]]
*▲ 图3：检查 Node.js、npm 与 Codex 版本。*

没有安装 Node.js 和 Codex CLI 的，跟着教程走。先安装 Node.js：如果已经安装 Node.js 20 或以上，并且 npm 正常，就可以跳过这一步；目前要求的最低版本是 **Node.js 20**。Node.js 官网：<https://nodejs.org/en>。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/4.png|760]]
*▲ 图4：Node.js 官网与最低版本要求。*

再安装 Codex CLI。原文这里的命令漏了一个空格，正确写法是：

```bash
npm install -g @openai/codex
```

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/5.png|760]]
*▲ 图5：安装 Codex CLI。*

安装完成后，输入以下命令检查 Codex 版本：

```bash
codex --version
```

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/6.png|760]]
*▲ 图6：检查 Codex 版本。*

接下来配置 Codex：

- 如果使用 OpenAI 官方账号，运行 `codex`，按照提示完成登录；
- 如果使用**中转站**（第三方 API 代理服务），配置好中转站地址、模型和 API Key 就行，不需要再登录账号。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/7.png|760]]
*▲ 图7：Codex 的登录界面。*

配置完成后运行 `codex`，发一条消息，确认 Codex CLI 能正常回复。**<span style="color:#e67e22">这一步很重要：插件只是“转包”，Codex 本身跑不通，插件配置得再对也没用。</span>**

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/8.png|760]]
*▲ 图8：确认 Codex CLI 能正常回复。*

## 3. 安装插件并配置 Codex 路径

打开 DSH，进入插件市场，搜索 `DSH Use Codex`，找到插件并安装。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/9.png|760]]
*▲ 图9：在 DSH 插件市场搜索并安装 dsh-use-codex。*

安装成功后还需要配置一下：因为插件调用的是电脑上安装的 Codex CLI，所以要告诉它 Codex 在哪里，以及允许它操作哪些文件夹。

先打开终端，输入：

```bash
command -v codex
```

终端会返回 Codex 的安装路径。例如作者的是：

```bash
/Users/luoxue/.local/bin/codex
```

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/10.png|760]]
*▲ 图10：用 command -v codex 查询安装路径。*

接着创建一个专门用于测试的文件夹：

```bash
mkdir -p "$HOME/Projects/codex-demo"
```

再输入：

```bash
cd "$HOME/Projects/codex-demo"
pwd
```

记住返回的完整路径，后面配置要用。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/11.png|760]]
*▲ 图11：创建测试文件夹并获取完整路径。*

接下来配置 DSH 插件。在终端输入：

```bash
open "$HOME/.dsh/profiles/desktop"
```

正常情况下，会打开 DSH Desktop 的 profile 文件夹（**<span style="color:#e67e22">Windows 下对应路径是 `C:\Users\<用户名>\.dsh\profiles\desktop`</span>**）。找到里面的 `cordis.patch.yml`。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/12.png|760]]
*▲ 图12：DSH Desktop 的 profile 文件夹与 cordis.patch.yml。*

先备份原来的配置文件：

```bash
cp "$HOME/.dsh/profiles/desktop/cordis.patch.yml" "$HOME/.dsh/profiles/desktop/cordis.patch.yml.bak"
```

再用文本编辑器打开 `cordis.patch.yml`，在原有配置中添加下面这段：

```yaml
- id: use-codex
  name: dsh-use-codex
  config:
    enabled: true
    bin: /Users/你的用户名/.local/bin/codex
    defaultCwd: /Users/你的用户名/Projects/codex-demo
    allowedRoots:
      - /Users/你的用户名/Projects/codex-demo
    allowDangerFullAccess: false
    timeoutSec: 900
    maxOutputChars: 20000
```

各字段的作用：

- `bin`：填刚才 `command -v codex` 查询到的 Codex 安装路径。**<span style="color:#e67e22">原文配置示例里写的是 `/opt/homebrew/bin/codex`，但前文查询结果示例是 `/Users/luoxue/.local/bin/codex`，实际以你自己查询到的路径为准。</span>**
- `defaultCwd`：填测试文件夹的完整路径；
- `allowedRoots`：填允许 Codex 使用的工作目录，第一次使用先只填写测试文件夹；
- 其他参数暂时不用改。

**<span style="color:#e74c3c">YAML 对空格和缩进要求比较严格</span>**，尤其是 `allowedRoots` 下面这一行：

```yaml
allowedRoots:
  - /Users/你的用户名/Projects/codex-demo
```

横杠 `-` 后面必须有空格，不能写成 `-/Users/...`。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/13.png|760]]
*▲ 图13：cordis.patch.yml 中的插件配置。*

## 4. 验证插件：codex_status 与 codex_run

保存之后，**彻底退出 DSH，再重新打开**，然后**新建一个会话**。发送：

> 检查 Codex 委派的状态。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/14.png|760]]
*▲ 图14：检查 Codex 委派状态。*

确认能够调用 `codex_status` 后，再发送：

> 让 Codex 做：只回复 USE_CODEX_OK，不要读取或修改任何文件。
> 使用 read-only 沙箱。

注意检查工具调用记录：如果真正触发了 `codex_run`，并且返回 `USE_CODEX_OK`，说明插件已经能够调用 Codex。**<span style="color:#2980b9">`codex_status` 只证明插件加载成功，`codex_run` 返回预期内容才证明委派链路真正打通。</span>**

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/15.png|760]]
*▲ 图15：codex_run 返回 USE_CODEX_OK。*

## 5. 实战一：让 Codex 开发一个待办事项网页

验证通过后，试试实际功能。直接发送：

> 让 Codex 做：在当前授权的测试目录里开发一个待办事项网页，使用 HTML、CSS 和 JavaScript，支持添加任务、标记完成和删除任务。
> 完成后告诉我生成了哪些文件，不要操作其他目录。

Codex 执行完成后，打开刚才创建的 `codex-demo` 文件夹，检查有没有生成网页文件。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/16.png|760]]
*▲ 图16：Codex 生成待办事项网页后的文件列表。*

再用浏览器打开测试。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/17.png|760]]
*▲ 图17：浏览器中测试生成的待办事项网页。*

## 6. 实战二：让 Codex 分析 GestaltX 开源项目

除了开发网页，也能用来修改代码、修复项目报错，或者分析 GitHub 上的开源项目。作者以最近比较火的 **GestaltX** 为例：这是一个针对 iOS 27.x 的 MobileGestalt 编辑工具，可以修改部分设备功能标志和地区相关配置。GitHub：<https://github.com/huamidev/GestaltX>。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/18.png|760]]
*▲ 图18：GestaltX 项目主页。*

先把项目源码下载到之前授权的测试目录：

```bash
mkdir -p "$HOME/Projects/codex-demo" && cd "$HOME/Projects/codex-demo" && git clone https://github.com/huamidev/GestaltX.git && cd GestaltX && pwd
```

下载完成后，项目应该位于 `/Users/luoxue/Projects/codex-demo/GestaltX`（以你自己的用户名为准）。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/19.png|760]]
*▲ 图19：把 GestaltX 克隆到授权测试目录。*

然后打开 DSH，发送：

> 让 Codex 做：
> 分析 `/Users/luoxue/Projects/codex-demo/GestaltX` 项目，介绍它的主要功能、代码结构和实现原理。
> 重点检查有没有恶意代码、隐私数据收集、未经说明的网络请求或其他安全风险。
> 如果发现问题，请标明具体文件路径和代码位置。
> 最后生成一份中文分析报告，不要修改或执行项目代码，使用 read-only 沙箱。

DSH 会通过插件把任务交给 Codex；等 Codex 分析完成，再把结果返回当前会话。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/20.png|760]]
*▲ 图20：Codex 返回 GestaltX 的中文分析报告。*

## 7. 开关委派与常见排错

这个插件支持随时关闭调用。比如暂时不想让 DSH 调用 Codex，可以直接发送：

> 关闭 Codex 委派

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/21.png|760]]
*▲ 图21：关闭 Codex 委派。*

想恢复的时候，再发送：

> 开启 Codex 委派

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/22.png|760]]
*▲ 图22：重新开启 Codex 委派。*

如果安装后发现无法正常调用，按以下顺序排查：

1. **先检查 Codex CLI 本身能不能执行任务**——回到终端运行 `codex`，确认它能正常回复；
2. 如果提示找不到 `codex_run`，就检查插件有没有启用，以及重启 DSH 后是否**新建了会话**（旧会话不会自动加载新配置）；
3. 如果出现 `failed to parse overlay`，要先检查 `cordis.patch.yml` 的格式，尤其是 **<span style="color:#e74c3c">YAML 的缩进和空格</span>**。作者自己也遇到过一次，最后发现是新增配置的格式出了问题；修正之后，DSH 才能正常读取配置文件。

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/23.png|760]]
*▲ 图23：找不到 codex_run 时的排查提示。*

![[总结好的大纲以及笔记/个人/技能/AI/DeepSeek/2026-11-11-Deepseek Harness 进阶教程（一）/附件/24.png|760]]
*▲ 图24：failed to parse overlay 的 YAML 格式错误。*

## 8. 适用人群与不足

这个插件非常适合**同时用 DSH 和 Codex 的朋友**：不用再来回切换软件，直接在 DSH 里就能把任务交给 Codex，跑完就会把结果返回来，真能省去来回切换的繁琐步骤。

不过**<span style="color:#e74c3c">缺点也很明显：目前还只能做一次性任务，算不上两个 AI 真正意义上的持续协作</span>**。但平时拿来修改代码、分析项目，作者觉得已经够用了。

> 💡 **<span style="color:#2980b9">把它当成“手动触发的任务转包”而不是“双 Agent 自动协作”：每次委派仍然是 DSH 发起、Codex 执行、结果回传的单次流程。</span>**

> [!note] 原文出处
> 微信公众号「Git源宝」《Deepseek Harness 进阶教程（一）》，2026-11-11。
