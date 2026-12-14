---
title: "yt-dlp 下载 B 站视频报 HTTP 412（系统代理出口风控）"
type: 知识库FAQ / 报错记录
date: 2026-11-20
created: 2026-11-20
updated: 2026-11-20
tags:
  - 报错记录
  - yt-dlp
  - B站
  - 代理
  - 知识库FAQ
source: "整理 B 站视频《MAA 6.22 卫戍协议/作战日报/设置页面结构优化》时，抽帧前下载视频报错"
---

# 🧾 yt-dlp 下载 B 站视频报 HTTP 412（系统代理出口风控）

> [!summary] 📊 报错统计速览（截至 2026-11-20）
> - **总事件数**：原始事件 **<span style="color:#e74c3c">1</span>** 次 + 复发 **<span style="color:#e74c3c">0</span>** 次
> - **根因拆分**：
>
> | 根因 | 台账累计 | 主要发生地 |
> |:---|:---:|:---|
> | 系统代理出口 IP 被 B 站风控（HTTP 412） | 1 | yt-dlp 下载 B 站视频 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

## 相关笔记

- [[MAA 6.22 版本更新说明]] — 本次报错发生在整理该笔记、准备从视频截取附件图的过程中
- [[00-报错统计台账]] — 网络/代理类 N21 记录

## 索引

