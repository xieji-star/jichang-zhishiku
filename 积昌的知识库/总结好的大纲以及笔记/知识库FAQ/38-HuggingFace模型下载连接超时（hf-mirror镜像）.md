---
title: "HuggingFace 模型下载连接超时（hf-mirror 镜像）"
type: 知识库FAQ / 报错记录
date: 2026-12-05
created: 2026-12-05
updated: 2026-12-05
tags:
  - 报错记录
  - HuggingFace
  - hf-mirror
  - faster-whisper
  - 知识库FAQ
source: "整理「45 篇短文搞定 3500 词」第 30 篇（BV1rJcUzoEHA，无字幕）时，faster-whisper 自动下载 medium 模型报连接超时"
---

# 🧾 HuggingFace 模型下载连接超时（hf-mirror 镜像）

> [!summary] 📊 报错统计速览（截至 2026-12-05）
> - **总事件数**：原始事件 **<span style="color:#e74c3c">1</span>** 次 + 复发 **<span style="color:#e74c3c">0</span>** 次
> - **根因拆分**：
>
> | 根因 | 台账累计 | 主要发生地 |
> |:---|:---:|:---|
> | HuggingFace 直连 huggingface.co 超时（境内网络不可达） | 1 | faster-whisper 自动下载 medium 模型 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

## 相关笔记

- [[资料库/中间文件/英语笔记/进度|英语笔记批量整理进度]] — 本次报错发生在准备第 30 篇本地 ASR（自动语音识别）转写的阶段
- [[00-报错统计台账]] — 网络/代理类 N23 记录

## 索引

