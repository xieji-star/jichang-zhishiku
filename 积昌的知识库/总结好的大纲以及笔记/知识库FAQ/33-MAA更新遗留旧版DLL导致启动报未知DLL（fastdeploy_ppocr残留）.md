---
title: "MAA 更新遗留旧版 DLL 导致启动报未知 DLL（fastdeploy_ppocr 残留）"
type: 知识库FAQ / 报错记录
date: 2026-11-20
created: 2026-11-20
updated: 2026-11-20
tags:
  - 报错记录
  - MAA
  - 明日方舟
  - 软件更新
  - DLL
  - 知识库FAQ
source: "按 [[MAA 6.22 版本更新说明]] 把 D:\\MAA 从 6.9.0 手动更新到 6.22.0 后，首次启动弹出未知 DLL 拦截对话框"
---

# 🧾 MAA 更新遗留旧版 DLL 导致启动报未知 DLL（fastdeploy_ppocr 残留）

> [!summary] 📊 报错统计速览（截至 2026-11-20）
> - **总事件数**：原始事件 **<span style="color:#e74c3c">1</span>** 次 + 复发 **<span style="color:#e74c3c">0</span>** 次
> - **根因拆分**：
>
> | 根因 | 台账累计 | 主要发生地 |
> |:---|:---:|:---|
> | 旧版遗留 DLL 触发 MAA 启动自检拦截 | 1 | MAA 6.22.0 首次启动 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

## 相关笔记

- [[MAA 6.22 版本更新说明]] — 本次更新的依据文档（卫戍协议第三期、作战日报、设置页拆分、文字识别升级）
- [[00-报错统计台账]] — 文件/环境类 F25 记录

## 索引

