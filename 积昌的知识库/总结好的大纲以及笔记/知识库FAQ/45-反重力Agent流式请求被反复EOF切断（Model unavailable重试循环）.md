---
title: "反重力Agent流式请求被反复EOF切断（Model unavailable重试循环）"
type: 知识库 FAQ / 报错修复
date: 2026-12-14
created: 2026-12-14
updated: 2026-12-14
tags:
  - 报错修复
  - 网络代理
  - Antigravity
  - 流式长连接
  - EOF
source: "用户截图（Model unavailable, retrying in 47s (attempt 5/9)）+ Antigravity language_server.log（2026-12-14 19:19–19:54）+ Vortex 诊断实测"
---

# 45-反重力Agent流式请求被反复EOF切断（Model unavailable重试循环）

> [!summary] 📊 报错统计速览（截至 2026-12-14）
> ① 总事件数：**<span style="color:#e74c3c">原始事件 1 次 + 复发 0 次</span>**
> ② 根因拆分：
>
> | 根因 | 台账累计 | 主要发生地 |
> |---|---|---|
> | 流式响应被对端反复 EOF 切断（网络全通，取消卡死任务重跑恢复） | 1（N26） | 反重力 `language_server.exe` → `daily-cloudcode-pa.googleapis.com` |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!summary] 概要
> 2026-12-14 19:19:07 起，反重力（Google Antigravity IDE）的 Agent 执行弹「Model unavailable, retrying in 47s (attempt 5/9)」，`language_server.log` 连续报 <span style="color:#e74c3c">`Run: attempt N failed (stream reading error: unexpected EOF)`</span>——模型流式接口 `streamGenerateContent?alt=sse` 的响应连接被对端反复切断，退避最长 3m38s，持续约 29 分钟。诊断确认<span style="color:#27ae60">**本地代理与节点全部正常**</span>（运行态 `mode=rule`、节点组全绿、经同一代理 wikimedia SSE 长流 42 s / 2.17 MB 稳定），换节点亦无效 → 排除本地网络配置。19:51:10 用户取消卡死级联（`kill_background_tasks=true`）后，19:52:02 起全新 run 持续正常出流，<span style="color:#27ae60">**未改任何配置即恢复**</span>。

## 相关笔记

