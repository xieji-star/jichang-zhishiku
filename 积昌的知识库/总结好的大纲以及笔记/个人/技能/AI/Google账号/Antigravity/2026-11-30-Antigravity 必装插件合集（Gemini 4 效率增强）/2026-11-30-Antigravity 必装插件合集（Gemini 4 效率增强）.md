---
title: "Antigravity 必装插件合集（Gemini 4 效率增强）"
type: 其他
date: 2026-11-30
author:
  - 李扬Talk
  - 大全Prompter
tags:
  - Antigravity
  - Gemini4
  - 插件推荐
  - AI编程
  - 效率工具
  - MCP
source:
  - "[[资料库/微信公众号文章/李扬Talk/2026-11-27 - 爽爽的用Gemini4，必须要装的5个Antigravity插件]]"
  - "[[资料库/微信公众号文章/大全Prompter/2026-11-30 - Gemini 4 给我用爽了，必装的 3 个 Antigravity 插件！]]"
url:
  - "https://mp.weixin.qq.com/s/okR-0u4eXaJ_Khwgv3B7-A"
  - "https://mp.weixin.qq.com/s/nxf-jU6922lp8dYJLgbIYw"
created: 2026-12-02
updated: 2026-12-02
---

# Antigravity 必装插件合集（Gemini 4 效率增强）

> [!summary] 概要
> 本文合并整理自微信公众号「李扬Talk」（2026-11-27）与「大全Prompter」（2026-11-30）的两篇实测文章，系统梳理了提升 Google **Antigravity**（搭配 Gemini 4 使用的 AI Agent 客户端）开发与创作体验的 **5 款核心开源插件**：提速省额度的 **agy-fast**、精简代码的 **Ponytail**、全能汉化/思考转译/监控套件 **Obsidian Prism（黑曜棱镜）**、轻量中文增强 **agy-powertools**，以及多模态素材管理器 **GravityPort**。文末附安装方式对比与按需组合建议。

> [!warning] 使用提醒
> - **插件虽好，够用就好**：同类 UI/监控插件（如 `Obsidian Prism` 与 `agy-powertools`）功能高度重叠，二选一即可，避免冲突或额外开销。
> - **开源代码安全检查**：安装第三方插件前建议先阅读仓库 README 确认依赖与权限；文中实测数据为原作者 2026 年 11 月底测试快照，以仓库最新说明为准。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1|超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1]] — 同为 Antigravity + Gemini 4 实战体系，重点讲自动化视频剪辑与 CLI 工作流
- [[Token的计费方式以及如何更好的省Token|Token 的计费方式以及如何更好的省 Token]] — `agy-fast`、`Ponytail` 与缓存命中率监控背后的 Token 节省原理可在此深入理解
- [[自动维护知识库/wiki/AI与技术工具/子Agent与MCP配置|子 Agent 与 MCP 配置]] — `GravityPort` 等插件通过 MCP 挂载到 Agent，相关配置机制可在此速查
- [[自动维护知识库/wiki/AI与技术工具/SKILL技能包|SKILL 技能包]] — 了解 Agent 生态中插件与 Skill 的协同方式
- [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]] — Agent、Token、上下文窗口、Prompt 等基础概念速查

## 相关链接

