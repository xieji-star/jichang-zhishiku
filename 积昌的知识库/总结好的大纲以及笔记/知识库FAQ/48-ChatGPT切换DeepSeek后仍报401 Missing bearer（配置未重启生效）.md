---
title: "ChatGPT切换DeepSeek后仍报401 Missing bearer（配置未重启生效）"
type: 知识库 FAQ / 报错修复
date: 2026-12-15
created: 2026-12-15
updated: 2026-12-15
tags:
  - 报错修复
  - Codex
  - DeepSeek
  - 401
  - 配置切换
  - 应用重启
source: "ChatGPT 桌面端截图与报错原文 + ~/.codex/config.toml（13:27 应用回写后版本）+ %LOCALAPPDATA%\\Packages\\OpenAI.Codex_2p2nqsd0c76g0\\…\\Codex\\Logs 日志 + codex exec 两轮实测（最小 CODEX_HOME 与真实配置）+ .codex-global-state.sqlite 设置库"
---

# 48-ChatGPT切换DeepSeek后仍报401 Missing bearer（配置未重启生效）

> [!summary] 📊 报错统计速览（截至 2026-12-15）
> ① 总事件数：**<span style="color:#e74c3c">原始事件 1 次 + 复发 0 次</span>**
> ② 根因拆分：
>
> | 根因 | 台账累计 | 主要发生地 |
> |---|---|---|
> | 应用切换自定义模型提供商后未重启，运行时仍走默认 OpenAI 渠道（401 Missing bearer / 重连循环） | 1（F43） | ChatGPT 桌面端（MSIX 包 `OpenAI.Codex`）/ 本地 Codex 运行时 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!summary] 概要
> 2026-12-15 13:18 启动的 ChatGPT 桌面端（Codex，MSIX 26.1212.2500.0）；13:21 用户通过 cc-switch 把 `~/.codex/config.toml` 切到 DeepSeek（model=`deepseek-flash`、provider=`custom`、base_url=`https://api.deepseek.com`、wire_api=`responses`、内置 bearer）。由于**运行中的 app-server 只在启动时读取配置**，界面仍用默认 OpenAI 渠道；又因 `~/.codex/auth.json` 不存在（未登录），请求 `wss://api.openai.com/v1/responses` 报 <span style="color:#e74c3c">**401 Unauthorized：Missing bearer or basic authentication in header**</span>，并触发「正在重新连接 5/5」重连循环。修复＝**完整退出并重启 ChatGPT**（13:27），使 DeepSeek 提供商生效；随后用同版本 codex 运行时以「最小 CODEX_HOME」与「真实 `~/.codex` 配置」两轮 `codex exec` 实测，均经 `api.deepseek.com` 正常返回（`turn.completed`，回复 "OK"，12.8 s）；应用设置库显示 composer 已选用 **deepseek-flash**，重启后日志无 401。

## 相关笔记

- [[47-ChatGPT更新被运行中打包服务阻塞（MSIX 0x80073D02）]] — 同日 ChatGPT MSIX 更新档案（26.1209.5187.0 → 26.1212.2500.0），本次报错就发生在新版本运行环境里
- [[04-Codex桌面端反复重新连接（公司环境）]] — 另一种「反复重新连接」症状，但根因是网络/DNS/出口风控（N1 类）；对照：先分辨是**网络问题**还是**认证/配置问题**（看报错 URL 是 api.openai.com 还是域名解析/连接超时）
- [[23-cc-switch中转DeepSeek内容风控拦截（Content-Exists-Risk与Usage-Policy）]] — 同为 cc-switch / DeepSeek 链路问题（内容风控 400）；对照：DeepSeek 链路两类常见故障——「风控 400」与「本地配置未生效 401」
- [[37-WebSearch火山方舟403与WebFetch域名验证失败的联网调研替代方案]] — 另一类「鉴权失败（403/401）」的外网访问案例，可对照排查顺序：先看报错里的服务端点归属哪一家
- [[00-报错统计台账]] — 本类报错（F43）的统计来源

## 索引

