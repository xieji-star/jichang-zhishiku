---
title: "Claude Code 插件汇总"
type: AI工具清单
date: 2026-12-08
author: 知识库整理
tags:
  - Claude Code
  - 插件
  - Plugin
  - commit-commands
  - content-creator
  - security-guidance
source:
  - "[[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/Claude Code 从 0 到 1 完全使用教程（Obsidian版）]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 入门与 GitHub 协作开发指南/Claude Code 入门与 GitHub 协作开发——完整使用指南（Obsidian版）]]"
  - "[[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/关于MCP调用与子Agent的使用]]"
created: 2026-12-08
updated: 2026-12-08
---

# Claude Code 插件汇总

> [!summary] 概要
> 本文是 **Claude Code 专属插件汇总**，合并自 Claude Code 目录下的《Claude Code 从 0 到 1 完全使用教程》《Claude Code 入门与 GitHub 协作开发指南》《关于 MCP 调用与子 Agent 的使用》三篇笔记中全部与插件有关的内容。核心信息：<span style="color:#e67e22">**插件是打包 Skill、SubAgent、Hook、MCP 的整合性概念**</span>，通过 `/plugin` 界面发现、安装与管理；三篇文档去重后共推荐 **3 款插件**——`commit-commands`（Git 工作流）、`content-creator`（跨平台内容创作）、`security-guidance`（安全提醒钩子）。文末附安装语法、安装范围选择与「插件 ≠ Skill ≠ MCP」的概念区分。

> [!warning] 使用提醒
> - 插件推荐表出自教程原文，<span style="color:#e74c3c">**原文特别注明「内容由 AI 生成，请谨慎参考」**</span>——安装任何第三方插件前请自行核对插件来源与权限。
> - <span style="color:#e67e22">**插件不一定打包全部扩展**：可能只包含一个 Skill，或只包含一个 MCP，装之前先看它到底带了什么。</span>
> - 安装范围尽量选**项目级**而非全局（原文在技能安装部分明确「全局生效不推荐」），<span style="color:#2980b9">**保持每个项目的工作台干净，避免无关插件在所有项目里常驻**</span>。

## 相关笔记

- [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总（跨软件合并版）]] — 三个软件目录的 Skill 条目汇总；与本文的插件清单互为对照
- [[总结好的大纲以及笔记/个人/技能/AI/Codex/Codex 插件汇总|Codex 插件汇总]] — Codex 的内置插件与跨工具插件清单
- [[总结好的大纲以及笔记/个人/技能/AI/Google账号/Antigravity/Antigravity 插件汇总|Antigravity 插件汇总]] — Antigravity 的 5 款开源插件与 MCP 扩展
- [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/Claude Code 从 0 到 1 完全使用教程（Obsidian版）|Claude Code 从 0 到 1 完全使用教程]] — 插件章节与推荐清单的出处
- [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/关于MCP调用与子Agent的使用|关于 MCP 调用与子 Agent 的使用]] — 插件、Skill、MCP 三者关系的详细讲解

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| 官方/三方插件网站 | 原文提到可在「Plugins / Claude Code Plugins」网站查看更多插件 | 原文未给出具体地址 | 原文提及（未给链接） |
| 原文链接 | 三个来源文档均为知识库内笔记，无公众号原文链接 | — | 知识库内文档 |

## 索引

