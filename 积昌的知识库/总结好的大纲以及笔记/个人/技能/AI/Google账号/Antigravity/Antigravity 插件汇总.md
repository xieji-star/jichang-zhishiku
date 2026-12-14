---
title: "Antigravity 插件汇总"
type: AI工具清单
date: 2026-12-08
author: 知识库整理
tags:
  - Antigravity
  - 插件
  - Plugin
  - agy-fast
  - Ponytail
  - Obsidian Prism
  - agy-powertools
  - GravityPort
  - Cua Driver
  - MCP
source:
  - "[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式.md]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/2026-12-06-卧槽！Antigravity用户全体起立！！.md]]"
created: 2026-12-08
updated: 2026-12-08
---

# Antigravity 插件汇总

> [!summary] 概要
> 本文是 **Antigravity 专属插件汇总**，合并自 Antigravity 目录下三篇笔记中与插件有关的内容。核心信息：两篇实测文章去重后，共推荐 **5 款社区开源插件**——**agy-fast**（批处理提速 + 轻量快照，实测轮次 -34%、Token -31%）、**Ponytail**（抑制 AI 过度工程化，代码行数 -53%）、**Obsidian Prism**（全中文汉化 + 思考链实时翻译 + 双模型额度监控）、**agy-powertools**（9 国语言汉化 + 额度透视 + 上下文明细，两篇重复推荐、本表只记一次）、**GravityPort**（AI 图片/视频素材与提示词管理器）；另有一项非插件市场的 **MCP 扩展**：Google AI Studio 的 **Cua Driver**，可让 Antigravity 零代码接入 Computer Use。<span style="color:#e67e22">**安装方式有三条：对话指令安装、`agy plugin install` 命令行安装、GitHub Releases 覆盖安装。**</span>

