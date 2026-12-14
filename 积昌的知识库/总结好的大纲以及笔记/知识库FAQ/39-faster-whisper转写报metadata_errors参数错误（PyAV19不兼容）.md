---
title: "faster-whisper 转写报 metadata_errors 参数错误（PyAV 19 不兼容）"
type: 知识库FAQ / 报错记录
date: 2026-12-05
created: 2026-12-05
updated: 2026-12-10
tags:
  - 报错记录
  - faster-whisper
  - PyAV
  - ASR
  - 语音识别
  - 知识库FAQ
source: "整理「45 篇短文搞定 3500 词」第 30 篇（BV1rJcUzoEHA，无字幕）做本地 ASR 转写时，faster-whisper 调用 PyAV 解码音频报 TypeError: open() got an unexpected keyword argument 'metadata_errors'"
---

# 🧾 faster-whisper 转写报 metadata_errors 参数错误（PyAV 19 不兼容）

> [!summary] 📊 报错统计速览（截至 2026-12-10）
> - **总事件数**：原始事件 **<span style="color:#e74c3c">1</span>** 次 + 复发 **<span style="color:#e74c3c">1</span>** 次
> - **根因拆分**：
>
> | 根因 | 台账累计 | 主要发生地 |
> |:---|:---:|:---|
> | faster-whisper 1.2.1 与 PyAV 19.0.2 的 `metadata_errors` 参数不兼容 | 2 | faster-whisper `decode_audio`（文件路径转写） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

## 相关笔记

- [[资料库/中间文件/英语笔记/进度|英语笔记批量整理进度]] — 本次报错发生在第 30 篇本地 ASR 转写阶段
- [[38-HuggingFace模型下载连接超时（hf-mirror镜像）]] — 同一任务的上一环：模型下载（已修复）
- [[00-报错统计台账]] — 文件/环境类 F36 记录

## 索引