- 🧩 [[#1. 报错概况]] — 弹窗原文与首发现象
- 🔍 [[#2. 根因分析]] — 三层诊断定位到旧版残留 DLL
- 📊 [[#3. 诊断数据]] — 文件清单比对与上次更新失败证据
- 🛠️ [[#4. 修复过程]] — 备份、下载、覆盖、移出残留 DLL 的完整命令
- 🧱 [[#5. 遇到的问题]] — 上次自动更新失败、窗口句柄为 0 的误判
- ✅ [[#6. 验证结果]] — 版本号、公告页与配置迁移确认
- 📌 [[#7. 使用建议与遗留事项]] — 后续更新口径与可回收空间

## 1. 报错概况

按 [[MAA 6.22 版本更新说明]] 的指引，把 `D:\MAA`（便携版）从 **6.9.0** 手动更新到 **6.22.0**：下载官方 `MAA-v6.22.0-win-x64.zip`（294,969,951 字节）→ 解压 → `robocopy` 覆盖到 `D:\MAA`。覆盖过程零报错，`MAA.exe` 版本号已变为 6.22.0。

但**首次启动 MAA 时弹出模态错误对话框**：

```text
检测到 MAA 运行目录下存在未知 DLL 文件，可能导致 DLL 劫持或导致 MAA 无法启动。
请将 MAA 解压到一个独立的文件夹中，或移除不属于 MAA 的 DLL 文件。
fastdeploy_ppocr.dll
```

🔥 **<span style="color:#e74c3c">点「确定」后程序无法正常进入主界面</span>**，进程驻留内存但主窗口句柄为 0。

⚠️ **<span style="color:#e74c3c">这不是下载或覆盖失败</span>**：版本号、文件数量都正确，问题出在**目录里多了一个新版不再携带的旧文件**。

## 2. 根因分析

三层诊断结论如下：

| 层级 | 检查项 | 结果 | 判断 |
|:---|:---|:---|:---|
| 文件层 | `MAA.exe` 版本号 | 6.22.0（FileVersion / ProductVersion 均为 6.22.0） | ✅ 更新成功 |
| 文件层 | 目录内有无清单外 DLL | 存在 `fastdeploy_ppocr.dll`（564,736 字节，v6.9 遗留） | 🔥 **根因所在** |
| 环境层 | 进程与依赖 | MAA 进程正常拉起（约 170 MB）、无缺 DLL 报错 | ✅ 正常 |

💡 **<span style="color:#2980b9">MAA 启动自检机制：</span>** 新版权限校验会读取随包 `filelist.txt`（明文逐行文件清单），**运行目录下出现清单之外的 DLL 即视为潜在 DLL 劫持并拒绝启动**——这是安全特性，不是崩溃。

新版 6.22 的 OCR 已合并为 **`fastdeploy_ppocr_maa.dll`**，**`fastdeploy_ppocr.dll` 已被移除出包**；而旧版 6.9 安装目录里仍留着该文件，覆盖式更新不会删除「新版没有的文件」，于是被自检拦截。

⚠️ **<span style="color:#e74c3c">关键证据：</span>** 目录内还有 `pending-update-failure.txt`，内容正是 `Failed to move to backup: D:\MAA\fastdeploy_ppocr.dll`——**上一次内置自动更新就是卡在同一个文件上失败的**（当时 MAA 正在运行，该 DLL 被锁定无法移入 `.old`）。

## 3. 诊断数据

### 3.1 文件清单比对

以新版 `filelist.txt` 为基准（35 个顶层条目）逐文件比对 `D:\MAA` 根目录：

```text
清单应有顶层文件: 35 个
D:\MAA 中不在清单内的文件:
  filelist.txt            ← 清单自身不列入，正常
  MAA-v6.9.0-win-x64.zip  ← 上次更新遗留的旧安装包
  pending-update-failure.txt ← 上次更新失败标记
清单中但缺失的文件: 无
```

📊 **<span style="color:#e67e22">全目录递归扫描后，除 `.old/` 备份文件夹外，活动目录内没有任何新版清单外的 DLL/EXE——需要处理的只有根目录的 `fastdeploy_ppocr.dll`。</span>**

### 3.2 上次自动更新的失败证据

```text
pending-update-failure.txt（53 字节）:
Failed to move to backup: D:\MAA\fastdeploy_ppocr.dll
```

💡 **<span style="color:#2980b9">DLL（动态链接库）</span>**：Windows 程序运行时加载的共享库；MAA 的 OCR 识别引擎以 DLL 形式集成，被进程加载时文件会被加锁。

### 3.3 新旧安装包差异（关键项）

| 文件 | 6.9.0 | 6.22.0 |
|:---|:---:|:---:|
| `fastdeploy_ppocr.dll` | ✅ 有（564,736 B） | ❌ 已移除 |
| `fastdeploy_ppocr_maa.dll` | ✅ 有 | ✅ 有 |
| `onnxruntime_maa.dll`、`webgpu_dawn_maa.dll` | 有 / 无 | 有 / **新增**（WebGPU 推理后端） |
| `externals\` 目录（.NET 运行时等 263 项） | ❌ 无 | ✅ **新增** |
| `config\`、`data\` | 用户数据 | **不在包内**（覆盖不伤配置） |

## 4. 修复过程

### 4.1 更新前置备份（先备份后改动）

```powershell
robocopy "D:\MAA" "D:\MAA-backup-20261120" /E /XD ".old" "cache" `
  /XF "MAA-v6.9.0-win-x64.zip" /R:1 /W:1
```

- 备份体积 **411 MB**（排除 `.old` 与旧安装包），位于 `D:\MAA-backup-20261120`，可整体回滚。

### 4.2 下载与解压

```bash
# 系统代理 127.0.0.1:7897 下载官方包（境外站点走代理）
curl -L -x http://127.0.0.1:7897 -o "资料库/中间文件/压缩包/MAA-v6.22.0-win-x64.zip" \
  "https://github.com/MaaAssistantArknights/MaaAssistantArknights/releases/download/v6.22.0/MAA-v6.22.0-win-x64.zip"
```

```powershell
Expand-Archive -Path "...\MAA-v6.22.0-win-x64.zip" -DestinationPath "...\提取目录\MAA-v6.22.0" -Force
```

📌 **<span style="color:#2980b9">包结构要点：</span>** 压缩包根目录直接是程序文件，**不含 `config/`、`data/`**，因此整包覆盖天然保留用户配置（与「安装器会重置配置」不同）。

### 4.3 覆盖安装

```powershell
robocopy "D:\积昌的知识库\资料库\中间文件\提取目录\MAA-v6.22.0" "D:\MAA" /E /R:2 /W:2
```

结果：`robocopy exit=3`（已复制文件 + 目录存在额外文件，属正常码），`MAA.exe` 版本变为 **6.22.0**。

### 4.4 移出残留 DLL（修复本次报错）

```powershell
Stop-Process -Name "MAA" -Force
Move-Item "D:\MAA\fastdeploy_ppocr.dll" "D:\积昌的知识库\资料库\中间文件\备份\fastdeploy_ppocr.dll" -Force
```

💡 **<span style="color:#2980b9">为什么选择「移出」而不是「删除」：</span>** 移出到中间文件备份区可随时还原，也满足「不随意删除来历不明文件」的安全底线；确认新版运行稳定后再随中间文件清理规则处理。

### 4.5 重启验证

重新启动 `MAA.exe`，未知 DLL 弹窗不再出现，MAA 正常进入程序并自动弹出「公告」页。

## 5. 遇到的问题

1. **上次内置更新失败的根因与本次相同**：`pending-update-failure.txt` 显示上回自动更新就是「无法把 `fastdeploy_ppocr.dll` 移入备份」，当时 MAA 在运行、DLL 被锁定；这次手动覆盖同样没删它，才触发启动自检。
   🔥 **<span style="color:#e74c3c">教训：覆盖式更新不会删除新版已移除的文件，必须按 `filelist.txt` 做一次清单比对。</span>**
2. **窗口句柄为 0 的误判**：首次启动后 `Get-Process MAA` 显示进程存活、`MainWindowHandle = 0`，一度以为「窗口没起来」。截屏后才发现是**模态错误对话框挡住了初始化**——GUI 类问题**截屏是最快的确认手段**。
3. **控制台中文乱码**：`Get-Content resource/version.json` 默认按 GBK 解码，`卫戍协议:规程` 显示为乱码；加 `-Encoding UTF8` 后正常。🔹 **<span style="color:#2980b9">以 UTF-8 显式读取为准，不代表文件损坏。</span>**
4. **GitHub 官方包下载走代理**：境外发布资产经系统代理 127.0.0.1:7897 下载正常（与 [32-yt-dlp下载B站视频HTTP412（系统代理出口风控）] 的「国内站直连、境外站走代理」口径一致），281 MB 约 1 分钟完成。

## 6. 验证结果

- `MAA.exe`：**FileVersion 6.22.0 / ProductVersion 6.22.0**。
- `resource/version.json`（UTF-8 读取）：活动为 **卫戍协议:规程**，`last_updated: 2026-11-09`——与 [[MAA 6.22 版本更新说明]] 的「卫戍协议第三期适配」吻合。
- 启动后公告页首条即「**卫戍协议＊**」，正文写明：位置「小工具 → 牛杂 → 卫戍协议」、最低版本要求 **v6.22.0-beta.1**——与新功能介绍完全一致。
- 用户配置完好：`config/gui.json` 时间戳未变，并在新版中自动迁移为 `Configurations / Current / Global` 新结构，**全部任务配置（AutoRecruit、Fight、Infrast、Timer 等）保留**。
- 未知 DLL 弹窗不再出现，主窗口与公告页均正常显示。

✅ **<span style="color:#e74c3c">修复闭环：备份 → 下载 → 覆盖 → 清残留 → 启动 → 功能核对，全链路通过。</span>**

## 7. 使用建议与遗留事项

- **今后 MAA 更新口径**：固定采用「关进程 → 备份 → 解压官方 zip → robocopy 覆盖 → 按 `filelist.txt` 比对多余文件」五步，可同时规避「文件被锁」与「旧文件残留」两类坑。
- **可回收空间（约 597 MB，待用户决定是否删除）**：`D:\MAA\.old\`（约 335 MB，上次更新失败留下的备份）与 `D:\MAA\MAA-v6.9.0-win-x64.zip`（约 250 MB，旧安装包）。本次未擅自删除，确认新版稳定后可清理。
- **回滚点**：`D:\MAA-backup-20261120`（411 MB）为完整可运行备份，建议保留至少一周。
- **移出的旧 DLL**：`资料库/中间文件/备份/fastdeploy_ppocr.dll`，如无回滚需求可随中间文件清理。
- ⚠️ **<span style="color:#e74c3c">MAA 内置自动更新在「有旧版残留 DLL」环境下会连续失败</span>**——遇到 `pending-update-failure.txt` 时直接改手动覆盖流程，不必反复重试内置更新。