> [!warning] 使用提醒
> - **功能高度重叠的插件二选一**：<span style="color:#e74c3c">**Obsidian Prism 与 agy-powertools 都能汉化与监控额度，同时启用可能互相冲突或增加开销**</span>；追求炫酷换肤选 Prism，偏爱轻量实用选 powertools。
> - **第三方插件先读仓库 README**：这几款均为社区开源项目，<span style="color:#e67e22">**安装前建议确认依赖、权限与更新状态，实测数据只是原作者 2026 年 11 月底的测试快照**</span>。
> - **powertools 的多账号切换有风控风险**：插件自带风险提示，默认关闭；<span style="color:#e74c3c">**开不开请自行斟酌，本文不鼓励绕过官方服务条款**</span>。
> - **Cua Driver 的原文链接缺失**：2026-12-06 的短讯把官方集成指南地址写成“见评论”，评论未随文保存；<span style="color:#2980b9">**安装前请回到 Google AI Studio 官方文档核对，不要按截图猜参数**</span>。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 插件汇总|Claude Code 插件汇总]] — Claude Code 的插件机制与 3 款推荐插件
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总|Codex 插件汇总]] — Codex 的内置插件、WeSight 与 Codex++ 增强工具
- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总（跨软件合并版）]] — 视频剪辑类 Skill（vibe-motion/skills、gbro-collage-broll 等）与技能治理的统一去处
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）|2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）]] — 5 款插件的实测出处，含安装命令与截图
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式|2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式]] — agy-powertools 的额度透视、上下文明细与多账号风险说明
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/2026-12-06-卧槽！Antigravity用户全体起立！！|2026-12-06-卧槽！Antigravity用户全体起立！！]] — Cua Driver 解锁 Computer Use 的图片短讯
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1|2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1]] — 与插件配套的视频创作流程；文中视频类 Skill 已归入 AI Skill 汇总

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| **agy-fast** | 批处理提速 + 项目快照，减少等待轮次与 Token 消耗 | [github.com/INK-Q/agy-fast](https://github.com/INK-Q/agy-fast) | 两篇均推荐 |
| **Ponytail** | 抑制 AI 过度工程化，大幅精简代码行数与耗时 | [github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 两篇均推荐 |
| **Obsidian Prism** | 完整中文汉化 + 思考链实时翻译 + 主题与双模型额度监控 | [github.com/RMvdesi/obsidian-prism](https://github.com/RMvdesi/obsidian-prism) | 两篇均推荐 |
| **agy-powertools** | 9 国语言汉化 + 额度透视 + 上下文占用明细 + 多账号切换（有风险） | [github.com/WhiteBr1ck/agy-powertools](https://github.com/WhiteBr1ck/agy-powertools) | 两篇均推荐 |
| **GravityPort** | AI 生成图片/视频自动归集 + 提示词反查（支持 MCP） | [github.com/fengseekling-coder/gravityport](https://github.com/fengseekling-coder/gravityport) | 必装插件合集 |
| **Cua Driver** | Google AI Studio 公开的电脑操作驱动，让 Antigravity 以本地 MCP 方式获得 Computer Use 能力 | 原文未给出（写的是「见评论」，评论未随文保存） | 图片转述（未确认） |
| 原文链接（李扬Talk） | 《爽爽的用Gemini4，必须要装的5个Antigravity插件》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/okR-0u4eXaJ_Khwgv3B7-A) | 2026-11-27 |
| 原文链接（大全Prompter） | 《Gemini 4 给我用爽了，必装的 3 个 Antigravity 插件！》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/nxf-jU6922lp8dYJLgbIYw) | 2026-11-30 |
| 原文链接（子昕AI编程） | 《买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/oRV-ddzC6a-JLEfsgZtC2g) | 2026-11-29 |
| 原文链接（Prompt神棍） | 《卧槽！Antigravity用户全体起立！！》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/MBTWGpaWp0AQfXWaHhsmnA) | 2026-12-06 |

## 索引

- 📋 [[#一、插件速览与三种安装方式]] — 五款插件定位、替代关系与三条安装路线
- ⚡ [[#二、agy-fast：大项目提速与省额度]] — 38 毫秒快照 + 本地批处理，轮次 -34%
- ✂️ [[#三、Ponytail：专治 AI 写代码爱加戏]] — 少写 53% 代码，高风险测试覆盖 68%→98%
- 🎨 [[#四、Obsidian Prism：汉化、思考转译与监控套件]] — 中文界面、思考链翻译、试管监控与双模型额度
- 🛠️ [[#五、agy-powertools：轻量中文界面与额度透视]] — 9 种语言、512k 上下文明细、多账号风险
- 🖼️ [[#六、GravityPort：AI 素材与提示词管理器]] — 自动归集多会话图片/视频并绑定原始 Prompt
- 🖱️ [[#七、Cua Driver：本地 MCP 解锁 Computer Use]] — 零代码接入、无障碍树、全平台
- 🧭 [[#八、组合建议与管理原则]] — 性能底座 + 代码质量 + UI 监控的搭配法
- 📚 [[#九、来源文档]] — 本汇总的合并出处

## 一、插件速览与三种安装方式

原生 Antigravity 客户端存在无中文界面、多文件任务轮次多、额度消耗不透明等痛点。两篇实测文章去重后共推荐 **5 款开源插件**，其中前 3 款被两位作者共同重点推荐：

| 插件名称 | 核心功能 | 推荐作者 | 替代关系 |
|:---|:---|:---|:---|
| **agy-fast** | 本地批处理合并 + 开局轻量快照，提速省 Token | 李扬Talk、大全Prompter | 性能底座，必装 |
| **Ponytail** | 约束 AI 炫技与过度抽象，用最少代码完成任务 | 李扬Talk、大全Prompter | 代码质量底座，必装 |
| **Obsidian Prism** | 全中文汉化 + 思考链实时翻译 + 主题皮肤 + 双模型额度监控 | 李扬Talk、大全Prompter | 可替代同类汉化与监控插件 |
| **agy-powertools** | 9 国语言汉化 + 额度透视 + 上下文明细 + 多账号切换 | 李扬Talk、子昕AI编程 | 与 Obsidian Prism 二选一 |
| **GravityPort** | 自动收集各会话生成的图片/视频并保留提示词（Prompt） | 李扬Talk | 多模态创作者专用 |

**三种安装方式：**

1. **对话指令安装（最省心）**：把插件 GitHub 仓库链接丢进 Antigravity 对话框，发送「帮我读一下仓库说明并安装这个插件」，<span style="color:#2980b9">**Agent 会自动拉取并完成配置**</span>；
2. **CLI 命令行安装（适合常驻插件）**：在终端执行 `agy plugin install <仓库地址>` 即可秒装，以 agy-fast 为例：

   ```bash
   agy plugin install https://github.com/INK-Q/agy-fast
   ```

3. **Releases 安装包覆盖**：部分带客户端 UI 改造的插件（如 Obsidian Prism）可在 GitHub **Releases** 页面下载 Mac 或 Windows 安装包，<span style="color:#e67e22">**一键覆盖安装并重启客户端生效**</span>。

> 💡 新插件装完建议先重启 Antigravity，再进插件设置里逐项开关；<span style="color:#e74c3c">**不要在功能未验证前一次装齐五款**</span>。

## 二、agy-fast：大项目提速与省额度

- **开源地址**：`https://github.com/INK-Q/agy-fast`
- **安装命令**：`agy plugin install https://github.com/INK-Q/agy-fast`

**核心原理**：<span style="color:#2980b9">**开局轻量快照 + 本地批处理合并**</span>——任务启动后 **38 毫秒**内自动注入轻量项目快照，同时把 Agent 原本需要串行跑多轮的零碎操作（搜代码、读文件、改代码）合并为单次本地批处理。解决的痛点是模型等待轮次过多、上下文快速膨胀导致的卡顿与降智。

**官方实测数据**：55 个真实会话、8,446 轮任务，<span style="color:#e67e22">**等待轮次减少 34%（原本 6 轮串行可压缩为 2 轮），Token 额度节省 31%**</span>。

🔥 <span style="color:#e74c3c">**执行大型多文件项目必装，装后提速与降卡顿体感非常明显。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_6.gif]]

*▲ 图1：agy-fast 开启前后多文件任务轮次与运行速度对比。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/大全Prompter/img_2.png]]

*▲ 图2：agy-fast 在多文件任务中的轮次与额度消耗实测统计。*

## 三、Ponytail：专治 AI 写代码爱加戏

- **开源地址**：`https://github.com/DietrichGebert/ponytail`
- **安装命令**：`agy plugin install https://github.com/DietrichGebert/ponytail`
- **常用指令**：`/ponytail-review`，给已有代码瘦身。

**核心定位**：<span style="color:#2980b9">**「最好的代码是你根本没写的代码」**</span>——专治 AI 写代码爱加戏、炫技：避免把 5 行能搞定的小需求写成 500 行，或动不动引入新依赖包、做过度抽象。

**实测效果（Claude Opus 5.5 · 39 项测试）**：

- 📊 <span style="color:#e67e22">**代码行数直接砍掉 53%，输出 Token 少烧 45%，任务耗时缩短 41%**</span>；
- 📊 <span style="color:#e67e22">**高风险逻辑自带测试的比例从 68% 飙升到 98%**</span>。

🔥 <span style="color:#e74c3c">**非常适合作为常驻编码插件，兼顾代码简洁度、执行速度与可测试性。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_7.png]]

*▲ 图3：Ponytail 插件介绍与核心约束理念。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/大全Prompter/img_3.png]]

*▲ 图4：Ponytail 在 39 项编码测试中的代码量、Token 与耗时对比。*

## 四、Obsidian Prism：汉化、思考转译与监控套件

- **开源地址**：`https://github.com/RMvdesi/obsidian-prism`
- **特别说明**：名字带有 Obsidian，但<span style="color:#e67e22">**与 Obsidian 笔记软件无关**</span>，是专门给 Antigravity 客户端做外观与功能增强的套件。

### 四大核心能力

1. **完整简体中文界面汉化与主题皮肤**：内置完整简体中文菜单；提供 **4 套深浅主题**（含 Obsidian 深空、Alabaster 暖岩等配色调与极夜琉纱材质），支持自定义背景；内置**三档场景预设**一键切换（完整光效 / 专注编码 / 静默省电）。
2. **模型「思考过程」实时翻译成中文（最核心亮点）**：<span style="color:#e74c3c">**将模型内部大段英文思考链实时转译为中文**</span>，无需等它烧完几分钟额度才发现方向想歪，发现跑偏可当场暂停打断纠偏；下方保留「原文」按钮方便对照。
3. **蓝光「实体试管」状态栏监控**：展示当前**上下文占用比例**、**每秒吞吐速率**、<span style="color:#e67e22">**高达 88% 以上的缓存命中率**</span>以及**5 小时配额**，输入框旁还有像素小宠物装饰。
4. **本地用量大盘与双模型额度明细**：新会话首页自动生成本地 Token 用量与缓存命中统计大盘；左下角模型面板可秒切 Gemini 4 与 Claude 各档模型，<span style="color:#2980b9">**右侧同步显示 Gemini 与 Claude 各自的周限额、5 小时限额剩余比例及精确重置倒计时**</span>。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/大全Prompter/img_4.jpg]]

*▲ 图5：Obsidian Prism 全中文设置菜单与极光主题外观面板。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/大全Prompter/img_5.jpg]]

*▲ 图6：思考过程实时转译中文与蓝光实体试管监控面板。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/大全Prompter/img_6.jpg]]

*▲ 图7：星空推理等级滑块与 Gemini / Claude 双模型额度重置明细。*

### 安装方式

- 方式 A：把 GitHub 仓库链接发给 Antigravity Agent，让其读取并执行安装脚本；
- 方式 B：进入仓库 **Releases** 页面，下载对应 Mac 或 Windows 安装包一键覆盖安装，重启客户端即可全套生效。

## 五、agy-powertools：轻量中文界面与额度透视

- **开源地址**：`https://github.com/WhiteBr1ck/agy-powertools`
- **配置入口**：安装完成后，点击 Antigravity 左上角 `powertools` 即可进行各项开关与样式配置。

<span style="color:#e67e22">**本条为跨文档去重条目**：`agy-powertools` 同时出现在《Antigravity 必装插件合集》与《买了 Gemini 4 还在单线聊天？》两篇笔记中，以下功能合并两篇口径，只记录一次。</span>

### 5.1 安装与界面汉化

- 第一次装好后需要**重启反重力**，点进插件设置里就能切换语言，**九种语言**（简体中文、繁体中文、English、Français、日本語、한국어、Deutsch、Español、Русский 等）随便挑；
- 支持**对话指令安装**（把仓库交给 Agent 自动安装，推荐）与**命令行安装**两种方式，仓库 README 的「安装与卸载」一节有完整说明。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_1.png|760]]

*▲ 图1（子昕AI编程）：Powertools 设置页——Language 下拉里可选简体中文、繁体中文、English、Français、日本語、한국어、Deutsch、Español、Русский 等九种语言。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_2.png|760]]

*▲ 图2（子昕AI编程）：仓库的「安装与卸载」说明——支持交给 Agent 自动安装（推荐）与命令行安装两种方式。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_1.png]]