| 插件 / 来源 | 核心定位 | 链接 | 来源 |
|:---|:---|:---|:---|
| **agy-fast** | 批处理提速 + 项目快照，减少等待轮次与 Token 消耗 | [GitHub](https://github.com/INK-Q/agy-fast) | 两篇均推荐 |
| **Ponytail** | 抑制 AI 过度工程化，大幅精简代码行数与耗时 | [GitHub](https://github.com/DietrichGebert/ponytail) | 两篇均推荐 |
| **Obsidian Prism** | 完整中文汉化 + 思考链实时翻译 + 主题与双模型额度监控 | [GitHub](https://github.com/RMvdesi/obsidian-prism) | 两篇均推荐 |
| **agy-powertools** | 9 国语言界面汉化 + 额度光环 + 用户消息强化气泡 | [GitHub](https://github.com/WhiteBr1ck/agy-powertools) | 李扬Talk |
| **GravityPort** | AI 生成图片/视频自动归集 + 提示词反查（支持 MCP） | [GitHub](https://github.com/fengseekling-coder/gravityport) | 李扬Talk |
| 原文 1（李扬Talk） | 《爽爽的用Gemini4，必须要装的5个Antigravity插件》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/okR-0u4eXaJ_Khwgv3B7-A) | 2026-11-27 |
| 原文 2（大全Prompter） | 《Gemini 4 给我用爽了，必装的 3 个 Antigravity 插件！》 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/nxf-jU6922lp8dYJLgbIYw) | 2026-11-30 |

## 索引

- 📋 [[#一、5 款插件总览与通用安装方法]] — 一屏看清 5 款插件定位与三种常见安装方式
- ⚡ [[#二、agy-fast：大项目提速与省额度神器]] — 本地批处理 + 轻量快照，实测轮次 -34%、Token -31%
- ✂️ [[#三、Ponytail：专治 AI 写代码爱加戏]] — 精简冗余代码，实测代码行数 -53%、测试覆盖率飙升
- 🎨 [[#四、Obsidian Prism（黑曜棱镜）：全能汉化、思考转译与监控套件]] — 简体中文界面 + 思考过程实时翻译 + 实体试管额度监控
- 🛠️ [[#五、agy-powertools：轻量级中文界面与视觉增强]] — 9 种语言支持 + 输入框额度光环 + 用户气泡强化
- 🖼️ [[#六、GravityPort：跨工具 AI 素材与提示词管理器]] — 自动归集多会话图片/视频并绑定原始 Prompt
- 🧭 [[#七、怎么选、怎么配：实用组合建议]] — 按使用场景给出推荐搭配与避坑提醒

## 一、5 款插件总览与通用安装方法

原生 Antigravity 客户端存在无中文界面、多文件任务轮次多、额度消耗不透明等痛点。两篇实测共推荐了 **5 款开源插件**，其中前 3 款被两位作者**共同重点推荐**：

| 插件名称 | 核心功能 | 推荐作者 | 替代关系 |
|:---|:---|:---|:---|
| **agy-fast** | 本地批处理合并 + 开局轻量快照，提速省 Token | 李扬Talk、大全Prompter | 性能底座，必装 |
| **Ponytail** | 约束 AI 炫技与过度抽象，用最少代码完成任务 | 李扬Talk、大全Prompter | 代码质量底座，必装 |
| **Obsidian Prism** | 全中文汉化 + 思考链实时翻译 + 主题皮肤 + 双模型额度监控 | 李扬Talk、大全Prompter | 可替代同类汉化与监控插件 |
| **agy-powertools** | 9 国语言汉化 + 会话状态监控 + 额度光环 + 用户气泡强化 | 李扬Talk | 与 Obsidian Prism 二选一 |
| **GravityPort** | 自动收集各会话生成的图片/视频并保留提示词（Prompt） | 李扬Talk | 多模态创作者专用 |

### 通用安装方法（三种途径）

1. **对话指令安装（最省心）**：直接把插件的 GitHub 仓库链接丢进 Antigravity 对话框，发送指令「帮我读一下仓库说明并安装这个插件」，**Agent**（能自主调用工具执行任务的 AI 代理，概念详见 [[自动维护知识库/wiki/AI与技术工具/AI概念速查|AI 概念速查]]）会自动拉取并完成配置。
2. **CLI 命令行安装（适合常驻插件）**：在终端执行以下命令即可秒装常驻（以 `agy-fast` 为例）：
   ```bash
   agy plugin install https://github.com/INK-Q/agy-fast
   ```
3. **Releases 安装包覆盖**：部分带客户端 UI 改造的插件（如 `Obsidian Prism`）支持在 GitHub **Releases**（仓库发布页，提供编译好的安装包）下载 Mac 或 Windows 双语安装包，一键覆盖安装并重启客户端生效。

---

## 二、agy-fast：大项目提速与省额度神器

- **开源地址**：`https://github.com/INK-Q/agy-fast`
- **安装命令**：`agy plugin install https://github.com/INK-Q/agy-fast`

### 核心原理

- 💡 **<span style="color:#2980b9">开局轻量快照 + 本地批处理合并</span>**：在任务启动后 **38 毫秒**内自动注入轻量项目快照，同时把 Agent 原本需要串行跑多轮的零碎操作（搜代码、读文件、改代码）合并为单次本地批处理。
- **解决痛点**：显著降低模型等待轮次，防止 **上下文**（Context，AI 在当前对话中记住的文本总量）快速膨胀导致的卡顿与降智。

### 官方实测数据

- 📊 **<span style="color:#e67e22">55 个真实会话、8,446 轮任务实测：等待轮次减少 34%（原本 6 轮串行可压缩为 2 轮），Token 额度节省 31%</span>**（Token 是大模型按文本量计费与计量上下文的基本单位，省 Token 技巧见 [[Token的计费方式以及如何更好的省Token|Token 的计费方式以及如何更好的省 Token]]）。
- 🔥 **<span style="color:#e74c3c">执行大型多文件项目必装，装后提速与降卡顿体感非常明显</span>**。

![[img_6.gif]]
*▲ 图1：agy-fast 开启前后多文件任务轮次与运行速度对比。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/大全Prompter/img_2.png]]
*▲ 图2：agy-fast 在多文件任务中的轮次与额度消耗实测统计。*

---

## 三、Ponytail：专治 AI 写代码爱加戏

- **开源地址**：`https://github.com/DietrichGebert/ponytail`
- **安装命令**：`agy plugin install https://github.com/DietrichGebert/ponytail`
- **常用指令**：平时可发送 `/ponytail-review` 给已有代码瘦身。

### 核心定位

- 💡 **<span style="color:#2980b9">核心理念：「最好的代码是你根本没写的代码」（重剑无锋）</span>**。
- **解决痛点**：专治 AI 写代码爱加戏、炫技——避免把 5 行能搞定的小需求写成 500 行，或者动不动引入新依赖包、做过度抽象。

### 实测效果（Claude Opus 5.5 · 39 项测试）

- 📊 **<span style="color:#e67e22">代码行数直接砍掉 53%，输出 Token 少烧 45%，任务耗时缩短 41%</span>**。
- 📊 **<span style="color:#e67e22">高风险逻辑自带测试的比例从 68% 飙升到 98%</span>**。
- 🔥 **<span style="color:#e74c3c">非常适合作为常驻编码插件，兼顾代码简洁度、执行速度与可测试性</span>**。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/李扬Talk/img_7.png]]
*▲ 图3：Ponytail 插件介绍与核心约束理念。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/大全Prompter/img_3.png]]
*▲ 图4：Ponytail 在 39 项编码测试中的代码量、Token 与耗时对比。*

---

## 四、Obsidian Prism（黑曜棱镜）：全能汉化、思考转译与监控套件

- **开源地址**：`https://github.com/RMvdesi/obsidian-prism`
- **演示视频**：[点击播放演示视频](https://mp.weixin.qq.com/mp/readtemplate?t=pages/video_player_tmpl&action=mpvideo&auto=0&vid=wxv_4801517034176249857)（来自李扬Talk原文）
- **特别说明**：名字带有 Obsidian，但**与 Obsidian 笔记软件无关**，是专门给 Antigravity 客户端做外观与功能增强的套件。

### 四大核心能力

1. **完整简体中文界面汉化与主题皮肤**
   - 内置完整的简体中文菜单，打开客户端「设置 → 外观」即可看到全中文配置项。
   - 提供 **4 套深浅主题**（含 Obsidian 深空、Alabaster 暖岩等精调配色与极夜琉纱材质），支持自定义背景。
   - 内置**三档场景预设**一键切换：完整光效、专注编码、静默省电。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/大全Prompter/img_4.jpg]]
*▲ 图5：Obsidian Prism 全中文设置菜单与极光主题外观面板。*

2. **模型「思考过程」实时翻译成中文（最核心亮点）**
   - 🔥 **<span style="color:#e74c3c">将模型内部大段英文思考链实时转译为中文</span>**：无需等它烧完几分钟额度才发现方向想歪，边思考边扫一眼即可在发现跑偏时**当场暂停打断纠偏**。
   - 下方保留「原文」按钮，方便随时切回英文对照。

3. **蓝光「实体试管」状态栏监控**
   - 状态栏弹出蓝光实体试管，直观展示当前**上下文占用比例**、**每秒吞吐速率**、📊 **<span style="color:#e67e22">高达 88% 以上的缓存命中率</span>**（命中缓存可大幅减少重复输入 Token 的计费与等待）以及 **5 小时配额**，输入框旁还带有像素小宠物装饰。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/大全Prompter/img_5.jpg]]
*▲ 图6：思考过程实时转译中文与蓝光实体试管监控面板。*

4. **本地用量大盘与双模型额度明细**
   - 新会话首页自动生成本地 Token 用量与缓存命中统计大盘。
   - 左下角模型面板可秒切 Gemini 4 与 Claude 各档模型，下方配**星空流光滑块**直观调节「推理等级」，右侧同步显示 Gemini 与 Claude 各自的**周限额、5 小时限额剩余比例及精确重置倒计时**，告别盲猜额度。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/大全Prompter/img_6.jpg]]
*▲ 图7：星空推理等级滑块与 Gemini / Claude 双模型额度重置明细。*

### 安装方式

- 方式 A：把 GitHub 仓库链接发给 Antigravity Agent，让其读取并执行安装脚本。
- 方式 B：进入仓库 Releases 页面，下载对应 Mac 或 Windows 双语安装包一键覆盖安装，重启客户端即可全套生效。

---

## 五、agy-powertools：轻量级中文界面与视觉增强

- **开源地址**：`https://github.com/WhiteBr1ck/agy-powertools`
- **配置入口**：安装完成后，点击 Antigravity 左上角 `powertools` 即可进行各项开关与样式配置。

### 核心功能

- **多语言界面汉化**：支持包含简体中文、繁体中文在内的 **9 种语言**，解决原生客户端纯英文门槛。
- **会话级关键指标监控**：在每个会话界面直观显示上下文占用、缓存命中率与生成速度。
- **输入框剩余额度光环**：开启后会在输入框周围显示光环，随剩余额度变化动态反馈。
- **用户消息强化气泡**：高亮并自定义用户消息气泡颜色，解决黑色模式下长时间使用难定位自己提问的痛点。

> [!note] 与 Obsidian Prism 的定位差异
> 李扬Talk 推荐「实用监控选 `agy-powertools`，追求炫酷换肤看 `Obsidian Prism`」；而大全Prompter 实测最新版 `Obsidian Prism` 已整合汉化、思考转译与双模型额度监控，**装了 Obsidian Prism 后可不再单独安装其他汉化/监控插件**。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/李扬Talk/img_1.png]]
*▲ 图8：agy-powertools 多语言界面支持。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/李扬Talk/img_4.png]]
*▲ 图9：用户消息气泡强化与自定义颜色效果。*

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/李扬Talk/img_5.png]]
*▲ 图10：点击左上角 powertools 进行插件配置。*

