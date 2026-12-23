---
title: "ChatGPT更新被运行中打包服务阻塞（MSIX 0x80073D02）"
type: 知识库 FAQ / 报错修复
date: 2026-12-15
created: 2026-12-15
updated: 2026-12-15
tags:
  - 报错修复
  - MSIX
  - 应用更新
  - 打包服务
  - WindowsApps
  - winget
source: "winget 升级输出（2026-12-15 13:13–13:18）+ Microsoft-Windows-AppXDeploymentServer/Operational 事件日志 + 实测进程/服务状态"
---

# 47-ChatGPT更新被运行中打包服务阻塞（MSIX 0x80073D02）

> [!summary] 📊 报错统计速览（截至 2026-12-15）
> ① 总事件数：**<span style="color:#e74c3c">原始事件 1 次 + 复发 0 次</span>**
> ② 根因拆分：
>
> | 根因 | 台账累计 | 主要发生地 |
> |---|---|---|
> | MSIX 应用更新被运行中的打包服务阻塞（0x80073D02） | 1（F42） | ChatGPT 桌面端 `OpenAI.Codex`（winget / AppX 部署） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!summary] 概要
> 2026-12-15 13:13 起，用 winget 把 ChatGPT 桌面端（MSIX 包 `OpenAI.Codex`）从 **26.1209.5187.0** 升级到 **26.1212.2500.0**：winget 反复输出「已成功安装。重启应用程序以完成升级。」，但 `Get-AppxPackage` 版本始终不变。事件日志揭示真相——新版包已完整暂存（Stage），但注册（Register）被 <span style="color:#e74c3c">**`0x80073D02`：无法安装，因为需要关闭以下应用**</span> 反复拒绝，源头是 **LocalSystem 身份运行的打包服务 `CodexSandboxService.OpenAI.Codex`**（二进制在旧包目录内、Auto 常驻），Windows 把该服务视为「活动服务」而中止部署。用户级停服务全部 Access denied；修复＝**提权脚本内 `sc.exe stop` 服务 → 立即 `winget upgrade` 走完整部署管道**（注册仅 1.2 s 成功），`Get-AppxPackage` 变为 26.1212.2500.0，服务自动指向新包，应用 9 个进程全部从新版本目录启动。

## 相关笔记

- [[46-DSH更新安装失败（MoveFileExW error 32 目录被占用）]] — 同日另一应用的「更新安装被运行中组件阻塞」案例（NSIS 安装器 MoveFileExW error 32，属 F41）；对照：更新前先彻底退出应用及其服务
- [[48-ChatGPT切换DeepSeek后仍报401 Missing bearer（配置未重启生效）]] — 同日把 ChatGPT（Codex 桌面端）路由到 DeepSeek 后，因改配置未重启导致运行时仍走 OpenAI 渠道、报 401 Missing bearer 的修复档案（属 F43）
- [[34-Windows软件批量卸载安装踩坑（NSIS静默失败-CEF截图-前台锁定-HKLM权限）]] — Windows 安装/卸载踩坑合集，含 `sc.exe stop/delete` 服务处置与 `Start-Process -Verb RunAs` 提权先例（同款手段）
- [[00-报错统计台账]] — 本类报错（F42）的统计来源

外部链接：