*▲ 图8（李扬Talk）：agy-powertools 多语言界面支持。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_4.png]]

*▲ 图9（李扬Talk）：用户消息气泡强化与自定义颜色效果。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_5.png]]

*▲ 图10（李扬Talk）：点击左上角 powertools 进行插件配置。*

### 5.2 额度透视：把黑盒彻底扒光

官方默认只在模型菜单底下给一个简略的用量弹窗，只有几个剩余百分比圆环。<span style="color:#e67e22">**装上 Powertools 之后，点进额度页可以直接看到：周限额 / 5 小时限额进度条、当前周期 Token 总量、折算成官方 API 的美元金额，以及精确到分钟的重置时间。**</span>

从额度页也能把 **Google AI Pro 会员的配额规则**看个透彻：<span style="color:#2980b9">**模型被分成两个独立结算的池子——Gemini 自家模型归一边，Claude Opus 5.5、Sonnet 5.5 等第三方模型归另一边，两边各自独立计算 5 小时限额和周限额。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_3.png|760]]

*▲ 图3（子昕AI编程）：Powertools 额度页与官方原生显示对比——上半部分为 Powertools 的周限额/5 小时限额进度条（含 Token 总量、折算美元与精确刷新时间），下半部分为官方原版的百分比圆环。*

### 5.3 上下文明细与全局看板