---

## 六、GravityPort：跨工具 AI 素材与提示词管理器

- **开源地址**：`https://github.com/fengseekling-coder/gravityport`

### 核心功能与适用场景

- **自动归集散落素材**：自动收集并整理在 AI 工具各个会话中生成的图片和视频，避免找素材时翻遍历史会话。
- **Prompt 原文反查**：选中任意一张图片后，可直接查看当初生成该图片时的**提示词**（Prompt），彻底告别「图还在但 Prompt 找不到了」的尴尬。
- **多工具兼容 + MCP 接入**：不仅支持 Antigravity，还支持 **Codex** 和 **Claude Code**（详见 [[自动维护知识库/wiki/AI与技术工具/Claude Code|Claude Code]]）。安装后需配置一下 **MCP**（Model Context Protocol，模型上下文协议，用于给 AI 挂载外部工具与数据源，配置方法见 [[自动维护知识库/wiki/AI与技术工具/子Agent与MCP配置|子 Agent 与 MCP 配置]]），直接让 Agent 帮你连接即可。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/附件/李扬Talk/img_9.png]]
*▲ 图11：GravityPort 素材管理界面及提示词反查效果。*

---

## 七、怎么选、怎么配：实用组合建议

- 🔥 **<span style="color:#e74c3c">极简高性价比三件套（推荐大多数人直接抄作业）</span>**：
  - `agy-fast`（提速省额度）+ `Ponytail`（防代码冗余）+ `Obsidian Prism`（全中文 + 思考链翻译 + 额度监控）。
- **轻量简洁替代方案**：如果不习惯炫酷皮肤，可将 `Obsidian Prism` 替换为 `agy-powertools`。
- **AI 生图/视频高频玩家加装**：额外接入 `GravityPort`，把散落在各会话的图/视频与提示词统一沉淀下来（如果你还会用 Antigravity 做自动化剪辑，可继续看 [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1|超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1]]）。
- ⚠️ **<span style="color:#e74c3c">克制装插件：避免功能重复的插件同时启用，保持工作台干净稳定</span>**。