- 🧩 [[#1. 报错概况]] — TypeError 原文与触发位置
- 🔍 [[#2. 根因分析]] — 三层诊断定位到库版本接口不兼容
- 📊 [[#3. 诊断数据]] — 版本号、A/B 参数测试、音频体检数据
- 🛠️ [[#4. 修复过程]] — wave + numpy 数组直通方案与代码
- 🧱 [[#5. 技术栈]] — 本次运行环境全貌
- ⚠️ [[#6. 遇到的问题]] — 模型加载成功的假象、控制台乱码等踩坑
- ✅ [[#7. 验证结果]] — 30 秒短测与全量重跑状态
- 📌 [[#8. 使用建议与遗留事项]] — 本地 ASR 的固定口径
- 🔁 [[#9. 复发记录（2026-12-10）]] — 微信视频号 90 秒视频转写再次触发，数组直通二次验证

## 1. 报错概况

整理「45 篇短文搞定 3500 词」第 30 篇时，该视频没有官方字幕，改用 **faster-whisper**（基于 CTranslate2 的本地语音识别库）做 ASR（自动语音识别）转写。模型下载问题经 [[38-HuggingFace模型下载连接超时（hf-mirror镜像）]] 修复后，脚本顺利加载 medium 模型，但随后在**调用转写**这一步崩溃，后台任务退出码 1，报错原文（节选）：

```text
[ASR] loading medium model (cuda/float16) ...
[ASR] model loaded in 2.8s
Traceback (most recent call last):
  File "...\_asr30.py", line 27, in <module>
    segments, info = model.transcribe(
  File "...\faster_whisper\transcribe.py", line 876, in transcribe
    audio = decode_audio(audio, sampling_rate=sampling_rate)
  File "...\faster_whisper\audio.py", line 46, in decode_audio
    with av.open(input_file, mode="r", metadata_errors="ignore") as container:
  File "av/container/core.py", line 479, in av.container.core.open
    def open(
TypeError: open() got an unexpected keyword argument 'metadata_errors'
```

🔥 **<span style="color:#e74c3c">关键判断一：模型已成功加载（2.8 秒），说明 CUDA、显存、模型文件全部正常；报错发生在"音频解码"阶段，与识别模型无关。</span>**

🔥 **<span style="color:#e74c3c">关键判断二：报错栈末端是 `TypeError`（参数不被接受），不是文件损坏、格式不支持或权限问题——指向的是库与库之间的接口不匹配。</span>**

💡 **<span style="color:#2980b9">触发条件：只有当 `transcribe()` 收到的是"文件路径"时，faster-whisper 才会走 PyAV 解码分支；如果直接传入 numpy 数组，则完全绕过这段代码（这正是修复方案的依据）。</span>**

## 2. 根因分析

三层诊断结论如下：

| 层级 | 检查项 | 结果 | 判断 |
|:---|:---|:---|:---|
| 文件层 | `audio.wav` 是否完好、格式是否正确 | 16 kHz 单声道 s16le，3540.97 秒 / 56,655,575 采样点，`wave` 模块可完整读出 | ✅ 正常 |
| 环境层 | faster-whisper 与 PyAV 的接口是否兼容 | **faster-whisper 1.2.1 向 PyAV 传递 `metadata_errors` 参数，PyAV 19.0.2 的 `av.open()` 已不接受该参数** | 🔥 **根因所在** |
| 工具/会话层 | GPU / CUDA / 显存 | 模型 2.8 秒加载成功，短音频转写测试通过 | ✅ 正常 |

💡 **<span style="color:#2980b9">证据链：</span>** faster-whisper 的 `audio.py` 第 46 行写死了 `av.open(input_file, mode="r", metadata_errors="ignore")`；而本机安装的 PyAV 19.0.2 中，`av.open()` 的函数签名只接受 `file`、`mode` 与 `**kwargs`，但 `metadata_errors` 并不在其接受的参数集合内，于是 Python 在函数入口处直接抛出 `TypeError`。

⚠️ **<span style="color:#e74c3c">根因：依赖库版本不匹配——上游 PyAV 调整/移除了 `metadata_errors` 参数，下游 faster-whisper 1.2.1 仍按旧接口传参。两者均为当前最新版，属于上游兼容性断层，重装、清缓存、换显卡都无法解决。</span>**

⚠️ **<span style="color:#e67e22">特别提醒：不要看到"模型加载成功"就认定环境全好。</span>** 模型加载与音频解码是两条独立路径，本错误恰好藏在第二条路径上；此前的 HF 镜像修复只解决了"模型文件从哪来"，没有触及"音频怎么读"。

## 3. 诊断数据

### 3.1 版本信息

| 组件 | 版本 | 说明 |
|:---|:---|:---|
| Python | 3.13 | 系统解释器 |
| faster-whisper | 1.2.1 | 当前最新版 |
| PyAV（`av`） | 19.0.2 | 当前最新版 |
| torch | 2.10.0+cu128 | CUDA 版 |
| 模型 | Systran/faster-whisper-medium | 本地缓存 1.5 GB |

### 3.2 A/B 参数对照测试

用同一份 WAV 文件做三组最小对照：

| 调用方式 | 结果 |
|:---|:---|
| `av.open(p)` | ✅ 正常打开 |
| `av.open(p, mode="r")` | ✅ 正常打开 |
| `av.open(p, mode="r", metadata_errors="ignore")` | ❌ `TypeError: open() got an unexpected keyword argument 'metadata_errors'` |

📊 **<span style="color:#e67e22">结论：文件本身没坏，PyAV 基础功能正常；唯独 `metadata_errors` 这个参数被拒绝——坐实"参数级不兼容"，而非"文件级故障"。</span>**

### 3.3 音频体检数据

```text
路径：D:\积昌的知识库\资料库\中间文件\英语笔记\BV1rJcUzoEHA\audio.wav
大小：113,311,228 字节
声道：1（单声道）
采样率：16,000 Hz
位深：16-bit signed（s16le）
时长：3540.97 秒（≈59 分钟）
采样点：56,655,575
```

📌 **<span style="color:#2980b9">该 WAV 已由 ffmpeg 预先转成 16 kHz 单声道，正好满足 faster-whisper 对 numpy 数组输入的采样率约定（16 kHz），这是方案 A 能直接成立的前提。</span>**

## 4. 修复过程

### 4.1 方案选型

| 方案 | 做法 | 评价 |
|:---|:---|:---|
| **A（采用）** | 用标准库 `wave` + `numpy` 把 WAV 读成 float32 数组，直接传给 `model.transcribe(array)`，绕过 PyAV | 零依赖变更、零网络、可立即验证；数组分支为 faster-whisper 官方支持 |
| B（备选，未采用） | 降级 PyAV 到仍接受 `metadata_errors` 的旧版本 | 降级幅度与副作用未知，且会牵动其他依赖；不如 A 稳 |

### 4.2 修复代码（已应用到 `_asr30.py`）

```python
import wave
import numpy as np
from faster_whisper import WhisperModel

with wave.open(AUDIO, "rb") as w:
    assert w.getnchannels() == 1 and w.getframerate() == 16000
    raw = w.readframes(w.getnframes())
audio_array = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0

model = WhisperModel("medium", device="cuda", compute_type="float16")
segments, info = model.transcribe(
    audio_array,          # ← 传数组而不是文件路径，绕过 PyAV 解码
    language="zh",
    beam_size=5,
    vad_filter=True,
    vad_parameters=dict(min_silence_duration_ms=500),
    condition_on_previous_text=False,
    initial_prompt="以下是一节英语精读课，老师用中文讲解，会朗读英文短文和单词。",
)
```

💡 **<span style="color:#2980b9">原理：`transcribe()` 内部先判断输入类型——若是 `np.ndarray`，直接送入特征提取；只有字符串/文件对象才调用 `decode_audio()` 进 PyAV。数组直通把出问题的整段代码跳过了。</span>**

⚠️ **<span style="color:#e67e22">使用数组直通有两个硬性前提：① 采样率必须是 16 kHz（faster-whisper 对数组不再做重采样）；② 数据必须是单声道 float32、幅度归一化到 [-1, 1]。脚本里的 `assert` 与 `/32768.0` 就是为此而设，缺一不可。</span>**

### 4.3 重跑命令

```bash
cd "D:/积昌的知识库"
HF_ENDPOINT=https://hf-mirror.com python "D:/积昌的知识库/资料库/中间文件/脚本/_asr30.py"
```

（模型已缓存，`HF_ENDPOINT` 仅作保险，本次运行不再触发下载。）

### 4.4 短测先行

正式跑全量前，先截取音频前 30 秒做验证：

| 指标 | 结果 |
|:---|:---|
| 输入数组形状 | `(480000,)`，float32 |
| 识别语言 | zh（置信度 1.00） |
| 输出段数 | 8 段 |
| 耗时 | 39.2 秒（含模型加载） |

✅ **<span style="color:#e74c3c">短测通过，证明"数组直通"路线可行，再放开全量转写。</span>**

## 5. 技术栈

- 操作系统：Windows
- Python 3.13（系统安装版）
- faster-whisper 1.2.1（CTranslate2 后端）
- PyAV 19.0.2（音频/视频容器解码库，本次报错源头）
- torch 2.10.0+cu128 + NVIDIA CUDA（float16 推理）
- 脚本：`D:\积昌的知识库\资料库\中间文件\脚本\_asr30.py`（临时脚本）
- 音频：ffmpeg 预转 16 kHz 单声道 WAV

## 6. 遇到的问题

1. **"模型加载成功"的假象**：日志先打印 `model loaded in 2.8s`，容易误判为环境全好；实际错误发生在下一次函数调用（解码阶段）。💡 **<span style="color:#e67e22">排错要看完整栈，不要被前面几行成功日志带偏。</span>**
2. **中文路径在控制台乱码**：Windows 控制台按 GBK 解码，Python 打印的中文路径与转写文本在任务输出里显示为乱码，但**落盘文件内容完好**；判断结果以文件为准，不以控制台显示为准。
3. **后台任务 `TaskOutput` 报 "No task found"**：任务结束后工具层可能查不到 ID，直接读取任务输出文件（`...\tasks\<id>.output`）即可看到完整输出与退出码。
4. **不要盲目重装 faster-whisper**：1.2.1 已是最新版，重装仍是同一份代码、同一处 `metadata_errors`；同样不要盲目 `pip install -U av`——19.0.2 也已是最新，升级不解决向下兼容。
5. **VAD（语音活动检测）依赖 onnxruntime**：本次环境已具备，`vad_filter=True` 正常工作；若换机后报 onnxruntime 相关错误，需另行安装，与本错误无关。

## 7. 验证结果

- **短测**：30 秒音频 → 8 段转写，语言识别 zh，耗时 39.2 秒，数组直通路线成立。
- **全量重跑**：已按 4.2 方案修改 `_asr30.py` 并重跑 3541 秒全量音频，**退出码 0、耗时 193 秒、产出 1291 段**，模型 2.7 秒加载成功、语言识别 zh（置信度 1.00）；三份产物完整落盘：
  - `asr.txt` 61,775 字节（`HH:MM:SS` 时间戳 + 文本）
  - `asr.srt` 96,816 字节（1291 条字幕）
  - `asr_segments.jsonl` 105,669 字节（结构化分段）
  - 覆盖范围：00:00:00 → 00:59:00（与视频 3541 秒时长一致），首段 "You know, the future of our school will be beyond your widest dream."、末段 "AI相关要点一页纸请收好"，全程无中断、无缺段。

✅ **<span style="color:#e74c3c">修复要点复述：报错不在模型、不在音频、不在显卡，而在 faster-whisper 1.2.1 与 PyAV 19.0.2 的接口断层；用 numpy 数组直通绕开 PyAV 即可，无需改动任何已安装依赖。</span>**

## 8. 使用建议与遗留事项

- **固定口径**：本机所有 faster-whisper 本地转写统一采用「ffmpeg 预转 16 kHz 单声道 WAV → wave + numpy 读为 float32 → `transcribe(array)`」的数组直通方式，天然规避 PyAV 接口问题。
- **升级观察**：待 faster-whisper 后续版本适配新版 PyAV 后，可回归"直接传文件路径"的写法；升级前先用 30 秒短音频做冒烟测试（先短测、后全量）。
- **与 HF 镜像规则衔接**：首次下载模型仍需 `HF_ENDPOINT=https://hf-mirror.com`（见 [[38-HuggingFace模型下载连接超时（hf-mirror镜像）]]）；模型缓存就绪后转写可完全离线。
- **遗留事项**：无。全量 59 分钟转写已完成（1291 段 / 193 秒），转写产物 `asr.txt`、`asr.srt`、`asr_segments.jsonl` 即第 30 篇纪要的素材来源。
- 本 FAQ 不涉及任何密钥或敏感信息。

## 9. 复发记录（2026-12-10）

**触发场景**：整理微信视频号「机器之心」《加个132MB的小插件，能让DeepSeek更快更聪明，还更省Token？》（90 秒竖屏视频）时，用 ffmpeg 提取 16 kHz 单声道 WAV 后，脚本 `_transcribe_deepseek_video.py` 仍以**文件路径**调用 `model.transcribe(AUDIO, ...)`，在 `decode_audio` 处复现同一报错：

```text
Traceback (most recent call last):
  File "...\_transcribe_deepseek_video.py", line 42, in <module>
    main()
  ...
  File "...\faster_whisper\audio.py", line 46, in decode_audio
    with av.open(input_file, mode="r", metadata_errors="ignore") as container:
TypeError: open() got an unexpected keyword argument 'metadata_errors'
```

**环境快照**：Python 3.13.12 / faster-whisper 1.2.1 / PyAV（`av`）19.0.2 / torch 2.10.0+cu128；medium 模型已缓存，CUDA float16 加载成功（与原始事件环境完全一致）。

**处置（按本文 4.2 数组直通方案复用）**：

```python
with wave.open(AUDIO, "rb") as w:
    assert w.getnchannels() == 1 and w.getframerate() == 16000
    raw = w.readframes(w.getnframes())
audio_array = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
segments, info = model.transcribe(
    audio_array,
    language="zh",
    beam_size=5,
    vad_filter=True,
    vad_parameters=dict(min_silence_duration_ms=300),
    condition_on_previous_text=True,
)
```

**验证结果**：90.2 秒音频 → **8 段**转写，耗时 **7.1 秒**（CUDA + medium）；首段"给DeepSeek V4.1 Flash加了个132MB的小适配器……"、末段"……作者开源了适配器"，内容连贯无缺段。转写稿落盘 `资料库/中间文件/文本/deepseek_video_transcript.txt`，笔记已据此整理为 [[2026-12-02-加个132MB的小插件，能让DeepSeek更快更聪明，还更省Token？]]。

🔥 <span style="color:#e74c3c">**结论：数组直通方案在第二次实战中再次验证有效，无需改动任何依赖；本机 faster-whisper 转写继续沿用"ffmpeg 预转 16 kHz 单声道 WAV → wave + numpy float32 → `transcribe(array)`"的固定口径。**</span>

⚠️ <span style="color:#e67e22">**本次再次印证：只要传入的是文件路径，就一定会踩中 PyAV 接口断层；写转写脚本时应直接把"wave + numpy 数组直通"作为默认模板，而不是先传路径再等报错。**</span>