- 输入框底栏有两个实时跳动的小圆标，点开左边的百分比圆环即可查看**上下文窗口占用明细**：<span style="color:#e67e22">**当前 512k 窗口被谁吃掉，历史消息、系统提示、内置工具、子智能体、Skills、插件、MCP 工具各占多少全列在上面**</span>，底部还显示缓存复用率（实测示例为 97.2%）；
- 全局概览看板提供请求总数、Token 总量、API 费用折算、用量热力图、模型健康时间线、按模型分布的用量与费用表格。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_4.png|760]]

*▲ 图4（子昕AI编程）：点击底栏圆环查看上下文窗口占用明细——当前 512k 窗口已用 45.2%，其中消息 40.9%、系统提示 0.8%、系统工具 2.0%、子智能体 3.0%、技能 2.5%、插件 1.7%、MCP 工具 0.1%，底部还显示缓存复用率 97.2%。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_5.png|760]]

*▲ 图5（子昕AI编程）：Powertools 全局概览看板——请求总数、Token 总量、API 费用折算、用量热力图、模型健康时间线、按模型分布的用量与费用表格。*

### 5.4 会话级监控与视觉增强

- 每个会话界面直观显示上下文占用、缓存命中率与生成速度；
- **输入框剩余额度光环**：开启后在输入框周围显示光环，随剩余额度变化动态反馈；
- **用户消息强化气泡**：高亮并自定义用户消息气泡颜色，解决黑色模式下长时间使用难定位自己提问的痛点。

