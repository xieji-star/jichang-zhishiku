---
title: "卧槽！Antigravity用户全体起立！！"
type: AI工具资讯
date: 2026-12-06
author: Prompt神棍
tags:
  - Antigravity
  - Cua Driver
  - Computer Use
  - MCP
  - Google AI Studio
  - Gemini 4
source: "[[微信公众号文章/Prompt神棍/2026-12-06 - 卧槽！Antigravity用户全体起立！！]]"
url: "https://mp.weixin.qq.com/s/MBTWGpaWp0AQfXWaHhsmnA"
created: 2026-12-08
updated: 2026-12-08
---

# 卧槽！Antigravity用户全体起立！！

> [!summary] 概要
> 本文整理自微信公众号「Prompt神棍」2026-12-06 的图片短讯。Google AI Studio 公开了 **Cua Driver** 的集成指南，直接为 Antigravity 解锁 **Computer Use（电脑操作）** 能力：AI 可以在后台操作桌面软件、不抢鼠标；支持 macOS / Windows / Linux 三大系统与原生应用、Electron 软件、浏览器；通过读取系统无障碍树精准识别按钮、输入框、菜单；在 Antigravity 里把 Cua Driver 配置为本地 MCP 服务器即可**零代码接入**，进阶玩家还能用 Python / TypeScript SDK 搭自定义自动化工作流。

