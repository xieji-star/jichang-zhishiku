---
title: "DSH更新安装失败（MoveFileExW error 32 安装目录被占用）"
type: 知识库 FAQ / 报错修复
date: 2026-12-15
created: 2026-12-15
updated: 2026-12-15
tags:
  - 报错修复
  - DeepSeek Harness
  - 软件更新
  - 文件占用
  - Electron
source: "electron-updater installer-logs（directory-failure-20261215-12/13*.log）+ pending/update-info.json + 官方 stable.yml（2026-12-15 13:07）"
---

# 46-DSH更新安装失败（MoveFileExW error 32 目录被占用）

> [!summary] 📊 报错统计速览（截至 2026-12-15）
> ① 总事件数：**<span style="color:#e74c3c">原始事件 1 次 + 复发 0 次</span>**
> ② 根因拆分：
>
> | 根因 | 台账累计 | 主要发生地 |
> |---|---|---|
> | 应用自更新安装失败（安装目录被运行中进程占用，MoveFileExW error 32） | 1（F41） | DSH（DeepSeek Harness）electron-updater / NSIS 安装器 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!summary] 概要
> 2026-12-15 00:46，DSH 自动下载新版 **0.3.0-rc.2**（312,603,688 B，sha512 与官方 `stable.yml` 完全一致）。12:59–13:02 应用先后 4 次尝试安装，全部失败：安装器需把 `E:\Programs\DeepSeekHarness` 重命名为 `DeepSeekHarness.old-{GUID}` 再替换，但 <span style="color:#e74c3c">**5 个 DSH 进程正在运行、目录被占用**</span>，`MoveFileExW` 报 `Windows error: 32（另一个程序正在使用此文件）`，备份重试 10 次全部失败。修复＝**完全退出 DSH（含托盘/子进程）→ 手动运行 updater 的 `installer.exe /S`**（退出码 0），版本从 **0.2.2-rc.5 → 0.3.0-rc.2**，注册表同步、启动无崩溃、无 `.old-*` 残留。

## 相关笔记

- [[00-报错统计台账]] — 本类报错（F41）的统计来源
- [[34-Windows软件批量卸载安装踩坑（NSIS静默失败-CEF截图-前台锁定-HKLM权限）]] — Windows 安装器/NSIS 踩坑合集（静默参数、进程占用、权限），同类经验对照
- [[45-反重力Agent流式请求被反复EOF切断（Model unavailable重试循环）]] — 另一应用的「更新/连接类」故障档案（12-14），可对照“先看日志再动手”的排查口径
- [[47-ChatGPT更新被运行中打包服务阻塞（MSIX 0x80073D02）]] — 同日另一「更新安装被运行中组件阻塞」案例（ChatGPT MSIX 部署 0x80073D02 / 打包服务），对照：更新前先彻底退出应用及其服务

## 索引