- 🧩 [[#一、插件机制速览]] — 插件是什么、由什么打包而成
- 📋 [[#二、推荐插件清单]] — 三款插件一表对比
- ⚙️ [[#三、安装与管理方式]] — /plugin 界面、安装语法与范围
- 🔍 [[#四、与 Skill、MCP、子 Agent 的区别]] — 别把插件和技能、协议混为一谈
- 📚 [[#五、来源文档]] — 本汇总的合并出处

## 一、插件机制速览

**插件（Plugin）** 的本质，是打包了 **Skill、SubAgent、Hook、MCP** 的整合性概念。

- 管理入口：在 Claude Code 输入 `/plugin`（斜杠插件）即可进入插件管理页面；
- 插件可能只包含一个 Skill，或者只包含一个 MCP，<span style="color:#e67e22">**不一定把所有扩展都打包进去**</span>；
- 在扩展体系中，插件的定位是「高级拓展」的最后一环：<span style="color:#2980b9">**Skills（技能包）→ MCP 扩展 → CLI 工具 → 子 Agent → Hooks → 插件管理**</span>。

## 二、推荐插件清单

三篇文档去重后，共推荐 3 款插件（均出自《Claude Code 从 0 到 1 完全使用教程》的「5.6 插件（Plugin）」章节）：

| 插件名称 | 功能 | 来源 |
|:---|:---|:---|
| **commit-commands** | 简化 Git 工作流程（提交、推送、创建 PR） | 从 0 到 1 教程 |
| **content-creator** | 跨平台内容创作（博客、视频脚本、社交媒体） | 从 0 到 1 教程 |
| **security-guidance** | 安全提醒钩子，提示潜在安全问题（命令注入、XSS 等） | 从 0 到 1 教程 |

📌 原文同时给出提醒：<span style="color:#e74c3c">**「更多插件可在官方/三方插件网站查看：Plugins / Claude Code Plugins（内容由 AI 生成，请谨慎参考）」**</span>。本汇总未收录这三款插件的仓库地址，<span style="color:#2980b9">**需要安装时请在 `/plugin` 市场或官方插件站按名称检索，核对来源后再装**</span>。

## 三、安装与管理方式

**方式一：`/plugin` 交互界面（推荐）**

输入 `/plugin` 进入插件管理页面，支持三项操作：

1. 🔍 **发现新插件**：浏览可用的插件；
2. 📋 **管理已安装的插件**：查看和卸载已安装的插件；
3. ⚙️ **安装插件**：选一下安装范围（项目级 / 全局），确认即可安装。

**方式二：斜杠命令直接装**

《Claude Code 入门与 GitHub 协作开发指南》给出的安装写法（原文口径，用于安装 Skill 类扩展）：

```text
/plugin install 技能名          # 仅在当前项目生效
/plugin install --global 技能名 # 全局生效（不推荐）
```

<span style="color:#e67e22">**重要原则：先少装，用够再加；按项目装，不要全局装；用斜杠命令强制触发，不要等自动识别。**</span>

## 四、与 Skill、MCP、子 Agent 的区别

- **Skill（技能包）**：一个文件夹 + 一份说明文档，写明 AI 做某类活时该走什么顺序；
- **MCP**：Model Context Protocol，模型上下文协议，用于给 AI 挂载外部工具与数据源；
- **插件**：把上述能力打包在一起的「集装箱」——<span style="color:#2980b9">**装一个插件，可能一次得到 Skill + MCP + Hook，也可能只有其中一样**</span>；
- 三篇文档的共识：<span style="color:#e74c3c">**插件解决的是「一次装好一整套扩展」，而不是替代 MCP 或 Skill 本身**</span>。

## 五、来源文档

| 来源文档 | 贡献内容 |
|:---|:---|
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/Claude Code 从 0 到 1 完全使用教程（Obsidian版）\|Claude Code 从 0 到 1 完全使用教程]] | 插件机制定义、`/plugin` 管理界面、3 款插件推荐清单 |
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code 入门与 GitHub 协作开发指南/Claude Code 入门与 GitHub 协作开发——完整使用指南（Obsidian版）\|Claude Code 入门与 GitHub 协作开发指南]] | `/plugin install` 安装语法、安装范围与「先少装」原则 |
| [[总结好的大纲以及笔记/个人/技能/AI/Claude Code/Claude Code从0~1的入门/关于MCP调用与子Agent的使用\|关于 MCP 调用与子 Agent 的使用]] | 插件 = Skill + CLI + MCP 的打包概念、插件可能只含单一扩展的说明 |

> [!note] 整理说明
> 本文合并自 Claude Code 目录下三篇笔记的插件相关内容，已做去重：三篇文档中重复出现的「插件 = 打包 Skill/SubAgent/Hook/MCP」定义合并为一条；`commit-commands`、`content-creator`、`security-guidance` 三款插件各只记录一次。原始文档保持不动，供查阅完整上下文。同属 Claude Code 的 Skill 条目（Superpowers、Skill-Creator、Find-Skill 等）已统一收录进 [[总结好的大纲以及笔记/个人/技能/AI/概念/SKILL的定义以及使用/AI Skill 汇总|AI Skill 汇总]]，本文不重复记录。**附件归档**：三篇来源笔记原文均无配图，已按保存规则在本文档同目录创建空的 `附件/` 文件夹备用。
