---
title: "抖音开放 CLI（douyin-open-cli）"
date: 2026-12-04
tags:
  - 抖音
  - CLI
  - douyin-open-cli
  - AI分身
  - OpenAPI
source: "抖音官方发布（developer.open-douyin.com）+ 本机 v1.0.11 实测"
created: 2026-12-04
updated: 2026-12-05
---

# 抖音开放 CLI（douyin-open-cli）指令与功能总览

> [!summary] 概要
> `douyin-open-cli` 是抖音开放平台官方推出的命令行客户端（本机实测版本 v1.0.11，2026-12-03 发布），定位是给 AI Agent 与开发者使用的 OpenAPI 命令行入口：扫码授权后即可查询自己的作品、解析作品文本、查询收藏，并管理抖音 AI 分身（官方托管与自己写代码定制两种运行方式）。
> 本文档汇总全部可调用命令（auth / video / user / avatar / high-code-avatar / self / help 七个命令组）、关键参数、授权范围、使用限制与本机安装信息。
> 官方将其定位为实验性客户端：实际可用性由服务端渠道、应用权限与用户授权共同决定。

## 相关笔记

- [[SKILL的定义以及使用]] — 本 CLI 配套的 `douyin-open-cli` Skill 正是按需加载的 Agent Skill，其结构与安装位置见该笔记
- [[关于MCP调用与子Agent的使用]] — MCP（Model Context Protocol，模型上下文协议）与 CLI 是 Agent 接入外部工具的两种路径，可对照理解
- [[Claude Code 入门与 GitHub 协作开发——完整使用指南（Obsidian版）]] — 在 Claude Code / Claudian 环境中调用本 CLI 的宿主配置

## 相关链接

| 名称 | 用途 | 链接 | 来源 |
|:---|:---|:---|:---|
| 抖音开放平台 CLI 公告 | 官方发布说明与能力介绍 | https://developer.open-douyin.com/forum/synthesize/post/6b11b48ad8bbe09fad62690b | 官方论坛（WebSearch 检索） |
| CLI 安装指南 | 各平台安装步骤、参数与 PATH 说明 | https://lf-aihub.douyinpic.com/obj/developer/douyin-open-cli/douyin-open-cli-installation-guide.md | 官方 CDN |
| 版本检查接口 | 查询 CLI 最新版本号 | https://open.douyin.com/api/douyin/v1/cli/version/ | 官方 API |

## 索引