> [!warning] 使用提醒
> - 原文是**纯图片短讯**，正文没有文字说明；官方集成指南的地址原文写的是「见评论」，评论并未随文章一起保存，本文只能还原图片中出现的信息。
> - 截图中的功能描述均为作者转述，<span style="color:#e74c3c">**安装前请以 Google AI Studio 官方文档为准**</span>；兼容性、权限要求与安装步骤可能随版本变化。
> - 让 AI 在后台操作真实桌面存在风险：<span style="color:#e74c3c">**建议先在测试环境或备用机试用**</span>，敏感账号、支付页面不要交给它操作。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）/2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）|2026-11-30-Antigravity 必装插件合集（Gemini 4 效率增强）]] — 先把 Antigravity 本体与常用插件配齐，再考虑接入 Cua Driver 的桌面控制
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1/2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1|2026-11-30-超详细｜Antigravity + Gemini 4 自动化剪辑教程 0-1]] — Antigravity + Gemini 4 的实操流程，可对照理解「让 AI 接管软件操作」的玩法
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式/2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式|2026-11-29-买了 Gemini 4 还在单线聊天？教你打开谷歌反重力的额度透视和蜂群模式]] — 同属 Antigravity 进阶能力：额度透视与 `/swarm` 蜂群多 Agent 并行
- [[总结好的大纲以及笔记/个人/技能/AI/其他/2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍/2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍|2026-12-08-分享一个我最近玩上瘾的Prompt，一句话把一切优化100倍]] — 文中同样以 Antigravity 与 `/swarm` 多 Agent 协作作为主力工作流

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| Cua Driver | Google AI Studio 公开的电脑操作驱动，让 Antigravity 以本地 MCP 方式获得 Computer Use 能力 | 原文未给出（写的是「见评论」，评论未随文保存） | 图片转述（未确认） |
| 原文链接 | 微信公众号「Prompt神棍」原文 | [mp.weixin.qq.com](https://mp.weixin.qq.com/s/MBTWGpaWp0AQfXWaHhsmnA) | 原文给出 |

## 索引

- 📣 [[#一、发生了什么]] — Google 把 Computer Use 直接送进 Antigravity
- 🖱️ [[#二、四个核心亮点]] — 后台干活、全平台、无障碍树、零代码 MCP
- 🔧 [[#三、怎么装：把官方文档丢给 Antigravity]] — 原文给出的安装方式
- ⚠️ [[#四、注意事项与判断]] — 图片短讯的局限与安全风险

## 一、发生了什么

2026 年 12 月 6 日，Google AI Studio 公开了 **Cua Driver** 的集成指南，直接为 Antigravity 解锁 **Computer Use（电脑操作，让 AI 直接操控桌面软件的能力）**。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/附件/img_1.jpg|760]]
*▲ 图1：文章封面——「卧槽！Antigravity用户全体起立！！」。*

作者的感受是「再也不用羡慕隔壁 Codex 了」：<span style="color:#2980b9">**此前社区一直在问 Antigravity 什么时候才能拥有 Codex 那样控制电脑桌面的能力，这次 Google 直接把官方集成指南端上来了。**</span>

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/附件/img_2.jpg|760]]
*▲ 图2：正文开篇——Google AI Studio 公开 Cua Driver 集成指南，为 Antigravity 解锁 Computer Use。*

## 二、四个核心亮点

1. 🔥 **<span style="color:#e74c3c">后台干活，不抢鼠标</span>**：AI 在后台操作桌面软件，你在前台照常办公、写代码、刷推，互不打扰。
2. 💡 **<span style="color:#2980b9">三大操作系统全部支持</span>**：macOS、Windows、Linux 通吃；原生桌面 App、Electron 软件、浏览器都能操作。
3. 📌 **告别截图猜坐标**：通过读取系统原生**无障碍树**（系统向辅助功能暴露的界面控件结构），直接识别按钮、输入框、菜单等 UI 控件，再结合截图实现更精准的操作。
4. 🛠️ **<span style="color:#2980b9">Antigravity 零代码接入</span>**：把 Cua Driver 配置为本地 **MCP**（Model Context Protocol，模型上下文协议，让 AI 调用外部工具的开放协议）服务器即可，一行代码都不用写；进阶玩家还可以用 Python 或 TypeScript SDK 搭建自己的自动化工作流。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/附件/img_3.jpg|760]]
*▲ 图3：亮点 2～4——全平台支持、用无障碍树替代截图猜坐标、在 Antigravity 里以 MCP 零代码接入。*

## 三、怎么装：把官方文档丢给 Antigravity

作者强调安装「极其简单」：<span style="color:#e67e22">**把 Google 的官方集成文档直接丢给 Antigravity，让它自己完成安装和配置**</span>。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/附件/img_4.jpg|760]]
*▲ 图4：安装方式——把官方文档交给 Antigravity 自动安装配置；进阶可用 Python / TypeScript SDK 自定义工作流。*

> [!tip] 实操建议
> 安装前先让 Antigravity 阅读官方文档并列出**它将要获得哪些权限**（读取屏幕、模拟点击、访问无障碍接口等），确认无误再放行；第一次运行建议只派一个简单的桌面任务（如打开记事本输入文字）验证链路。

![[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/2026-12-06-卧槽！Antigravity用户全体起立！！/附件/img_5.jpg|760]]
*▲ 图5：文末总结——以前 Antigravity 帮你写代码，现在还能在后台帮你操作电脑。*

## 四、注意事项与判断

1. 🔥 **<span style="color:#e74c3c">原文信息量有限</span>**：这是一篇纯图片短讯，官方文档链接没有随文保存，具体安装参数、支持版本、收费方式都需回到 Google AI Studio 官方文档核实。
2. ⚠️ **<span style="color:#e74c3c">后台桌面控制是高风险能力</span>**：它能看到屏幕、能模拟键鼠；务必限制可用范围，别让它接触密码管理器、网银与企业后台。
3. 💡 **<span style="color:#2980b9">它补上了 Antigravity 的最后一块拼图</span>**：从「写代码」扩展到「操作电脑」，与 Codex 的桌面控制能力正面竞争；对需要批量处理桌面软件的用户价值最大。
4. 📌 **关注配套生态**：Cua Driver 走 MCP 路线，意味着同样的能力也可能被其他支持 MCP 的 Agent 客户端复用，值得持续跟踪。

> [!note] 原文出处
> 微信公众号「Prompt神棍」《卧槽！Antigravity用户全体起立！！》，2026-12-06。原文为图片形式（共 5 张），本笔记按图片内容整理，产品名称（Antigravity、Cua Driver、Codex 等）与功能描述均为原文口径，请以实际使用与官方文档为准。