- 🧩 [[#报错概况]] — directory-failure 日志原文
- 🔍 [[#🧩 根本原因（三层诊断）]] — 目录占用链的完整定位
- 📊 [[#📊 诊断数据]] — 版本、哈希、进程与日志实测
- 🛠️ [[#🛠️ 修复过程]] — 关进程 + 手动安装器
- ⚙️ [[#⚙️ 技术栈]] — 更新器、安装器与更新源
- ⚠️ [[#⚠️ 遇到的问题（踩坑）]] — 判别与操作易错点
- ✅ [[#✅ 验证结果]] — 安装前后对照
- 📌 [[#📌 使用建议与遗留事项]] — 破甲版适配与缓存清理

## 报错概况

`C:\Users\asus\AppData\Local\@deepseek-aidsh-desktop-updater\installer-logs\` 下 4 份 `directory-failure-20261215-12/13*.log`（582 B/份，内容一致）：

```text
Operation: MoveFileExW
Windows error: 32 (另一个程序正在使用此文件，进程无法访问。)
Source: E:\Programs\DeepSeekHarness
Destination: E:\Programs\DeepSeekHarness.old-{55BB3B24-9AB2-4632-BD94-92C982AFBFD1}
Restoration error: 0
Time: 2026-12-15 13:02:17
Windows: 10.0.22631
Attempts:
backup: Windows error: 32
backup: Windows error: 32
...（共 10 次）
```

对应 `pending\update-info.json`：

```json
{"fileName":"deepseek-harness-0.3.0-rc.2-win-x64.exe","sha512":"NZ65rWC/sdicOeSLc57jshUH9ELEtakAJBkWCgR9IoEXKX/8ovks6DuJlNZ7UOp+ASKtGMRp5a4mC5FLKUQISw==","isAdminRightsRequired":false}
```

<span style="color:#e67e22">注：日志文件带 UTF-8 BOM，`cat` 输出首字符显示为乱码（`﻿`），不影响判读。</span>

## 🧩 根本原因（三层诊断）

- **文件层：不适用**——安装包本身完好：大小 312,603,688 B、sha512 与官方清单一致、`installer.exe` 与 pending 包 MD5 相同（`b77388b02c6c2f641c5916193860edf7`）。
- **环境层（主因）：安装目录被运行中的 DSH 进程占用**——Electron 应用自更新采用 NSIS 安装器的「备份-替换」流程：先把旧目录整体改名（`MoveFileExW`）为 `DeepSeekHarness.old-{GUID}`，再装新目录。当时 **5 个 `DeepSeek Harness.exe` 进程正在运行**（主进程+GPU+渲染+utility，含托盘常驻），目录内 exe/dll 被独占句柄，<span style="color:#e74c3c">**目录级重命名被 Windows 拒绝（error 32），安装器重试 10 次均失败**</span>；应用自身没有在安装前强制退出全部子进程。
- **触发层：** 12-15 00:46 自动更新下载完成 → 12:59、13:00、13:01、13:02 四次安装触发（间隔约 15–75 秒，疑似应用自动重试）全部命中同一占用；此后不再自动重试，更新停在「已下载未安装」状态。

## 📊 诊断数据

| 检查项 | 实测结果 | 判定 |
|---|---|---|
| 当前旧版本 | exe FileVersion `0.2.2-rc.5`（2026-11-18 构建） | <span style="color:#2980b9">信息项</span> |
| 更新包 | `pending\deepseek-harness-0.3.0-rc.2-win-x64.exe` 312,603,688 B | <span style="color:#27ae60">已下载完整</span> |
| 包完整性 | sha512 与官方 `stable.yml` 一致；installer.exe 与包 MD5 相同 | <span style="color:#27ae60">校验通过</span> |
| 官方 stable 通道 | `download.deepseek.com/dsh-desk/feeds/win-x64/stable.yml` → `version: 0.3.0-rc.2`（releaseDate 2026-12-14T07:47Z，staging 100%） | <span style="color:#27ae60">0.3.0-rc.2 即最新</span> |
| 安装失败日志 | 4 份 directory-failure，`Windows error: 32`，backup 重试 10 次全败 | <span style="color:#e74c3c">目录被占用</span> |
| 运行时进程 | 5 个 `DeepSeek Harness.exe`（安装时） | <span style="color:#e74c3c">占用来源</span> |
| 注册表安装记录 | `DisplayName=DeepSeek Harness`、`InstallLocation=E:\Programs\DeepSeekHarness`、`/currentuser` | <span style="color:#2980b9">per-user 安装</span> |
| 安装器权限要求 | `isAdminRightsRequired: false` | <span style="color:#27ae60">无需提权</span> |

## 🛠️ 修复过程

1. **定位更新状态**：查 updater 缓存 `%LOCALAPPDATA%\@deepseek-aidsh-desktop-updater` → `pending\` 已有 0.3.0-rc.2 完整包 + `update-info.json`；`installer-logs\` 4 份 directory-failure 指明占用失败。
2. **复核官方最新版**：直连 `https://download.deepseek.com/dsh-desk/feeds/win-x64/stable.yml`（`latest.yml` 为 404、`stable.yml` 为 200——electron-updater generic 源按 channel 命名清单）→ 新版号、大小、sha512 与本地 pending 包逐一吻合。
3. **关闭 DSH**：`Get-Process 'DeepSeek Harness'` 共 5 个 → 先 `CloseMainWindow()` 优雅关闭（4 秒后仍存活）→ `Stop-Process -Force` 全杀，复查剩余 0；确认无其它进程占用安装目录（`Win32_Process` 按 `ExecutablePath like E:\Programs\DeepSeekHarness*` 过滤为空）。
4. **手动运行安装器**：`Start-Process 'C:\Users\asus\AppData\Local\@deepseek-aidsh-desktop-updater\installer.exe' -ArgumentList '/S' -Wait` → **退出码 0**（NSIS 静默，per-user 升级自动装回原目录，无需管理员）。
5. **启动新版**：`Start-Process 'E:\Programs\DeepSeekHarness\DeepSeek Harness.exe'` → 5 进程正常、无 Crashpad 报告。

关键命令留档：

```powershell
# 1) 关闭全部 DSH 进程（优雅失败则强制）
$procs = Get-Process -Name 'DeepSeek Harness' -ErrorAction SilentlyContinue
$procs | ForEach-Object { $_.CloseMainWindow() | Out-Null }; Start-Sleep -Seconds 4
Get-Process -Name 'DeepSeek Harness' -ErrorAction SilentlyContinue | Stop-Process -Force

# 2) 静默运行已下载的官方安装器（-Wait 等待完成并取退出码）
$p = Start-Process 'C:\Users\asus\AppData\Local\@deepseek-aidsh-desktop-updater\installer.exe' -ArgumentList '/S' -PassThru -Wait
$p.ExitCode   # 期望 0

# 3) 验证版本并启动
(Get-Item 'E:\Programs\DeepSeekHarness\DeepSeek Harness.exe').VersionInfo.FileVersion   # 期望 0.3.0-rc.2
Start-Process 'E:\Programs\DeepSeekHarness\DeepSeek Harness.exe'
```

## ⚙️ 技术栈

- **DSH（DeepSeek Harness）桌面端**：Electron 应用（`@deepseek-ai/dsh-desktop`），安装于 `E:\Programs\DeepSeekHarness`，**per-user 安装**（卸载串 `/currentuser`，无需管理员）
- **版本**：`0.2.2-rc.5` → **`0.3.0-rc.2`**（构建 2026-12-14 15:46，Electron `version` 文件 7）
- **更新器**：`electron-updater ^6.8.9`（generic provider）
- **更新通道/源**：channel `stable`；feed `https://download.deepseek.com/dsh-desk/feeds/win-x64/stable.yml`（腾讯 COS 承载；`latest.yml` 不存在，按通道名取清单）
- **安装器**：NSIS（静默参数 `/S`，升级时按注册表 `InstallLocation` 覆盖原目录）
- **缓存目录**：`%LOCALAPPDATA%\@deepseek-aidsh-desktop-updater\`（`pending\` 存已下载包与 `update-info.json`，`installer-logs\` 存失败日志）

## ⚠️ 遇到的问题（踩坑）

1. **应用自更新没把「目录占用」变成可见错误**：UI 侧无显著提示，失败细节只落在 `installer-logs\directory-failure-*.log`；<span style="color:#e67e22">排查更新问题时先翻这个目录</span>。
2. **`MoveFileExW error 32` 的语义**：不是权限问题（无需管理员），而是**目录/文件被独占句柄占用**——对 Electron 应用必须连同托盘、GPU、utility 子进程一起退出（按进程名全杀即可，本例 5 个同名进程）。
3. **`latest.yml` 探测会误判**：该 feed 只有 `stable.yml`（按 `app-update.yml` 的 `channel: stable` 命名），`latest.yml` 在 COS 上返回 `NoSuchKey`（404）——<span style="color:#2980b9">别据此认定“更新源失效”</span>。
4. **注册表 DisplayName 是 `DeepSeek Harness`**：用 `DSH|dsh` 正则在卸载注册表里**搜不到**（先搜“DSH”得出“未安装”的错误结论），要按全名或 `DeepSeek` 匹配。
5. **更新会整目录替换**：用户对安装目录的自定义改造（本例 `dsh-purge` 破甲包：解包 `resources\app` + 换走 `app.asar`）在升级后**全部还原为官方密封包**（新 `app.asar` 244.5 MB）；`.dsh` 配置目录与 `D:\Programs\dsh-*` 插件**不受影响**。
6. **失败日志带 BOM**：`directory-failure-*.log` 开头为 `﻿`，终端直接 `cat` 首字符乱码，读内容不受影响。

## ✅ 验证结果

| 指标 | 更新前 | 更新后 |
|---|---|---|
| exe FileVersion | 0.2.2-rc.5 | <span style="color:#27ae60">0.3.0-rc.2</span> |
| 注册表 DisplayVersion | 0.2.2-rc.5 | <span style="color:#27ae60">0.3.0-rc.2</span> |
| `resources\` 结构 | 解包 `app` 目录 + `app.asar.purge-bak`（破甲态） | <span style="color:#2980b9">官方密封包 `app.asar`（244,547,552 B）</span> |
| 安装器退出码 | —（4 次 directory-failure） | <span style="color:#27ae60">0</span> |
| 启动后进程 | —（修复时全杀 0 个） | <span style="color:#27ae60">5 个正常（13:10:00 启动）</span> |
| 崩溃报告 | — | <span style="color:#27ae60">近 1 小时 0 条</span> |
| 旧目录残留 | — | <span style="color:#27ae60">无 `.old-*` 目录</span> |

## 📌 使用建议与遗留事项

- **以后更新 DSH**：先**完全退出**（含托盘）再让应用内更新；若又出现“下载了但装不上”，直接去 `installer-logs` 看失败原因，按本文档「关进程 → `installer.exe /S`」手动完成。
- **破甲版（dsh-purge）需要重新适配**：0.3.0-rc.2 是官方密封包，旧破甲补丁（针对 0.2.2 的 82 条宿主补丁）未自动应用。用户开始菜单/桌面快捷方式仍指向 `启动DSH破甲版.cmd`；guard 启动时会解包新 asar 并尝试重打补丁，<span style="color:#e67e22">若补丁与 0.3.0 代码不兼容，`swapAsar` 会以 `app_not_clean(refuse-swap)` 保护性拒绝换走 asar</span>，需按 `guard.log` 的 `failed=` 列表逐条适配后再启用破甲。本次为避免不确定副作用，验证启动采用**官方原版**，破甲适配待用户决定后再做。
- **缓存清理（可选）**：`%LOCALAPPDATA%\@deepseek-aidsh-desktop-updater\pending\` 内 312 MB 旧安装包与 blockmap 已无用途，可删除（应用也会在下次更新时自行覆盖管理）；`D:\Programs\DeepSeekHarness.old-*` 无残留。
- **观察项**：新版首次启动后留意自定义插件（`D:\Programs\dsh-arknights-yanglao` / `dsh-bili-whale` / `dsh-video-coursemap`）与 `.dsh` 技能是否加载正常；如插件因 0.3.0 API 变化失效，按各插件仓库说明升级。