### 5.5 多账号切换（有风险，默认关闭）

插件设置里有一个「多账号切换 + 额度耗尽自动切号」开关，**默认关着**。⚠️ <span style="color:#e74c3c">**插件本身提示该功能可能涉及 Google 风控或服务条款风险，官方客户端默认按单账号设计，多账号轮换存在触发风控、限额受限甚至账号封禁的风险，开不开请自行斟酌。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_6.png|760]]

*▲ 图6（子昕AI编程）：插件设置里的「账号与切换」——启用多账号切换开关（默认关闭），下方提示可能涉及 Google 风控或服务条款风险。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_7.png|760]]

*▲ 图7（子昕AI编程）：开启前的风险确认弹窗——官方客户端默认按单账号设计，多账号轮换可能违反服务条款，存在触发风控、限额受限甚至账号封禁的风险。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_8.png|760]]

*▲ 图8（子昕AI编程）：左下角账号弹窗——显示当前账号（子昕 Pro）、Gemini 5 小时限额 49%、Claude/GPT 5 小时限额 100%，以及「添加账号 / 管理全部账号与额度 / 设置」入口。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/img_9.png|760]]

*▲ 图9（子昕AI编程）：账号管理页——按账号列出模型配额、5 小时/周限额与最后使用时间，支持「耗尽自动切号」开关与搜索过滤。*

> [!note] 与 Obsidian Prism 的定位差异
> 李扬Talk 推荐「实用监控选 `agy-powertools`，追求炫酷换肤看 `Obsidian Prism`」；而大全Prompter 实测最新版 `Obsidian Prism` 已整合汉化、思考转译与双模型额度监控，<span style="color:#2980b9">**装了 Obsidian Prism 后可不再单独安装其他汉化/监控插件**</span>。两篇的共识是：**二者只留一个**。

## 六、GravityPort：AI 素材与提示词管理器

- **开源地址**：`https://github.com/fengseekling-coder/gravityport`

**核心能力**：把散落在各个会话中生成的**图片 / 视频**自动归集起来，并保留每条素材对应的原始**提示词（Prompt）**，支持提示词反查；<span style="color:#2980b9">**支持 MCP 挂载，可与其他工具联动**</span>。

**适用场景**：AI 生图 / 视频高频玩家、需要沉淀素材与提示词的多模态创作者。<span style="color:#e67e22">**纯写代码的用户不用装它，避免增加不必要的插件开销。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/李扬Talk/img_9.png]]

*▲ 图11：GravityPort 素材管理界面及提示词反查效果。*

## 七、Cua Driver：本地 MCP 解锁 Computer Use

2026 年 12 月 6 日，Google AI Studio 公开了 **Cua Driver** 的集成指南，直接为 Antigravity 解锁 **Computer Use（电脑操作，让 AI 直接操控桌面软件的能力）**。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-12-06-卧槽！Antigravity用户全体起立！！/img_2.jpg]]

*▲ 图2：正文开篇——Google AI Studio 公开 Cua Driver 集成指南，为 Antigravity 解锁 Computer Use。*

### 四个核心亮点

1. **后台干活**：AI 在后台执行桌面任务，不抢占前台操作；
2. **全平台支持**：不挑操作系统，Windows / Mac 均可；
3. **无障碍树替代截图猜坐标**：用系统无障碍接口识别界面元素，比截图定位更稳；
4. 🛠️ <span style="color:#2980b9">**Antigravity 零代码接入**</span>：把 Cua Driver 配置为本地 **MCP**（Model Context Protocol，模型上下文协议）服务器即可，一行代码都不用写；进阶玩家还可以用 Python 或 TypeScript SDK 搭建自己的自动化工作流。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-12-06-卧槽！Antigravity用户全体起立！！/img_3.jpg]]