- 🧩 [[#1. 报错概况]] — 412 原文与两次复现的结果对比
- 🔍 [[#2. 根因分析]] — 三层诊断定位到代理出口风控
- 📊 [[#3. 诊断数据]] — 代理映射、直连对照与视频元数据
- 🛠️ [[#4. 修复过程]] — 升级、绕过代理与下载验证的命令
- 🧱 [[#5. 遇到的问题]] — 版本升级无效、控制台乱码等踩坑
- ✅ [[#6. 验证结果]] — 抽帧与成品的最终确认
- 📌 [[#7. 使用建议与遗留事项]] — 国内站点下载的固定口径

## 1. 报错概况

整理 B 站视频 `BV1ViW36DEXN`（MAA 6.22 更新公告，88 秒）时，需要先下载视频再自动抽帧。首次执行下载命令：

```bash
yt-dlp -f "bv*+ba/b" --merge-output-format mp4 -o "video.%(ext)s" \
  "https://www.bilibili.com/video/BV1ViW36DEXN/"
```

报错原文：

```text
[BiliBili] Extracting URL: https://www.bilibili.com/video/BV1ViW36DEXN/
[BiliBili] 1ViW36DEXN: Downloading webpage
ERROR: [BiliBili] 1ViW36DEXN: Unable to download webpage:
HTTP Error 412: Precondition Failed (caused by <HTTPError 412: Precondition Failed>)
```

🔥 **<span style="color:#e74c3c">报错发生在"解析网页"阶段，还没走到视频流下载</span>**，说明不是格式或清晰度问题，而是 B 站对请求本身做了拦截。

随后升级 yt-dlp（2026.08.19 → 2026.10.26）再试，**依旧报同一个 412**——区分为"客户端版本问题"还是"链路问题"的关键对照。

## 2. 根因分析

三层诊断结论如下：

| 层级 | 检查项 | 结果 | 判断 |
|:---|:---|:---|:---|
| 文件层 | 视频地址、BVID 是否有效 | B 站 API 返回 `code: 0` | ✅ 正常 |
| 环境层 | yt-dlp 版本 / 依赖 / ffmpeg | 升级到 2026.10.26 仍失败；ffmpeg 可用 | ❌ 非版本问题 |
| 链路层 | 请求走哪条出口 | yt-dlp 默认走系统代理 `127.0.0.1:7897` | 🔥 **根因所在** |

💡 **<span style="color:#2980b9">关键证据：</span>** 同一台机器、同一时刻，`curl` 直连 B 站页面返回 **HTTP 200**，而 yt-dlp 走系统代理返回 **HTTP 412**。差异只在出口链路。

⚠️ **<span style="color:#e74c3c">根因：系统代理（Vortex，127.0.0.1:7897）的出口 IP 被 B 站风控，直接返回 412 Precondition Failed；本机直连出口正常。</span>**

B 站对数据中心/代理 IP 的反爬策略较严，412 是其常见的"请求前置条件不满足"拦截码。国内站点走境外代理，命中风控的概率显著升高。

## 3. 诊断数据

### 3.1 yt-dlp 的代理映射

详细日志中明确打印了代理配置：

```text
[debug] Proxy map: {'http': 'http://127.0.0.1:7897',
                    'https': 'http://127.0.0.1:7897',
                    'ftp': 'http://127.0.0.1:7897'}
```

📊 **<span style="color:#e67e22">yt-dlp 会自动继承系统代理，国内站点请求因此被送到代理出口。</span>**

### 3.2 直连对照

- `curl -A "Mozilla/5.0 ..." https://www.bilibili.com/video/BV1ViW36DEXN/` → **HTTP 200**
- `curl https://api.bilibili.com/x/web-interface/view?bvid=BV1ViW36DEXN` → `code: 0`，标题、时长等字段正常
- `yt-dlp --proxy "" --simulate` → 成功解析：**时长 88.367 秒、分辨率 1920×1080**

🔥 **<span style="color:#e74c3c">加 `--proxy ""` 后立刻可解析，根因坐实为代理链路。</span>**

## 4. 修复过程

### 4.1 绕过系统代理解析

```bash
yt-dlp --proxy "" --simulate --print "%(title)s | %(duration)s s | %(width)sx%(height)s" \
  "https://www.bilibili.com/video/BV1ViW36DEXN/"
```

输出：`88.367 s | 1920x1080`，解析通过。

### 4.2 绕代理下载

```bash
yt-dlp --proxy "" -f "bv*+ba/b" --merge-output-format mp4 \
  -o "video.%(ext)s" "https://www.bilibili.com/video/BV1ViW36DEXN/"
```

下载结果：

- 视频流 `100026`：**4.86 MiB**
- 音频流 `30280`：**1.75 MiB**
- 合并后 `video.mp4`：**6,979,689 字节（约 6.98 MB）**

📌 **<span style="color:#2980b9">清晰度说明：</span>** 1080P 60 帧属大会员画质，未登录时 yt-dlp 自动回落到 1080P 普通画质，不影响本次抽帧。

## 5. 遇到的问题

1. **先升级版本无效**：yt-dlp 从 2026.08.19 升到 2026.10.26，412 依旧——避免了在"版本兼容"方向上继续绕路。
2. **加了 UA / Referer 仍无效**：说明不是请求头缺失，而是出口 IP 被风控。
3. **控制台中文乱码**：Bash 输出 yt-dlp 的中文标题显示为乱码，属于控制台编码问题，不影响文件与解析结果；以 `--simulate --print` 的结构化输出为准。
4. **首次下载中途超时一次**：命中 `mcdn.bilivideo.cn` 读超时，yt-dlp 自动重试后成功；属 CDN 瞬时抖动，无需额外处理。

## 6. 验证结果

- `yt-dlp --proxy "" --simulate` 能稳定解析出标题与元数据。
- 原命令（加 `--proxy ""`）完整下载成功，`video.mp4` 可被 ffprobe 读取。
- 后续按「功能八」抽帧流程产出 9 张候选帧，定稿 6 张附件图（抹除字幕条后）插入 [[MAA 6.22 版本更新说明]]，成品校验通过：**图片嵌入数 6 == 附件实际数 6**。

✅ **<span style="color:#e74c3c">修复闭环：解析 → 下载 → 抽帧 → 定稿 → 写入笔记，全链路通过。</span>**

## 7. 使用建议与遗留事项

- **固定口径**：下载国内站点（B 站等）时，直接加 `--proxy ""` 走直连；下载境外站点时保留系统代理。
- 若希望长期免手动加参数，可在代理软件里为 `bilibili.com`、`bilivideo.cn` 等域名配置 `DIRECT` 规则。
- 如后续需要 1080P 60 帧或大会员画质，再单独提供 cookies（`--cookies-from-browser` 或 `--cookies`），与本次 412 问题无关。
- ⚠️ **<span style="color:#e74c3c">不要把"升级 yt-dlp"当作此类 412 的默认解法</span>**——先用 `curl` 直连做对照，一分钟即可区分"版本问题"与"出口风控"。