- 🧩 [[#报错概况]] — 截图文案与报错原文
- 🔍 [[#🧩 根本原因（三层诊断）]] — 配置未热加载 + 未登录默认渠道
- 📊 [[#📊 诊断数据]] — 时间线、配置、日志与实测
- 🛠️ [[#🛠️ 修复过程]] — 重启生效 + 两轮 CLI 验证
- ⚙️ [[#⚙️ 技术栈]] — Codex 桌面端、custom provider、wire_api
- ⚠️ [[#⚠️ 遇到的问题（踩坑）]] — stdin 卡死、假「卡死」、catalog 警告等
- ✅ [[#✅ 验证结果]] — 前后对照
- 📌 [[#📌 使用建议与遗留事项]] — 以后怎么切模型、如何终验

## 报错概况

用户在 ChatGPT 桌面端（Codex）里把模型切到 DeepSeek 后，界面顶部出现「正在重新连接 5/5」横幅，附错误：

```text
unexpected status 401 Unauthorized: Missing bearer or basic authentication in header,
url: wss://api.openai.com/v1/responses,
cf-ray: a6a304000f17eb1e-SJC,
request id: req_23f76e366e4040b6ba0739609101f70e
```

用户另粘贴一处同源变体（`url: https://api.openai.com/v1/responses`）——同一「缺 bearer」问题，<span style="color:#e67e22">传输从 wss 退到 https 仍会同样失败</span>。

## 🧩 根本原因（三层诊断）

- **文件层：不适用**——`~/.codex/config.toml` 语法有效、DeepSeek 密钥有效（`GET https://api.deepseek.com/v1/models` → HTTP 200，`deepseek-flash` 在列）；同版本运行时用该配置可直接跑通（见「修复过程」实测）。
- **环境层（主因）：运行中的 app-server 只在启动时读取配置，改配置后未重启**——应用 13:18:28 启动时 `config.toml` 还是旧配置（无 custom provider），13:21:30 才被 cc-switch 改为 DeepSeek 路由，<span style="color:#e74c3c">**已运行的本地 Codex 运行时仍在用默认 OpenAI 提供商**</span>，把模型请求发往 `wss://api.openai.com/v1/responses`；同时 `~/.codex/auth.json` 不存在（signed-out，仅剩 62 B 的旧备份），默认渠道拿不到 bearer → **401 Missing bearer**，重试 5 次形成「正在重新连接 5/5」。
- **触发层：** 应用常驻托盘、共 11 个进程，「只关窗口」不会重启 app-server；改完配置必须**完整退出再启动**才能加载新提供商。

## 📊 诊断数据

| 检查项 | 实测结果 | 判定 |
|---|---|---|
| 应用版本 | 26.1212.2500.0（11 个 `ChatGPT.exe`，13:27 重启后） | <span style="color:#2980b9">信息项</span> |
| config.toml 关键项 | `model="deepseek-flash"`；`model_provider="custom"`；`base_url="https://api.deepseek.com"`；`wire_api="responses"`；`requires_openai_auth=false`；`experimental_bearer_token=<已打码>` | <span style="color:#27ae60">配置就绪</span> |
| 配置 mtime vs 应用启动 | 13:21:30 vs 13:18:28 | <span style="color:#e74c3c">配置晚于启动（未生效）</span> |
| `~/.codex/auth.json` | 缺失；仅 `auth.json.backup`（62 B，含一个旧 OpenAI API Key，已打码） | <span style="color:#e74c3c">无 OpenAI 凭据</span> |
| DeepSeek 密钥有效性 | `GET https://api.deepseek.com/v1/models` → HTTP 200（含 `deepseek-flash`） | <span style="color:#27ae60">有效</span> |
| 最小 CODEX_HOME 实测 | `turn.completed`，`agent_message="OK"`（13:38:53） | <span style="color:#27ae60">路由可行</span> |
| 真实 `~/.codex` 实测 | `turn.completed`（12.8 s，input 18,186 tokens） | <span style="color:#27ae60">路由可行</span> |
| 应用设置库 | `electron-owner-atoms:signed-out` 作用域 composer 最近模型 = `deepseek-flash` | <span style="color:#27ae60">已选用</span> |
| 重启后应用日志 | 13:27–13:42 无 `401/unauthorized/api.openai.com` 模型请求 | <span style="color:#27ae60">无 401</span> |
| 代理活动连接 | 仅 `ab.chatgpt.com`、`chatgpt.com`、`persistent.oaistatic.com` 等 UI/遥测域名；无 `api.openai.com` 模型连接 | <span style="color:#27ae60">正常</span> |
| 云端功能告警（重启后） | `remote-connections/gate-bridge sync_failed`「Sign in to ChatGPT…」+「Workspace routing is unavailable」（每 2.5–10 分钟一次） | <span style="color:#e67e22">未登录的功能性警告（噪音级）</span> |

## 🛠️ 修复过程

1. **复核配置与凭据**：确认 `config.toml` 的 DeepSeek 块完整、密钥有效；确认 `auth.json` 缺失（默认渠道无 bearer，正是 401 的直接来源）。
2. **备份配置**：复制到 `D:\积昌的知识库\资料库\中间文件\备份\config.toml.bak-20261215-chatgpt-deepseek`（该目录在知识库外，避免密钥进入 GitHub 公开仓库）。
3. **完整退出并重启应用**：全杀 `ChatGPT.exe` 后经 `shell:AppsFolder` 启动 → 11 个进程在 13:27:02–08 全部新起；应用启动时回写 `config.toml`（对比仅 `SKY_CUA_NATIVE_PIPE_DIRECTORY` 的 GUID 变化，DeepSeek 块原样保留）。
4. **隔离实测（证明路由与 UI 无关）**：
   - 最小 CODEX_HOME（config 只含 model / provider 块）→ 13:38:53 `turn.completed`，回复 "OK"；
   - 真实 `C:\Users\asus\.codex`（完整配置 + 模型目录 + MCP）→ 13:40:41 `turn.completed`，回复 "OK"（耗时 12.8 s）。
5. **应用侧验证**：设置库 `signed-out` 作用域已选用 `deepseek-flash`；13:27 后日志无 401；代理无 `api.openai.com` 模型连接。
6. **命令留档**：

```powershell
# A. 完整重启 ChatGPT（MSIX AUMID 方式启动）
Stop-Process -Name ChatGPT -Force -ErrorAction SilentlyContinue
Start-Process 'shell:AppsFolder\OpenAI.Codex_2p2nqsd0c76g0!App'

# B. 隔离验证（临时 CODEX_HOME，仅 model/provider 块；stdin 必须给空文件）
$env:CODEX_HOME = '<临时目录>'
$exe = 'C:\Users\asus\AppData\Local\OpenAI\Codex\bin\45e19b7046936a1c\codex.exe'
$p = Start-Process $exe -ArgumentList @('exec','--skip-git-repo-check',
      '--dangerously-bypass-approvals-and-sandbox','--json','"Reply with just: OK"') `
     -NoNewWindow -RedirectStandardInput '<空文件>' -PassThru -Wait

# C. 真实配置验证（同上，$env:CODEX_HOME = 'C:\Users\asus\.codex'）
#    期望输出含 {"type":"turn.completed", ...}
```

## ⚙️ 技术栈

- **ChatGPT 桌面端（Codex）**：MSIX 包 `OpenAI.Codex`，PFN `OpenAI.Codex_2p2nqsd0c76g0`，AUMID `OpenAI.Codex_2p2nqsd0c76g0!App`；版本 **26.1212.2500.0**
- **本地运行时**：`C:\Users\asus\AppData\Local\OpenAI\Codex\bin\45e19b7046936a1c\codex.exe`（Codex CLI 0.178.0-alpha.5），app-server 经 stdio 与 Electron 前端通信
- **配置**：`~/.codex/config.toml` —— `model_provider="custom"`；`[model_providers.custom]`：`name="deepseek"`、`base_url="https://api.deepseek.com"`、`wire_api="responses"`、`requires_openai_auth=false`、`experimental_bearer_token=<已打码>`
- **模型目录**：`cc-switch-model-catalog.json`（`deepseek-flash` → "DeepSeek V4.1 Flash"，上下文 1,048,576）
- **认证**：`~/.codex/auth.json`（缺失，仅 `auth.json.backup` 62 B）
- **状态库**：`~/.codex/.codex-global-state.sqlite`（`settings` 表 248 行；作用域分账号 `electron-owner-atoms:<hash>` 与 `electron-owner-atoms:signed-out`）
- **日志**：`%LOCALAPPDATA%\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Codex\Logs\<YYYY>\<MM>\<DD>\codex-desktop-*.log`
- **网络**：mihomo/Vortex（external-controller `127.0.0.1:39797`）；DeepSeek 域名国内直连/正常代理

## ⚠️ 遇到的问题（踩坑）

1. **配置不是热加载**：改 `config.toml` 必须**完整退出应用**（含托盘/后台）再启动；只关窗口不算，app-server 并不会重读配置。
2. **401 Missing bearer ≠ 网络问题**：请求已抵达 OpenAI（响应带 `cf-ray`），只是没带凭证；<span style="color:#e67e22">看到 `wss://api.openai.com/v1/responses` 就说明运行时没走自定义提供商</span>，别往代理/节点上排查。
3. **`codex exec` 的 stdin 陷阱**：stdin 非 TTY 时会打印 `Reading additional input from stdin. Close stdin to start the turn.` 并一直等待；不给 EOF 就永远停着——<span style="color:#e67e22">极易误判为「初始化卡死 / MCP 超时」</span>（本次此前一次 4 分钟「卡死」实为等 stdin）。正确做法是用空文件重定向 stdin。
4. **最小 CODEX_HOME 会提示元数据缺失**：`Model metadata for deepseek-flash not found. Defaulting to fallback metadata`——因未加载 `model_catalog_json`；真实配置下无此警告，属提示非错误。
5. **不要恢复 `auth.json.backup` 的旧 OpenAI Key**：会把默认渠道接回 OpenAI 计费，且该密钥可能已失效；DeepSeek 路由**不需要** OpenAI 登录。
6. **应用每次启动会回写 config.toml**：本次仅重新生成 `SKY_CUA_NATIVE_PIPE_DIRECTORY` 的 GUID，自定义提供商块保留；如未来版本更新丢弃该块，用 cc-switch 重新写入即可。
7. **旧会话模型残留**：账号作用域里仍存着 `gpt-6-thinking` 等历史选择，`signed-out` 作用域已切 `deepseek-flash`；用旧会话继续聊可能把旧模型名发给 DeepSeek（会报 unknown model），建议**新建会话**。
8. **未登录的功能性警告**：`Sign in to ChatGPT to check remote control authorization` / `Workspace routing is unavailable` 属云端功能（远程控制/工作区）在未登录时的告警，<span style="color:#2980b9">与模型对话无关</span>，纯 DeepSeek 用法下可忽略。

## ✅ 验证结果

| 指标 | 修复前 | 修复后 |
|---|---|---|
| 模型请求目标 | `wss://api.openai.com/v1/responses`（401 Missing bearer） | `api.deepseek.com`（两轮 `codex exec` 均 `turn.completed`） |
| 运行时配置 | 13:18 启动的旧配置（无 custom provider） | 13:27 重启后加载新配置（DeepSeek 块保留） |
| 401 出现情况 | 截图 + 粘贴报错（cf-ray `a6a304000f17eb1e-SJC`） | <span style="color:#27ae60">13:27 后应用日志 0 条 401</span> |
| 应用进程 | 13:18:28–30（旧） | <span style="color:#27ae60">13:27:02–08，11 进程全部新起</span> |
| Composer 模型 | gpt-6-thinking（账号作用域） | <span style="color:#27ae60">deepseek-flash（signed-out 作用域）</span> |
| DeepSeek 连通 | 未验证 | <span style="color:#27ae60">/v1/models 200；exec 回复 OK</span> |
| 应用内实测 | —（模型渠道 401） | 待用户发一条消息终验（同运行时 CLI 已代验） |

## 📌 使用建议与遗留事项

- **以后切换模型提供商**：改完 `config.toml` → 任务管理器确认 0 个 `ChatGPT.exe` → 重新启动应用 → **新建会话**（避免旧会话的旧模型名）。
- **快速判别**：`wss://api.openai.com/v1/responses` + `Missing bearer` = 运行时走了默认 OpenAI 渠道（未登录/配置未生效）；`api.deepseek.com` + 4xx = DeepSeek 侧问题（密钥、模型名、内容风控）。
- **终验方法**：在应用内发一条简单消息（如「只回复 OK」），正常回复且无重连横幅即闭环；若仍出现 401，检查是否有旧进程残留并再次全杀重启。
- **遗留**：`auth.json.backup` 里的旧 OpenAI Key 保留但不要启用；`remote-connections` 云端告警为未登录状态的功能性噪音，无需处理。
- **附件**：[真实配置实测日志](file:///D:/积昌的知识库/资料库/中间文件/日志/_chatgpt_deepseek_route_test.log) · [最小配置实测日志](file:///D:/积昌的知识库/资料库/中间文件/日志/_chatgpt_deepseek_route_test_min.log) · [配置备份](file:///D:/积昌的知识库/资料库/中间文件/备份/config.toml.bak-20261215-chatgpt-deepseek)（含密钥，勿公开）