- 🧩 [[#1. 报错概况]] — ConnectTimeout 与 LocalEntryNotFoundError 原文
- 🔍 [[#2. 根因分析]] — 三层诊断定位到境内直连 HuggingFace 超时
- 📊 [[#3. 诊断数据]] — 报错栈、缓存目录与模型体积
- 🛠️ [[#4. 修复过程]] — HF_ENDPOINT 镜像端点命令与永久写法
- 🧱 [[#5. 遇到的问题]] — 后台任务输出读取、符号链接警告等踩坑
- ✅ [[#6. 验证结果]] — 模型加载成功与缓存落地确认
- 📌 [[#7. 使用建议与遗留事项]] — HuggingFace 下载的固定口径

## 1. 报错概况

整理「45 篇短文搞定 3500 词」时，第 22、30 篇 B 站视频没有官方字幕，需要改用 **faster-whisper**（基于 CTranslate2 的本地语音识别库）在本地做 ASR 转写。首次运行转写脚本时，faster-whisper 会按模型名 `Systran/faster-whisper-medium` 自动从 **HuggingFace Hub**（模型托管平台，默认域名 `huggingface.co`）下载 **medium 模型**（约 1.5 GB）。

等待一段时间后，后台任务以**退出码 1**结束，报错原文（节选）：

```text
httpx.ConnectTimeout: [WinError 10060] 由于连接方在一段时间后没有正确答复
或连接的主机没有反应，连接尝试失败。

huggingface_hub.errors.LocalEntryNotFoundError: An error happened while
trying to locate the file on the Hub and we cannot find the requested files
in the local cache. Please check your connection and try again or make sure
your Internet connection is working.
```

🔥 **<span style="color:#e74c3c">报错发生在"定位模型文件"阶段（下载/缓存环节），尚未进入模型加载与推理</span>**，说明不是 CUDA（显卡计算框架）、显存或依赖版本问题，而是**模型文件没能从网络取回**。

## 2. 根因分析

三层诊断结论如下：

| 层级 | 检查项 | 结果 | 判断 |
|:---|:---|:---|:---|
| 文件层 | 模型仓库名 `Systran/faster-whisper-medium` 是否有效 | 仓库名标准、模型真实存在（约 1.5 GB） | ✅ 正常 |
| 环境层 | faster-whisper / torch / CUDA 是否可用 | 依赖齐备，Python 3.13 环境；此前仅缺模型文件 | ✅ 正常 |
| 网络层 | 能否访问 `huggingface.co` | **直连超时（WinError 10060）** | 🔥 **根因所在** |

💡 **<span style="color:#2980b9">关键证据：</span>** `LocalEntryNotFoundError` 的完整语义是——先在本地缓存找模型文件，**没找到**；再去 Hub 下载，**连接失败**。前半句证明"本地没有缓存"，后半句证明"网络取不回文件"。

⚠️ **<span style="color:#e74c3c">根因：境内网络直连 huggingface.co 被阻断/超时（GFW 环境下的典型现象），huggingface_hub 默认端点不可达，模型文件下载失败。</span>** 与代理软件状态无关——这是 HuggingFace 域名的链路问题，单纯重试不会成功。

## 3. 诊断数据

### 3.1 报错栈特征

```text
File "...\huggingface_hub\file_download.py", line 129 ...
  warnings.warn(message)
httpx.ConnectTimeout: [WinError 10060] ...
huggingface_hub.errors.LocalEntryNotFoundError ...
```

📊 **<span style="color:#e67e22">`WinError 10060` 是 Windows 的 TCP 连接超时错误码</span>**（连接方一段时间内无应答），与"域名解析失败""证书错误"不同，指向的是**连接被静默丢弃**——常见的墙外链路特征。

### 3.2 缓存目录与模型体积

镜像下载成功后，模型落盘于：

```text
C:\Users\asus\.cache\huggingface\hub\models--Systran--faster-whisper-medium
└── snapshots\08e178d48790749d25932bbc082711ddcfdfbc4f\...
```

- 总体积：**1.5 GB**（medium 模型）
- 验证方式：`du -sh` 统计 + 实际加载测试

### 3.3 符号链接警告（无害）

下载成功后 huggingface_hub 打印警告：

```text
UserWarning: `huggingface_hub` cache-system uses symlinks by default ...
but your machine does not support them in C:\Users\asus\.cache\huggingface\hub\
Caching files will still work but in a degraded version that might require
more space on your disk.
```

⚠️ **<span style="color:#e67e22">Windows 未开启开发者模式时无法创建符号链接，缓存会退化为"复制"模式、多占少量磁盘</span>**，不影响功能；可用 `HF_HUB_DISABLE_SYMLINKS_WARNING=1` 关闭该提示。

### 3.4 流量配额提示（信息性）

本次后台输出首行出现 HuggingFace 的流量提示：

```text
You have used a large amount of egress over the last 30 days. To protect our
platform health, once you reach your account's max quota, your downloads will
be throttled or blocked.
```

📌 **<span style="color:#2980b9">这是平台侧的配额告知，不是本次报错的原因</span>**；本次镜像下载正常完成。后续大量下载模型时需留意配额与磁盘空间。

## 4. 修复过程

### 4.1 切换 HuggingFace 镜像端点

设置环境变量 `HF_ENDPOINT`（huggingface_hub 官方支持的镜像端点变量），指向国内镜像 **hf-mirror.com**，然后重跑同一转写/下载命令：

```bash
HF_ENDPOINT=https://hf-mirror.com python transcribe.py
```

PowerShell 写法：

```powershell
$env:HF_ENDPOINT = "https://hf-mirror.com"
python transcribe.py
```

### 4.2 后台执行与结果

镜像端点下后台任务**退出码 0**，输出末尾：

```text
medium model loaded OK
```

🔥 **<span style="color:#e74c3c">仅改端点、未重装任何依赖、未调整代理，问题即解决</span>**——反向印证根因为"直连域名不可达"。

### 4.3 永久生效（可选）

若希望以后所有 HuggingFace 下载都自动走镜像，可写入用户级环境变量：

```powershell
[Environment]::SetEnvironmentVariable('HF_ENDPOINT','https://hf-mirror.com','User')
```

对 `transformers`、`diffusers`、`sentence-transformers`、`huggingface-cli` 等所有依赖 huggingface_hub 的工具同样生效。

## 5. 遇到的问题

1. **后台任务完成后 `TaskOutput` 报 "No task found with ID"**：任务其实已正常结束，直接读取任务输出文件（`C:\Users\asus\AppData\Local\Temp\claude\...\tasks\bd3fqpa7k.output`）即可看到 `medium model loaded OK`。💡 **<span style="color:#2980b9">判断后台任务成败应以输出文件与退出码为准，不要被工具层的"找不到任务"误导。</span>**
2. **首次失败后不要盲目重试**：`WinError 10060` 是链路级超时，原样重跑仍会失败；要么换镜像端点，要么确认代理对 `huggingface.co` 生效后再试。
3. **符号链接警告容易误判为失败**：该警告出现在下载过程中而非报错，看到 `UserWarning` 不必中断任务。
4. **控制台中文乱码**：Windows 控制台 GBK 编码下 Python 打印中文可能乱码，脚本内已按知识库惯例加 `sys.stdout.reconfigure(encoding="utf-8")`，不影响落盘文件。

## 6. 验证结果

- `HF_ENDPOINT=https://hf-mirror.com` 下重新执行，任务**退出码 0**，日志出现 `medium model loaded OK`。
- 模型缓存完整落盘：`C:\Users\asus\.cache\huggingface\hub\models--Systran--faster-whisper-medium`，共 **1.5 GB**，snapshot 哈希 `08e178d4...`。
- 模型加载成功意味着后续 ASR 转写可**纯本地离线运行**，不再依赖网络。

✅ **<span style="color:#e74c3c">修复闭环：镜像下载 → 缓存落盘 → 模型加载成功，全链路通过。</span>**

## 7. 使用建议与遗留事项

- **固定口径**：在境内环境使用任何 HuggingFace 模型（faster-whisper、transformers、diffusers 等）时，统一加 `HF_ENDPOINT=https://hf-mirror.com`；建议直接写入用户环境变量，一劳永逸。
- **镜像也不通时的排查顺序**：先 `curl -I https://hf-mirror.com` 验证镜像可达；若镜像超时，再检查代理链路（参考 [[06-国外网站访问慢但Codex正常]]、[[24-系统代理总开关关闭导致梯子开着也连不上外网（ProxyEnable=0）]] 的节点与分流排查）。
- **磁盘与配额**：medium 模型 1.5 GB；后续若用 large-v3 等更大模型，注意 `C:\Users\asus\.cache\huggingface` 所在分区余量，并留意 HuggingFace 的月度出口流量配额提示。
- ⚠️ **<span style="color:#e74c3c">不要用"重装 faster-whisper / 升级 torch"来应对此类报错</span>**——`LocalEntryNotFoundError` 指向的是网络与缓存，不是软件版本。
- 本 FAQ 不涉及任何密钥或敏感信息。