- 📦 [[#1. 命令总览]] — 七大命令组与权限对应关系一览
- 🔐 [[#2. auth：登录授权与账号]] — 扫码登录、状态查询与退出
- 🎬 [[#3. video：作品查询与文本解析]] — 作品列表与高质感文本提取
- ⭐ [[#4. user：收藏作品查询]] — 收藏列表与分页参数
- 🤖 [[#5. avatar：AI 分身（官方托管）]] — 创建、人设、场景、消息与音色
- 🧩 [[#6. high-code-avatar：自建 Agent（写代码定制）]] — 代码包获取、上传与发布
- 🛠️ [[#7. self 与 help：版本与帮助]] — 版本检查与命令帮助
- ⚙️ [[#8. 通用参数与输出约定]] — --data / --dry-run / --yes 等全局规则
- 🔑 [[#9. 授权范围与使用限制]] — 11 个默认 Scope 与硬性限制
- 💻 [[#10. 本机安装信息]] — 安装路径、版本与登录状态
- 📖 [[#11. 关键术语速查]] — CLI / Scope / Token / BizId 等名词解释
- 🚀 [[#12. 典型使用流程]] — 作品分析与分身创建两条主链路
- 🕳️ [[#13. 待深入]] — 尚未实测验证的方向

## 1. 命令总览

> 根命令 `douyin-open-cli --help` 列出全部命令组；分组本身不执行业务请求，只提供子命令。

| 命令组 | 功能定位 | 子命令 | 主要权限（Scope） |
|:---|:---|:---|:---|
| `auth` | 扫码登录、授权状态、退出 | `login` / `status` / `logout` | 无需（登录时申请授权） |
| `video` | 本人作品列表与文本解析 | `list` / `text` / `parse` | `user.video.list.info`、`user.video.engagement.records` |
| `user` | 收藏作品查询 | `favorites` | `user.video.engagement.records` |
| `avatar` | AI 分身全生命周期（官方托管） | `create` / `agreement` / `biz` / `profile` / `message` / `voice` | `aweme_ai.avatar.*` 系列 |
| `high-code-avatar` | 自建 Agent 代码包与云端发布 | `get` / `code upload` / `publish start` / `publish status` | `aweme_ai.avatar.openapi_biz_write` 等 |
| `self` | 版本检查与更新 | `self update` | 无需 |
| `help` | 帮助 | `help [命令路径...]` | 无需 |

💡 **<span style="color:#2980b9">一句话定位：CLI 把"抖音开放平台 OpenAPI"包装成 Agent 可直接执行的命令——认证走扫码，读接口（作品 / 收藏）与研究接口（文本解析）作为输入，写接口集中在 AI 分身与场景管理。</span>**

## 2. auth：登录授权与账号

### 2.1 命令一览

| 命令 | 用途 | 关键参数 |
|:---|:---|:---|
| `auth login` | 扫码登录并完成授权 | `--begin`（等同 `--no-wait`，只发起并返回二维码）、`--complete`（等待并完成）、`--force`（强制重新登录）、`--key-dir`（自定义密钥目录）、`--output` |
| `auth status` | 查询登录状态与授权范围 | `--output` |
| `auth logout` | 退出并删除本地登录态 | `--output` |

### 2.2 Agent 扫码登录流程（实测）

1. `douyin-open-cli auth login --begin` → 返回 `qr_image_path`（二维码图片路径）、`expires_at`（二维码过期时间）与 `status: pending`；
2. 把二维码图片嵌入发给用户的同一条消息，等待用户完成扫码确认；
3. `douyin-open-cli auth login --complete` → 返回 `logged_in: true`、`status: success` 与 Token 过期时间；
4. `auth status` 复核 `credential_status`、`missing_scopes` 与 `reauthorization_required`。

⚠️ **<span style="color:#e74c3c">登录状态为 pending 时绝不能对用户说"登录完成"；二维码必须在同一条消息正文中嵌入展示，不能只说"扫描下方二维码"。</span>**

### 2.3 Token 与自动续期

- Token（Access Token，访问令牌，登录后获得、用于调用接口的短期凭证）实测有效约数小时：本机 2026-12-04 23:39 完成授权，`expires_at` 为 2026-12-05 05:39（约 6 小时）。
- 当前任务所需 Scope 已覆盖时，业务命令会在请求前自动尝试续期过期 Token。
- 收到 `AUTH_REQUIRED` 才引导重新登录；`AUTH_REFRESH_FAILED` 按 `error.details` 区分临时故障、目录权限或设备受限，临时故障稍后重试。
- 登录态保存在本机（Windows 使用注册表 + DPAPI 加密），`logout` 会删除本地凭据。

## 3. video：作品查询与文本解析

### 3.1 video list：本人作品列表

```bash
douyin-open-cli video list --count 10
```

- `--count`：每页数量，范围 1～30，默认 10；
- `--max-time`：时间上界，单位为**毫秒**，且为**不包含边界**（只返回早于该时间的作品）；
- 翻页：读取返回结果中的 `Cursor`，换算为 `--max-time` 后继续请求。

📊 **<span style="color:#e67e22">video list 的 --max-time 单位是毫秒且"不包含边界"，user favorites 是微秒且"包含边界"——单位与语义都不同，翻页时最容易错。</span>**

### 3.2 video text / video parse：作品文本解析

```bash
douyin-open-cli video text --video-id "作品ID"
douyin-open-cli video parse --video-id "作品ID"
```

- 两个子命令指向同一接口：`POST /dy_open_api/v1/search/video/high_quality_text/`；
- 用途：获取某条作品的高质感文本解析结果（口播文案提取等），Scope 为 `user.video.engagement.records`；
- `parse` 与 `text` 等价，任选其一即可。

## 4. user：收藏作品查询

```bash
douyin-open-cli user favorites --count 10
```

- `--count`：每页数量，范围 1～30，默认 10；
- `--max-time`：时间上界，单位为**微秒**，且为**包含边界**；
- 接口：`/dy_open_api/v1/doubao/video/collect_list/`，Scope 为 `user.video.engagement.records`。

## 5. avatar：AI 分身（官方托管）

### 5.1 能力全景：一个分身，两种运行方式

💡 **<span style="color:#2980b9">AI 分身是抖音端内的数字人助理。同一个分身有两种运行方式："官方托管（标准分身）"开箱即用、零代码；"自己写代码定制（自定义分身）"通过 high-code-avatar 上传并发布自建 Agent（智能体，能自主调用工具完成任务的 AI 程序）。</span>**

| 运行方式 | 面向用户名称 | 特点 | 涉及命令组 |
|:---|:---|:---|:---|
| 官方托管 | 标准分身 | 省事、零代码、快速体验 | `avatar` |
| 自己写代码定制 | 自定义分身 | 可定制回复规则、对话记忆与消息卡片 | `avatar`（场景管理）+ `high-code-avatar`（代码发布） |

### 5.2 三大场景

💡 **<span style="color:#2980b9">BizId（场景标识）只有三个合法值：comment（作品评论区）、format（AI 聊天）、im_doppe_single_chat（私聊）。</span>**

| 场景 | BizId | 说明 |
|:---|:---|:---|
| 作品评论区 | `comment` | 用户在作品下评论时，分身自动回复 |
| AI 聊天 | `format` | 在抖音 AI 聊天场景中与分身对话；也是主动消息推送唯一支持的场景 |
| 私聊 | `im_doppe_single_chat` | 收到一对一私信时，分身自动回复 |

⚠️ **<span style="color:#e74c3c">群聊（im_group_chat）暂不支持：CLI 仅支持评论、AI 聊天、私聊三个场景，请求群聊会被拦截，应引导用户前往抖音端内创建 / 体验。</span>**

### 5.3 avatar create：创建分身

```bash
# 按已发布视频异步生成人设（默认）
douyin-open-cli avatar create --yes

# 自填人设（必须显式关闭异步生成）
douyin-open-cli avatar create --async-generate-profile=false --profile "你确认的人设" --yes
```

- 创建来源固定为 `Source="douyin_cli"`，由 CLI 自动填写，无需也不提供 `--source` 参数；
- 内部是两步：先创建 Passport 对话 bot，再创建分身；一次 `--yes` 覆盖两步，前置失败或结果未知时停止，不自动重试整个流程；
- `--profile`：自填人设；`--async-generate-profile`：默认 true（按已发布视频生成人设），自填人设时必须显式传 false；
- `--biz-extra`：附加业务参数（可选）；
- 📊 **<span style="color:#e67e22">创建与生成人设通常需要 3～5 分钟；未提供人设时，调用前先提示"创建分身需要几分钟，请稍等"。</span>**

### 5.4 avatar agreement confirm：法律协议确认

- 创建返回"协议未确认"时，展示服务端返回的法律协议链接；
- 用户明确同意后执行 `douyin-open-cli avatar agreement confirm --agreed --yes`；
- 确认成功后，在用户原创建授权范围内重试创建；用户未同意时停止，不自动确认。

### 5.5 avatar profile：人设查询与更新

| 命令 | 用途 | 关键参数 |
|:---|:---|:---|
| `avatar profile get` | 查询在线人设 | `--output` |
| `avatar profile update` | 更新人设 | `--profile "新的人设"`、`--yes` |

- 查询返回 `record not found`（`BizStatusCode=10000`）不是普通报错：可能表示账号从未建过分身，也可能表示刚创建、人设仍在生成中（3～5 分钟）；
- 更新人设后需按审核状态核对，失败时按审核原因处理。

### 5.6 avatar biz：场景开通、切换与关闭

```bash
# 查询已开通场景
douyin-open-cli avatar biz list

# 开通场景（官方托管）
douyin-open-cli avatar biz activate --biz-id comment --yes

# 开通场景（自己写代码定制，需先确认已发布且 DEPLOYED）
douyin-open-cli avatar biz activate --biz-id format --is-douyin-cli-external-biz-id=true --yes

# 切换已有场景的运行方式（保留开通状态）
douyin-open-cli avatar biz runtime update --biz-id format --is-douyin-cli-external-biz-id=false --yes

# 关闭场景
douyin-open-cli avatar biz close --biz-id format --yes
```

| 命令 | 用途 | 关键规则 |
|:---|:---|:---|
| `biz list` | 查询已开通场景 | 查询、开通、关闭使用整数 `Source=3` |
| `biz activate` | 开通场景 | `--biz-id` 仅支持三个场景；`--is-douyin-cli-external-biz-id` 默认 false（内部服务），true 表示使用自建 Agent 服务；外部方式须先确认 `publish status` 为 `DEPLOYED` |
| `biz runtime update` | 切换内部 / 外部运行时 | 必须显式传 `true` 或 `false`；请求仅含 `BizId`、`IsDouyinCLIExternalBizId` 两个字段；保留原有开通状态 |
| `biz close` | 关闭场景 | `--biz-id` 必填，关闭后该场景不再响应 |

### 5.7 avatar message send：主动消息推送

```bash
douyin-open-cli avatar message send --biz-id format \
  --user-id "<接收用户ID>" \
  --content '[{"type":0,"content":"你好！","multi_content":[]}]' --yes
```

- 仅支持 AI 聊天：`--biz-id` 必须固定为 `format`，其他值本地直接拒绝；
- `--user-id`：接收用户 ID（网关配置了 UID / OpenID 转换，实际可用标识需线上验证）；
- `--content`：接口约定的 FORMAT JSON 字符串；`--params` 为同级附加参数；
- 结果判定：

| error_code | 含义 | 处理 |
|:---|:---|:---|
| `0` 且 `req_id` 有效 | 接口报告完全成功 | 可确认已提交 |
| `1` | `MESSAGE_SELF_VISIBLE`：命中安全策略，消息仅发送方可见 | 不能描述为"接收方已收到" |
| `2` | `API_ERROR`：安全策略导致发送失败 | 说明失败原因 |
| `3` | `API_ERROR`：其他发送失败 | 说明失败原因 |
| 缺失 / 未知 | `WRITE_OUTCOME_UNKNOWN` | 先核对端内消息记录，不自动重发 |

⚠️ **<span style="color:#e74c3c">只有 error_code=0 且 req_id 有效才算成功；=1 是"仅自己可见"，不等于对方已收到；超时或结果未知时不要自动重发。</span>**

### 5.8 avatar voice：分身音色

```bash
douyin-open-cli avatar voice config                     # 获取录音文案与默认试听文案
douyin-open-cli avatar voice create --audio-data @录音.m4a --audio-text "录音时用的文案" --yes
douyin-open-cli avatar voice query                      # 查询音色生成状态
douyin-open-cli avatar voice preview --input "你好，这是我的分身音色。"
```

| 命令 | 用途 | 关键规则 |
|:---|:---|:---|
| `voice config` | 获取录音文案 `record_text` 与默认试听文案 `preview_text` | 无业务参数 |
| `voice create` | 上传录音并异步创建音色 | 音频支持 m4a / mp3 / wav，不超过 8 MiB；非 m4a 必须显式传 `--audio-format`；可能替换已有音色；请求 JSON 上限 12 MiB |
| `voice query` | 查询音色与生成状态 | 核对返回 `resource_path` 与创建时的 `tos_object_key` 是否一致，一致且完成才算新音色就绪 |
| `voice preview` | 试听音色 | `--input` 最多 500 个字符，省略则用服务端默认文案；返回 `audio_url` 供播放 |

📊 **<span style="color:#e67e22">硬性数值：录音 ≤ 8 MiB；试听文案 ≤ 500 字符；音色创建请求 JSON 上限 12 MiB。</span>**

- 内部音色 ID（`voice_id` 等）只用于核对，对用户回复时一律省略；
- 创建只代表异步受理，需以查询结果为准，不把"已受理"说成"已生成"。

## 6. high-code-avatar：自建 Agent（写代码定制）

> 自建 Agent = 自己写代码实现分身在各场景的回复逻辑，经 CLI 上传代码包并发布到抖音云端运行。开发基于官方模板（Node.js 18+），四个接口均由网关注入 `DouyinUserID`，无需显式传入。

### 6.1 命令链路

| 步骤 | 命令 | 说明 |
|:---|:---|:---|
| 1. 获取资源 | `high-code-avatar get` | 返回分身信息、模板 `TemplateCodeURL` 与已发布代码包 `CodeArtifactURL`；可基于任一来源二次开发 |
| 2. 上传代码 | `high-code-avatar code upload --file code.zip` | ZIP 上传，返回新的 `CodeArtifactURL` |
| 3. 发起发布 | `high-code-avatar publish start --code-artifact-url "<上一步返回的URL>"` | 异步受理 |
| 4. 查询进度 | `high-code-avatar publish status` | `DEPLOYING` → `DEPLOYED` / `FAILED` |

### 6.2 代码包规则

- 本地开发后运行 `node check-runtime.mjs` 自检，再用 `npm start` 本地预览；
- 打包 ZIP 时核心文件须放在 ZIP 根目录，上限 20 MiB（20,971,520 字节），Base64（一种把二进制文件编码为文本的传输格式）编码后最大 27,962,028 字节，`--data` 上限 32 MiB；
- 严禁打入 `node_modules`、本地日志、`.env` 等环境文件以及任何平台凭证；
- 📊 **<span style="color:#e67e22">代码包 ZIP ≤ 20 MiB；云端部署一般需要 3～5 分钟，期间不要重复上传或重复发起发布。</span>**

### 6.3 发布与切流规则

- `Publish.Status` 三态：`DEPLOYING`（部署中）、`DEPLOYED`（已部署）、`FAILED`（失败）；
- `FAILED` 时读 `Publish.Message` 说明原因并停止切流；
- 对外部运行方式（`--is-douyin-cli-external-biz-id=true`）开通或切换场景前，必须先确认 `Publish.Status=DEPLOYED`；
- 💡 **<span style="color:#2980b9">网关注入：自建 Agent 的 DouyinUserID 与音色接口的 avatar_uid 都由网关自动注入，CLI 不提供也不应伪造这些身份参数。</span>**

## 7. self 与 help：版本与帮助

### 7.1 self update

```bash
douyin-open-cli --version                 # 查看当前版本
douyin-open-cli self update --check       # 只检查新版本
douyin-open-cli self update               # 更新 CLI 与 Skill（macOS / Linux）
```

- `--check` 只查询版本接口，返回当前版本、最新版本与 `update_available`；
- 普通命令每 24 小时自动检测一次版本；升级提示输出在 stderr，业务结果仍以 stdout JSON 为准；
- 📌 **Windows 暂不支持 `self update`**：需重新下载官方 `install.ps1`，以 `-Force` 重装，并沿用首次安装的 `-BinDir` / `-SkillsDir` / `-AddToPath`。

### 7.2 help

```bash
douyin-open-cli help                 # 根帮助
douyin-open-cli help avatar          # 分组帮助
douyin-open-cli help avatar voice    # 任意层级子命令帮助
douyin-open-cli avatar create --help
```

- 帮助与版本查询不访问网络；
- 任务中应以本次安装的真实 `help` 输出为准，不照搬旧文档猜命令。

## 8. 通用参数与输出约定

### 8.1 全局参数

| 参数 | 作用 | 说明 |
|:---|:---|:---|
| `--output json` | 输出格式 | 仅支持 json（默认即 json） |
| `--data '<JSON>'` / `--data @FILE` / `--data -` | 直接传请求体 | 默认上限 1 MiB；音色创建 12 MiB；代码上传 32 MiB |
| `--dry-run` | 本地预览请求 | 不执行写入，也不证明服务端接受参数 |
| `--yes` | 写操作执行开关 | 只代表"允许执行"，不替代对目标与内容的确认 |
| `--debug` | 打印脱敏后的 curl 请求 | 仍可能包含用户数据 |
| `--version` / `-v` | 查看版本 | 根命令选项 |

⚠️ **<span style="color:#e74c3c">禁止使用 --debug-unsafe；--debug 输出也可能包含用户数据，不要公开传播或写入笔记。</span>**

### 8.2 结果判定原则

- 命令默认输出 JSON；`ok=false` 时 `data` 仍保留服务端返回内容，不能忽略；
- 写请求超时（`REQUEST_TIMEOUT` / `WRITE_OUTCOME_UNKNOWN`）时，先查询实际状态再决定，不自动重试；
- 业务成功以服务端字段为准：分身创建 / 场景 / 人设看 `BaseResp.StatusCode=0`，消息推送看 `error_code=0` 且 `req_id` 有效，发布看 `Publish.Status=DEPLOYED`；
- 多步流程的 `data.http_responses` 保留各步响应，便于定位卡点。

### 8.3 时间单位对照

| 命令 | 参数 | 单位 | 边界 |
|:---|:---|:---|:---|
| `video list` | `--max-time` | 毫秒 | 不包含 |
| `user favorites` | `--max-time` | 微秒 | 包含 |

### 8.4 PowerShell 传 JSON 注意事项

- `--data @FILE` 文件必须是无 BOM 的 UTF-8；Windows PowerShell 5.1 的 `Set-Content -Encoding UTF8` 会写入 BOM，建议改用 `[IO.File]::WriteAllText(path, json, [Text.UTF8Encoding]::new($false))`。

## 9. 授权范围与使用限制

### 9.1 默认申请的 11 个 Scope

💡 **<span style="color:#2980b9">Scope（授权范围）是一组接口权限；首次登录一次性申请全部默认 Scope，后续按任务所需校验，缺无关领域的 Scope 不影响已有权限的使用。</span>**

| Scope | 覆盖能力 |
|:---|:---|
| `user_info` | 用户基本信息 |
| `aweme_ai.avatar.manage` | 分身管理总权限 |
| `aweme_ai.avatar.openapi_biz` | 场景（业务）查询 |
| `aweme_ai.avatar.openapi_biz_write` | 场景开通 / 运行时切换 / 关闭 |
| `aweme_ai.avatar.openapi_create_avatar` | 创建分身 |
| `aweme_ai.avatar.openapi_profile` | 人设查询 |
| `aweme_ai.avatar.openapi_profile_write` | 人设更新、AI 聊天消息推送 |
| `aweme_ai.avatar.openapi_voice` | 音色查询与试听 |
| `aweme_ai.avatar.openapi_voice_write` | 音色创建 |
| `user.video.engagement.records` | 作品文本解析、收藏查询 |
| `user.video.list.info` | 本人作品列表 |

### 9.2 硬性限制

- **平台定位**：实验性客户端；能否访问由服务端渠道、应用权限与用户授权决定，申请过 Scope 不等于正式授权成功；
- **账号范围**：`video` / `user` 命令围绕当前授权账号本人的作品与收藏；
- **场景限制**：仅评论、AI 聊天、私聊三个场景，群聊不支持；`avatar message send` 仅限 AI 聊天；
- **平台限制**：Windows 暂不支持自升级（`self update`）；
- **授权时效**：Token 有效期约数小时，业务命令自动尝试续期，失效时需重新扫码；
- **异步特性**：创建分身、生成人设、发布代码均为异步，以查询结果为准。

## 10. 本机安装信息

> 以下为 2026-12-04 在本机的实际安装与登录记录。

| 项目 | 内容 |
|:---|:---|
| CLI 版本 | `douyin-open-cli 1.0.11`（windows-amd64，2026-12-03 发布） |
| 二进制路径 | `E:\Programs\DouyinCLI\douyin-open-cli.exe` |
| 配套 Skill | `D:\积昌的知识库\.claude\skills\douyin-open-cli`（SKILL.md + references，按需加载，机制见 [[SKILL的定义以及使用]]） |
| PATH | 已加入用户级 PATH（安装器 `-AddToPath`），重启终端后生效 |
| 安装方式 | 官方 CDN `install.ps1`（HTTPS + SHA256 清单校验） |
| 登录状态 | 已登录，`credential_status=valid`，`missing_scopes=[]` |
| 授权时间 | 2026-12-04 23:39 扫码完成 |
| 有效期至 | 2026-12-05 05:39（实测约 6 小时；业务命令会自动尝试续期） |
| OpenID | `_000o3oz_Vk…`（已部分打码） |

- 安装背景：按知识库规则默认安装到 F 盘，但本机无 F 盘，经确认改选 **E 盘**；Skill 仍按规则落在知识库 `.claude\skills`；
- 重装 / 升级：重新下载官方 `install.ps1` 后，以 `-Force` 并沿用上述 `-BinDir`、`-SkillsDir`、`-AddToPath` 参数执行。

## 11. 关键术语速查

| 术语 | 解释 |
|:---|:---|
| CLI | Command-Line Interface，命令行界面——在终端里用文字命令操作软件 |
| OpenAPI | 开放应用编程接口，平台对开发者公开的接口集合 |
| Token（Access Token） | 访问令牌，登录后获得的短期凭证，调用接口时随请求提交 |
| Scope | 授权范围，一次登录申请的一组接口权限 |
| OpenID | 抖音用户在当前应用下的唯一标识，用于区分账号 |
| BizId | 分身场景标识：`comment` / `format` / `im_doppe_single_chat` |
| Agent | 智能体，能自主规划并调用工具完成任务的 AI 程序；自建 Agent 即用户自己写代码实现的分身逻辑 |
| Base64 | 一种把二进制文件编码为文本的传输格式，代码包与音频经它放进 JSON 请求 |
| MCP | Model Context Protocol，模型上下文协议，Agent 连接外部工具的另一套标准（见 [[关于MCP调用与子Agent的使用]]） |
| req_id | 请求标识，服务端为单次调用生成，用于追踪与核对结果 |

## 12. 典型使用流程

### 12.1 作品分析链路（只读）

1. `auth status` 确认已登录、Scope 完整；
2. `video list --count 10` 拉取本人作品列表（毫秒级翻页）；
3. 选中目标作品，`video text --video-id "<ID>"` 获取高质感文本；
4. 需要参考收藏时，`user favorites --count 10`（微秒级翻页）。

### 12.2 AI 分身创建链路（写入）

1. **查重**：`avatar biz list` 查看已开通场景；`avatar profile get` 查询在线人设（`record not found` 按 3～5 分钟生成中处理）；
2. **选运行方式**：官方托管（零代码）或自己写代码定制（先完成 `high-code-avatar` 发布并确认 `DEPLOYED`）；
3. **创建分身**：`avatar create --yes`（默认按视频生成人设，需 3～5 分钟）；如遇协议确认，先 `avatar agreement confirm --agreed --yes`；
4. **开通场景**：`avatar biz activate --biz-id comment|format|im_doppe_single_chat --yes`；外部方式追加 `--is-douyin-cli-external-biz-id=true`；
5. **端内体验**：在抖音对应入口与分身互动；后续可 `avatar biz runtime update` 切换运行方式、`avatar voice` 配置音色、`avatar message send` 推送消息。

### 12.3 自建 Agent 发布链路

1. `high-code-avatar get` → 拿 `TemplateCodeURL`（模板）或 `CodeArtifactURL`（已发布代码）；
2. 本地基于 Node.js 18+ 模板开发，`node check-runtime.mjs` 自检，打包 ZIP（≤ 20 MiB，核心文件在根目录）；
3. `high-code-avatar code upload --file code.zip` → 得到新 `CodeArtifactURL`；
4. `high-code-avatar publish start --code-artifact-url "<URL>"` → `publish status` 轮询到 `DEPLOYED`；
5. `avatar biz activate ... --is-douyin-cli-external-biz-id=true --yes` 或 `avatar biz runtime update` 切换过去。

## 13. 待深入

- **端内实测**：评论区 / AI 聊天 / 私聊三个场景的实际互动效果与消息卡片表现尚未逐项验证；
- **自建 Agent 开发实录**：模板 `agent.js` 六个业务函数、卡片接入与方舟模型接入的完整改造案例；
- **音色全流程**：录音 → 创建 → 查询 → 试听的完整实操与试听音频归档；
- **作品文本解析的二次利用**：把 `video text` 结果接入爆款拆解或选题流程（可关联 [[口播稿转录]]）；
- **授权机制细节**：Token 自动续期的触发条件与失败分支在更多真实网络环境下的表现。