- [[42-反重力加载模型失败（Go后端不走系统代理）]] — 反重力的另一类网络故障：Go 后端不读 WinINET 系统代理（属 N24，本次**不**相关——后端始终走 7897、代理注入正常）
- [[05-Codex网络故障-青旅环境#🔁 复发记录（2026-12-14 18:56）：反重力 Agent execution terminated——运行态 mode 被切 global（第 13 次）]] — 同日更早的反重力故障：运行态被切 global（属 N2，本次已确认 `mode=rule`，**不**相关）
- [[04-Codex桌面端反复重新连接（公司环境）]] — N8「应用长连接卡死（网络/代理全通，重启恢复）」同型经验：应用侧连接状态卡死时，本地网络排查往往全绿
- [[06-国外网站访问慢但Codex正常]] — “网络全通但特定应用慢/断”的节点分流判例
- [[00-报错统计台账]] — 本类报错（N26）的统计来源

## 索引

- 🧩 [[#报错概况]] — UI 原文与两类日志报错
- 🔍 [[#🧩 根本原因（三层诊断）]] — 排除本地代理的完整证据链
- 📊 [[#📊 诊断数据]] — 端口、节点延迟、长流对照与 TLS 握手实测
- 🛠️ [[#🛠️ 修复过程]] — 诊断动作 + 取消卡死任务重跑
- ⚙️ [[#⚙️ 技术栈]] — 涉及组件与版本
- ⚠️ [[#⚠️ 遇到的问题（踩坑）]] — 判别易错点
- ✅ [[#✅ 验证结果]] — 恢复前后日志对照
- 📌 [[#📌 使用建议与遗留事项]] — 下次怎么处置

## 报错概况

UI 提示（Agent 执行界面，2026-12-14 约 19:42）：

```text
Model unavailable, retrying in 47s (attempt 5/9)
```

`language_server.log`（`C:\Users\asus\AppData\Roaming\Antigravity\logs\language_server.log`）中 19:19–19:48 循环出现两类同源报错：

- ⚠️ **<span style="color:#e74c3c">`Run: attempt N failed (stream reading error: unexpected EOF), retrying in Xs`</span>**——SSE 流读到一半被对端关闭（`run.go:308`）
- ⚠️ **<span style="color:#e74c3c">`Run: attempt N failed (request failed: Post "https://daily-cloudcode-pa.googleapis.com/v1internal:streamGenerateContent?alt=sse": EOF)`</span>**——请求发出即 EOF，连流都没建立
- ⚠️ **<span style="color:#e74c3c">`write tcp 127.0.0.1:8132->127.0.0.1:7897: wsasend: An existing connection was forcibly closed by the remote host.`</span>**（19:43:37）——写入代理端时套接字已被对端强制关闭
- 📌 **<span style="color:#2980b9">`Post "https://play.googleapis.com/log": unexpected EOF`</span>**——遥测上报也偶发 EOF（非致命，可忽略）

失败分布：每轮约 30 秒被切断，重试退避依次为 <span style="color:#e67e22">4 s → 5.4 s → 7 s → 10 s → 14.5 s → 29.3 s → 30.4 s → 39 s → 48.2 s → 49 s → 1 m51 s → 2 m2 s → 3 m38 s</span>；涉及多个并行级联（PIDs 258232 / 265744 / 290839 / 297552），UI 上限 9 次尝试。

## 🧩 根本原因（三层诊断）

- **文件层：不适用**——账号、会话、模型配置完好；`fetchAvailableModels` 等控制面请求 19:02–19:19 每约 5 分钟成功，仅生成类流式请求失败。
- **环境层：排除**——运行态 `mode=rule`、TUN 关闭但走 HTTP 代理无需 TUN、mixed-port 7897 监听正常、<span style="color:#27ae60">节点组延迟全绿（日本-IEPL 02 154 ms）</span>；Go 后端明确经 `127.0.0.1:7897` 出网（`write tcp …->127.0.0.1:7897` 佐证代理注入正常）。
- **触发层（主因）：服务端/会话级流式连接被切断 + 应用级重试状态卡死**——<span style="color:#e74c3c">**换节点无效**</span>（19:45 前后把 `日本自动` 从「日本原生-直连」切到「日本-IEPL 02」后失败依旧）；同时刻经**同一代理**的 wikimedia SSE 长流 42 s / 2.17 MB 稳定（对照测试）→ 本地链路可承载长流；普通取消（`kill_background_tasks=false`，19:36 / 19:43 两次）未能打破循环，<span style="color:#27ae60">**彻底取消（`kill_background_tasks=true`，19:51:10）后重跑即恢复**</span> → 判定为服务端流式接口短时波动叠加卡死级联持有失败连接状态。

## 📊 诊断数据

| 检查项 | 实测结果 | 判定 |
|---|---|---|
| Vortex 运行态 mode | `rule` | <span style="color:#27ae60">正常</span> |
| mixed-port 7897 | 监听中，请求经其出网 | <span style="color:#27ae60">正常</span> |
| TUN | 关闭（本轮无需） | <span style="color:#2980b9">不相关</span> |
| 节点组「日本自动」延迟 | 全绿；日本-IEPL 02 = 154 ms 最优 | <span style="color:#27ae60">节点健康</span> |
| 换节点 A/B | 日本原生-直连 → 日本-IEPL 02，失败依旧 | <span style="color:#e74c3c">非节点问题</span> |
| wikimedia SSE 长流（经 7897） | HTTP 200 / 42.0 s / 2,171,484 B | <span style="color:#27ae60">代理可承载长流</span> |
| TLS 握手耗时 | daily-cloudcode ~3 s；oauth2.google 0.8–1.3 s；google 1.5 s | <span style="color:#27ae60">慢但可用</span> |
| Cloud Code 流式请求 | 19:19:07–19:48:15 每 ~30 s 被 EOF 切断 | <span style="color:#e74c3c">对端断流</span> |
| 部分取消 | 19:36:16 / 19:43:41 `kill_background_tasks=false` | <span style="color:#e67e22">未打破循环</span> |
| 彻底取消 | 19:51:10 `kill_background_tasks=true` | <span style="color:#27ae60">恢复点</span> |
| 恢复后出流 | 19:52:02–19:54:33 连续 18 条 stream 请求零失败 | <span style="color:#27ae60">已恢复</span> |
| 额度类关键词 | 日志无 429 / 503 / quota / RESOURCE_EXHAUSTED | <span style="color:#2980b9">非额度问题</span> |

## 🛠️ 修复过程

1. **查 FAQ 命中性**：FAQ 42（N24，Go 不读系统代理）与 FAQ 05 #13（N2，mode=global）均与本现象不符——本次后端确实经 7897 出网、mode=rule。转入完整三层诊断。
2. **运行态与端口核查**：`GET /configs` → `mode=rule`、`mixed-port=7897`、`tun=false`；`/rules` 共 65 条、无 OpenAI/google 专项（不影响本次，流量走 MATCH→节点选择）。
3. **节点体检与换节点 A/B**：`日本自动` 组内全部可用（日本-IEPL 02 最快 154 ms）；手动把组固定到「日本-IEPL 02」观察 → 失败依旧，<span style="color:#e74c3c">证明与节点选择无关</span>。
4. **代理长流对照**：`curl -x http://127.0.0.1:7897 "https://stream.wikimedia.org/v2/stream/recentchange"` 稳定 42 秒、下载 2.17 MB（HTTP 200）→ <span style="color:#27ae60">本地代理能扛长连接流</span>。
5. **TLS 与端点连通性**：Python socket + CONNECT 隧道实测 daily-cloudcode 握手约 3 s（慢但可完成），oauth2 / google 均可达。
6. **应用侧处置**：先做两个临时 A/B（日本自动→日本-IEPL 02；节点选择→香港自动），期间用户于 **19:51:10 在反重力内取消卡死级联**（日志 `Cancel requested for cascade 1f5ddaa0-… (kill_background_tasks=true)`）→ **19:52:02 起新 run 全部正常**。
7. **还原代理分组**：`PUT /proxies/节点选择 {"name":"日本自动"}` → 204；`PUT /proxies/日本自动 {"name":"🇯🇵|日本原生-直连"}` → 204，回到用户默认状态（无配置残留）。

关键命令留档：

```python
# 运行态核查与分组切换（mihomo external-controller 127.0.0.1:39797）
import urllib.request, urllib.parse, json
base = 'http://127.0.0.1:39797'
urllib.request.urlopen(base + '/configs', timeout=5).read()          # mode / mixed-port / tun
req = urllib.request.Request(base + '/proxies/' + urllib.parse.quote('节点选择'),
      data=json.dumps({'name': '日本自动'}).encode(), method='PUT',
      headers={'Content-Type': 'application/json'})
# 返回 204 即切换成功；回读 /proxies 确认 now 字段
```

```bash
# 代理长流对照（42 秒 SSE，验证代理承载能力）
curl -x http://127.0.0.1:7897 --max-time 42 -s \
  "https://stream.wikimedia.org/v2/stream/recentchange" -o /dev/null \
  -w "HTTP=%{http_code} time=%{time_total}s size=%{size_download}B\n"
# → HTTP=200 time=42.0s size=2171484B（exit 28 为 --max-time 主动截断，属正常）
```

## ⚙️ 技术栈

- **反重力（Google Antigravity IDE）**：Electron 壳 + Go 后端 `language_server.exe`（本次 PID 258232/265744/290839/297552 → 恢复后 304328/304756/305122 → 现 35464）
- **Cloud Code 流式接口**：`https://daily-cloudcode-pa.googleapis.com/v1internal:streamGenerateContent?alt=sse`（模型生成）；控制面 `fetchAvailableModels` / `loadCodeAssist`（正常）
- **Vortex（com.vortex.helper.exe）**：mihomo 核心，mixed-port **7897**、external-controller **127.0.0.1:39797**、运行态 `mode=rule`
- **节点组**：`节点选择`（Selector）→ `日本自动`（URLTest，组内 日本原生-直连 / 日本-IEPL 02 等）
- **对照流端点**：`https://stream.wikimedia.org/v2/stream/recentchange`（Wikimedia SSE 公开流）

## ⚠️ 遇到的问题（踩坑）

1. **换节点无效 ≠ 节点正常就万事大吉**：节点全绿、换到最优节点后依旧 EOF，说明问题在“流式服务端 ↔ 应用”这一层；<span style="color:#e67e22">此时继续换节点/改配置只会在错误方向上消耗时间</span>。
2. **普通取消与彻底取消有区别**：`kill_background_tasks=false` 两次都未打破循环，只有 `kill_background_tasks=true` 才终止了卡死的级联（`cascade_manager.go:2701`）；处置时确保后台任务被一并终止。
3. **EOF 的两层含义要分清**：`request failed … EOF`（建连/首包即断）与 `stream reading error: …EOF`（流中段被断）是同一故障的两种进度形态，<span style="color:#2980b9">都指向对端/中间链路断流，而非本地代理拒绝</span>。
4. **`wsasend: forcibly closed by remote host` 是“对端关连接”的套接字层表述**——出现它时应查“谁在关”，本例日志证据指向流式端点侧。
5. **遥测 EOF 是噪音**：`play.googleapis.com/log` 的 `unexpected EOF` 与主故障同窗出现，但不影响功能，<span style="color:#2980b9">无需为它单独排查</span>。
6. **中文组名走命令行易乱码**：mihomo API 的组名含中文，PowerShell 直接拼接出现乱码与 `None`——改用 `PYTHONUTF8=1` + `urllib.parse.quote` + `sys.stdout.reconfigure(encoding='utf-8')` 解决。

## ✅ 验证结果

| 指标 | 故障期（19:19–19:48） | 恢复后（19:52 起） |
|---|---|---|
| `run.go:308` 失败 | 连续出现，退避至 3m38s | <span style="color:#27ae60">0 条</span> |
| `streamGenerateContent` 出流 | 每 ~30 s 被 EOF 切断 | <span style="color:#27ae60">19:52:02–19:54:33 连续 18 条零失败</span> |
| UI 重试提示 | attempt 5/9 循环 | <span style="color:#27ae60">消失，正常出流</span> |
| 进程状态 | 级联反复重试 | language_server PID 35464 + Antigravity 多进程正常 |
| 代理分组 | 临时 A/B（日本-IEPL 02 / 香港自动） | <span style="color:#27ae60">已还原：节点选择→日本自动、日本自动→日本原生-直连</span> |

## 📌 使用建议与遗留事项

- **再遇到同款提示**：先看 `language_server.log` 是否有 `run.go:308 … unexpected EOF`——有则属本类问题，**不要改代理配置、不要换节点**（已实测无效）。
- **处置顺序**：① 在反重力内**停止/取消当前任务**（确保后台任务终止）；② 若仍失败，换一个模型（如 Gemini 3 Flash / Claude）绕过当前模型流；③ 仍持续才考虑重启应用（从快捷方式/VBS 启动，见 [[42-反重力加载模型失败（Go后端不走系统代理）]]）。
- **不必紧张**：UI 的 9 次重试是应用自带退避机制；本次窗口约 29 分钟属“服务端短时波动 + 级联状态卡死”，非账号/额度问题（日志无 429/quota）。
- **若高频复现**（如连续多日多次）：在模型选择器固定其他可用模型，或等待 Antigravity 自更新（当前日志显示 2.40.0 自动更新机制运行中）后观察。
- **观察项**：`play.googleapis.com/log` 的遥测 EOF 与 `c.pki.goog` 的偶发证书类请求（见 FAQ 42）均属噪音，不处理。
- **附件**：[language_server.log](file:///C:/Users/asus/AppData/Roaming/Antigravity/logs/language_server.log)