- [Microsoft AppX 部署问题诊断指引](https://go.microsoft.com/fwlink/?LinkId=235160) — 事件日志（ID 401）中给出的官方排查入口

## 索引

- 🧩 [[#报错概况]] — winget「假成功」与事件日志原文
- 🔍 [[#🧩 根本原因（三层诊断）]] — 活动服务阻塞部署的完整定位
- 📊 [[#📊 诊断数据]] — 版本、事件、进程与服务的实测
- 🛠️ [[#🛠️ 修复过程]] — 提权停服务 + winget 完整部署
- ⚙️ [[#⚙️ 技术栈]] — MSIX 部署管线、打包服务与版本
- ⚠️ [[#⚠️ 遇到的问题（踩坑）]] — 判别与操作易错点
- ✅ [[#✅ 验证结果]] — 更新前后对照
- 📌 [[#📌 使用建议与遗留事项]] — 以后怎么更新 ChatGPT

## 报错概况

升级命令（13:13、13:14、13:17 多次执行，非提权与提权环境均出现过）：

```text
winget upgrade --id OpenAI.ChatGPT --accept-source-agreements --accept-package-agreements --disable-interactivity
→ 已找到 ChatGPT [OpenAI.ChatGPT] 版本 26.1212.2500.0
→ 已成功验证安装程序哈希
→ 正在启动程序包安装...
→ 已成功安装（提示“重启应用程序以完成升级。”）
```

但紧随其后的检查始终不变：

```text
PS> Get-AppxPackage -Name 'OpenAI.Codex' | Select-Object Version
Version
-------
26.1209.5187.0
```

`Microsoft-Windows-AppXDeploymentServer/Operational` 事件日志给出真实失败原因（2026-12-15 13:13:44 / 13:14:58 两轮相同）：

```text
事件 404（错误）：程序包 OpenAI.Codex_26.1212.2500.0_x64__2p2nqsd0c76g0 的 AppX 部署操作失败，
              错误为 0x80073D02。此失败的具体错误文本是：错误 0x80073D02：无法安装，
              因为需要关闭以下应用：OpenAI.Codex_26.1209.5187.0_x64__2p2nqsd0c76g0。
事件 9641（详细）：0x80004004：由于存在活动服务 OpenAI.Codex_2p2nqsd0c76g0!App，因此中止了部署。
事件 638（信息）：程序包未更新，因为受影响的应用仍在运行。正在运行的应用数：
              {OpenAI.Codex_2p2nqsd0c76g0!App}，直接处理的程序包数：{旧版 新版本}，之前尝试次数: 1
```

尝试绕过时出现的次级报错（13:16:58，提权后直接注册清单）：

```text
Add-AppxPackage -Register FAILED: HRESULT 0x80073CF9 … 现在拒绝 AppxManifest.xml 的注册，
因为该清单(manifest)没有位于应用程序目录中。
```

## 🧩 根本原因（三层诊断）

- **文件层：不适用**——新版包本身完好且**已完整暂存**：`C:\Program Files\WindowsApps\OpenAI.Codex_26.1212.2500.0_x64__2p2nqsd0c76g0\` 内含 `app`、`AppxMetadata`、`assets`、`AppxManifest.xml`、`AppxBlockMap.xml`、`AppxSignature.p7x`、`resources*.pri` 等 10 项齐全（事件 613：Stage 总耗时 9.1 s）；winget 哈希校验通过。
- **环境层（主因）：旧包的打包服务仍在运行，阻塞注册**——`CodexSandboxService.OpenAI.Codex`（显示名即 “ChatGPT”，类型 `WIN32_PACKAGED_PROCESS`，**登录身份 LocalSystem，StartMode=Auto**，PID 40636，二进制路径 `…\OpenAI.Codex_26.1209.5187.0_x64__2p2nqsd0c76g0\app\resources\codex-windows-sandbox-service.exe`）。MSIX 更新（Register）要求旧包的所有 AUMID 均不活跃，而该服务属于旧包的活动组件——<span style="color:#e74c3c">**即使 ChatGPT 用户进程全部退出（实测 0 个进程），部署仍因「活动服务」被中止**</span>。用户级 `Stop-Service`/`sc.exe stop` 因 LocalSystem 权限全部失败（Access denied，错误 5）。
- **触发层：** ChatGPT 桌面端把沙箱辅助服务注册为**常驻自动服务**（Auto 启动、随系统运行），因此「关闭应用窗口」≠「包不活跃」；每次 winget 升级都撞上同一占用，且 winget 把部署请求交付后未核验实际注册版本，向用户报出「已成功安装」的假成功提示。

## 📊 诊断数据

| 检查项 | 实测结果 | 判定 |
|---|---|---|
| 旧版本 | `Get-AppxPackage` → 26.1209.5187.0（Status Ok） | <span style="color:#2980b9">信息项</span> |
| 目标版本（winget） | 26.1212.2500.0（哈希校验通过） | <span style="color:#2980b9">信息项</span> |
| winget 结果提示 | 两次以上「已成功安装。重启应用程序以完成升级。」 | <span style="color:#e67e22">假成功（版本未变）</span> |
| 新版暂存状态 | WindowsApps 目录存在、清单齐全（Stage 9.1 s） | <span style="color:#27ae60">已完整暂存</span> |
| 事件 638 / 9641 / 419 / 404 | 「活动服务 OpenAI.Codex_2p2nqsd0c76g0!App」「中止部署」 | <span style="color:#e74c3c">部署被阻塞</span> |
| ChatGPT 用户进程 | 全杀后 0 个 | <span style="color:#27ae60">已排除</span> |
| 服务 `CodexSandboxService.OpenAI.Codex` | Running / LocalSystem / Auto / 旧包内 exe | <span style="color:#e74c3c">占用来源</span> |
| 用户级停服务 | `Stop-Service -Force` 无效；`sc.exe stop` → Access denied（5） | <span style="color:#e74c3c">需提权</span> |
| 提权停服务 | STOP_PENDING → Stopped（约 1 s） | <span style="color:#27ae60">可停</span> |
| 提权直注册清单 | `Add-AppxPackage -Register <WindowsApps 清单>` → 0x80073CF9 | <span style="color:#e74c3c">路径被拒</span> |
| 提权停服务 + winget | 部署成功，Register 总耗时 1219 ms（事件 400） | <span style="color:#27ae60">成功路径</span> |
| 服务路径（更新后） | 指向新包 `…26.1212.2500.0…\app\resources\codex-windows-sandbox-service.exe` | <span style="color:#27ae60">已切换</span> |

## 🛠️ 修复过程

1. **识别假成功**：winget 报「已成功安装」但 `Get-AppxPackage` 版本不变 → 转向 `Microsoft-Windows-AppXDeploymentServer/Operational` 事件日志。
2. **还原部署链**：事件 854（待处理 URI 指向新版清单）→ 603（`RegisterByPackageFullName` 启动）→ 9645（`GetActiveAumidsInPackage` 查旧包活动 AUMID）→ **9641「存在活动服务 OpenAI.Codex_2p2nqsd0c76g0!App」** → 419/404（0x80073D02 失败）。
3. **排除应用进程**：全杀 `ChatGPT.exe`（复查 0 个）后再跑 winget —— 仍失败，证明阻塞者是服务而非用户进程。
4. **用户级停服务检验**：`Stop-Service` 静默无效、`sc.exe stop CodexSandboxService.OpenAI.Codex` 报 `OpenService FAILED 5: Access is denied.`（服务以 LocalSystem 运行，故失败）。
5. **提权 v1（失败路径）**：`Start-Process powershell -Verb RunAs` 执行脚本：`sc.exe stop` 服务（STOP_PENDING→Stopped）→ `Add-AppxPackage -Register 'C:\Program Files\WindowsApps\OpenAI.Codex_26.1212.2500.0_x64__2p2nqsd0c76g0\AppxManifest.xml'` → 报 `<span style="color:#e74c3c">0x80073CF9</span>`（拒绝按清单路径注册），版本未变，脚本末尾服务又被拉起。
6. **提权 v2（成功路径）**：同一提权脚本内改为「停服务 → 立即 `winget upgrade` → 轮询验证 → 按需重启服务」：停服务后 winget 走**完整部署管道**（RegisterByPackageFullName），仅 1.2 s 注册成功（事件 400；事件 472：旧包目录被移入 `WindowsApps\Deleted\`）；3 秒轮询第一次即读到 26.1212.2500.0。
7. **启动验证**：`Start-Process 'shell:AppsFolder\OpenAI.Codex_2p2nqsd0c76g0!App'` → 9 个 `ChatGPT.exe` 进程，Path 全部为 `…OpenAI.Codex_26.1212.2500.0_x64__2p2nqsd0c76g0\app\ChatGPT.exe`。

关键命令留档：

```powershell
# 1) 先看部署事件日志定位阻塞项（错误 404/419/638/9641 是关键行）
Get-WinEvent -LogName 'Microsoft-Windows-AppXDeploymentServer/Operational' -MaxEvents 25

# 2) 查服务归属（LocalSystem → 用户级停不掉）
Get-CimInstance Win32_Service -Filter "Name='CodexSandboxService.OpenAI.Codex'" |
  Select-Object Name, State, StartMode, ProcessId, StartName, PathName

# 3) 提权脚本核心（经 Start-Process powershell -Verb RunAs 运行）：
sc.exe stop CodexSandboxService.OpenAI.Codex        # 期望 STOP_PENDING → Stopped
winget upgrade --id OpenAI.ChatGPT --accept-source-agreements --accept-package-agreements --disable-interactivity
Get-AppxPackage -Name OpenAI.Codex | Select-Object Version   # 期望 26.1212.2500.0
sc.exe start CodexSandboxService.OpenAI.Codex        # 部署后服务一般自动恢复 Running，按需兜底

# 4) 启动并验证进程路径
Start-Process 'shell:AppsFolder\OpenAI.Codex_2p2nqsd0c76g0!App'
Get-Process ChatGPT | Select-Object -First 3 Id, Path
```

> ⚠️ `Add-AppxPackage -Register <C:\Program Files\WindowsApps\...\AppxManifest.xml>` 在本案例中**不可用**（0x80073CF9：清单“没有位于应用程序目录中”的拒注册语义）；正确路线是让 winget/Store 执行完整部署管道。

## ⚙️ 技术栈

- **ChatGPT 桌面端（MSIX 应用包）**：包名 `OpenAI.Codex`，PFN（包家族名）`OpenAI.Codex_2p2nqsd0c76g0`，AUMID `OpenAI.Codex_2p2nqsd0c76g0!App`；per-user 注册（用户 SID `S-1-5-21-…-1001`）
- **版本**：`26.1209.5187.0` → **`26.1212.2500.0`**（安装目录 `C:\Program Files\WindowsApps\OpenAI.Codex_26.1212.2500.0_x64__2p2nqsd0c76g0\`）
- **部署管线**：AppX Deployment Server（`AppXDeploymentServer/Operational` 事件日志；Stage → Register；`RegisterByPackageFullName`）
- **升级入口**：winget `OpenAI.ChatGPT`（MSIX/Store 通道，`--disable-interactivity` 静默）
- **打包服务**：`CodexSandboxService.OpenAI.Codex`（`WIN32_PACKAGED_PROCESS`，LocalSystem，Auto；二进制 `app\resources\codex-windows-sandbox-service.exe`）

## ⚠️ 遇到的问题（踩坑）

1. **winget 的「已成功安装」是假成功**：MSIX 升级里 winget 只负责把部署请求交给 AppX Deployment Server，未核验最终注册版本；<span style="color:#e67e22">版本没变时必须查 `AppXDeploymentServer/Operational` 事件日志</span>，不要被提示文案骗过。
2. **「关了应用」≠「包不活跃」**：打包服务（LocalSystem）独立于用户进程存活；事件 9641 明说阻塞的是「活动**服务**」。杀光 `ChatGPT.exe` 并不能让部署通过。
3. **用户级停不掉 LocalSystem 服务**：`Stop-Service -Force` 静默无效、`sc.exe stop` 报 `Access denied（错误 5）`——必须 `Start-Process powershell -Verb RunAs` 提权（同 [[34-Windows软件批量卸载安装踩坑（NSIS静默失败-CEF截图-前台锁定-HKLM权限）]] 的提权先例）。
4. **停服务后直接注册 WindowsApps 清单会撞 0x80073CF9**：`Add-AppxPackage -Register` 对“直接指向 WindowsApps 内清单”的操作被拒（清单“没有位于应用程序目录中”）；应改用 winget/Store 走完整部署管道。
5. **部署窗口要抢**：服务 StartMode=Auto，一旦注册失败、任何重启动作都会把它拉回来；停止、升级、验证应在**同一次提权脚本**里一气呵成。
6. **失败不烧流量**：新版包在首次尝试时已完整 Stage 到 WindowsApps（9.1 s），后续重试无需重新下载，直接进入注册环节。

## ✅ 验证结果

| 指标 | 更新前 | 更新后 |
|---|---|---|
| `Get-AppxPackage` 版本 | 26.1209.5187.0 | <span style="color:#27ae60">26.1212.2500.0（Status Ok）</span> |
| InstallLocation | `…OpenAI.Codex_26.1209.5187.0…` | <span style="color:#27ae60">`…OpenAI.Codex_26.1212.2500.0…`</span> |
| 部署事件 | 13:13:44 / 13:14:58 连续 404+419（0x80073D02） | <span style="color:#27ae60">13:17:54 事件 400「Register 操作已成功完成」</span> |
| Register 耗时 | —（反复失败） | <span style="color:#27ae60">1219 ms</span> |
| 旧包目录 | WindowsApps 内活动目录 | <span style="color:#2980b9">已移入 `WindowsApps\Deleted\`（系统自动清理）</span> |
| 服务路径 | 旧包 `codex-windows-sandbox-service.exe` | <span style="color:#27ae60">新包同名路径，Running</span> |
| 应用启动 | — | <span style="color:#27ae60">9 进程全部从新包 `ChatGPT.exe` 加载</span> |

## 📌 使用建议与遗留事项

- **以后更新 ChatGPT**：先在**管理员** PowerShell 中 `sc.exe stop CodexSandboxService.OpenAI.Codex`，再 `winget upgrade --id OpenAI.ChatGPT`；完成后服务会自动随新包恢复运行。若懒得手动，直接照本文「修复过程」第 6 步的提权脚本模板执行。
- **再遇到「winget 说成功但版本没变」**：第一时间查 `Get-WinEvent -LogName 'Microsoft-Windows-AppXDeploymentServer/Operational'`，按错误码（0x80073D02＝有应用/服务在运行；0x80073CF9＝清单注册路径不合法）对症处置。
- **观察项**：事件 493「`WindowsApps\Deleted` 下有 1 个文件无法删除」属系统清理噪音（本次涉及 Windows Terminal 的 Cascadia 字体），与 ChatGPT 更新无关，无需处理。
- **附件**：[提权修复执行日志](file:///D:/积昌的知识库/资料库/中间文件/日志/_chatgpt_msix_fix2.log) · [首次提权尝试日志（0x80073CF9）](file:///D:/积昌的知识库/资料库/中间文件/日志/_chatgpt_msix_fix.log)