*▲ 图3：亮点 2～4——全平台支持、用无障碍树替代截图猜坐标、在 Antigravity 里以 MCP 零代码接入。*

### 怎么装

作者强调安装「极其简单」：<span style="color:#e67e22">**把 Google 的官方集成文档直接丢给 Antigravity，让它自己完成安装和配置。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-12-06-卧槽！Antigravity用户全体起立！！/img_4.jpg]]

*▲ 图4：安装方式——把官方文档交给 Antigravity 自动安装配置；进阶可用 Python / TypeScript SDK 自定义工作流。*

> ⚠️ 原文是纯图片短讯，官方文档链接写成「见评论」且评论未随文保存；**本文无法给出可点击地址**。安装前先让 Antigravity 阅读官方文档并列出**它将要获得哪些权限**（读取屏幕、模拟点击、访问无障碍接口等），确认无误再放行；<span style="color:#e74c3c">**第一次运行建议只派一个简单的桌面任务（如打开记事本输入文字）验证链路。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总/附件/2026-12-06-卧槽！Antigravity用户全体起立！！/img_5.jpg]]

*▲ 图5：文末总结——以前 Antigravity 帮你写代码，现在还能在后台帮你操作电脑。*

## 八、组合建议与管理原则

**推荐组合：**

- **写代码为主**：`agy-fast`（提速省额度）+ `Ponytail`（防代码冗余）+ `Obsidian Prism`（全中文 + 思考链翻译 + 额度监控）；
- **轻量简洁替代**：如果不习惯炫酷皮肤，可将 `Obsidian Prism` 替换为 `agy-powertools`；
- **AI 生图/视频高频玩家**：再额外接入 `GravityPort`，把散落在各会话的图/视频与提示词统一沉淀；
- **需要桌面自动化**：按官方文档接入 `Cua Driver` 这个 MCP 扩展（它不在插件清单里，装之前单独评估权限）。

**管理原则：**

1. <span style="color:#e74c3c">**克制装插件**——避免功能重复的插件同时启用，保持工作台干净稳定；</span>
2. **先验证再常驻**：新插件先在一个小项目里跑通，再设为常驻；
3. **留意版本**：这类社区插件更新频繁，<span style="color:#e67e22">**升级后先看 Releases 说明再覆盖安装**</span>；
4. **视频创作类 Skill 不混进插件清单**：`vibe-motion/skills`、`gbro-collage-broll` 等属于 Skill 形态，统一在 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总]] 里记录。

## 九、来源文档

| 来源文档 | 贡献内容 |
|:---|:---|
| [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）\|Antigravity 必装插件合集（Gemini 4 效率增强）]] | 5 款插件总览、三种安装方式、agy-fast / Ponytail / Obsidian Prism / agy-powertools / GravityPort 的实测数据与组合建议 |
| [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式\|买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式]] | agy-powertools 的额度页、512k 上下文明细、全局看板、多账号切换风险与安装说明 |
| [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！\|卧槽！Antigravity用户全体起立！！]] | Cua Driver 解锁 Computer Use 的四个亮点、MCP 接入方式与安全提醒 |

> [!note] 整理说明
> 本文合并自 Antigravity 目录下三篇笔记的插件相关内容，已做去重：`agy-powertools` 在《必装插件合集》与《买了 Gemini 4 还在单线聊天？》中重复出现，本文合并为第五节一条；`Obsidian Prism` 与 `agy-powertools` 的替代关系在两篇中都已提及，合并为一条“二选一”说明；`agy-fast`、`Ponytail`、`GravityPort`、`Cua Driver` 各记录一次。视频剪辑类 Skill（`vibe-motion/skills`、`gbro-collage-broll`）不属于插件，已归入 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总]]。原始文档保持不动，供查阅完整上下文。**附件归档**：三篇来源笔记的配图已按来源分文件夹复制进本文档同目录的 `附件/`（《必装插件合集》15 张中正文嵌入 11 张，《买了 Gemini 4 还在单线聊天？》18 张中嵌入与插件相关的 9 张，《卧槽！Antigravity用户全体起立！！》5 张中嵌入正文图 2–5、封面图 1 未嵌入）；《买了 Gemini 4 还在单线聊天？》其余 9 张属于 /compact、/learn、/swarm、/run-workflow、/boost、/schedule 与 SSH 等命令类内容，不在本文插件范围内，未在正文嵌入、仍保留在附件文件夹中。
