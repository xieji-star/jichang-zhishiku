# 常见坑与排查

按「症状 → 根因 → 处置」组织。先定位在哪一步出错，再看对应条目。

---

## 一、环境类

### 1. `Chromium not installed for Playwright. Run: … uv run playwright install chromium`

- **触发**：第 4 步渲染 PNG 时**首次**在此机器跑，或 `_measure_chars.py` 第 3 步量宽时报同类。
- **根因**：`.claude/skills/Excalidraw图表/references/.venv` 里装了 Playwright，但**没下 Chromium 内核**。
- **处置**：
  ```bash
  cd "<KB>/.claude/skills/Excalidraw图表/references"
  uv run playwright install chromium      # 下 Chrome Headless Shell + Winldd
  ```
  装完重跑即可（本次已装过 `149.0.7827.55`；换机 / 清理过内核时需重装）。

### 2. `esm.sh` 超时 / 拉不到 `@excalidraw/excalidraw`

- **触发**：渲染或量宽时加载 `https://esm.sh/@excalidraw/excalidraw@0.18.0?bundle` 失败。
- **根因**：外网抖动（该 CDN 需联网）。
- **处置**：渲染脚本(`render_excalidraw.py`)**自带 3 次重试**，多数自动恢复；量宽脚本重跑一次即可。持续不通 → 见 `/知识库报错修复`（网络/代理类）。

### 3. 控制台中文乱码

- **根因**：Windows 控制台默认 GBK。
- **处置**：本 skill 三个 Python 脚本**开头都已** `sys.stdout.reconfigure(encoding="utf-8")`；若你新写临时脚本，记得加同一行。

### 4. `ModuleNotFoundError: fitz`（build_pdf.py）

- **根因**：缺 PyMuPDF。
- **处置**：`pip install pymupdf`（本知识库已装 1.28.0）。

---

## 二、排版 / 内容类

### 5. 行宽漂移：时而早早换行、时而溢出

- **根因**：**只跑了第 1 趟（估算字宽）**，没量真实字宽、没跑第 2 趟。
- **处置**：严格走**两趟**——第 1 趟 → `_measure_chars.py` → 第 2 趟。控制台第 2 趟应打印 `[OK] 载入实测字宽：…`；没这行说明 `_charmetrics.json` 没生成或路径不对。

### 6. 斜体英文被逐字母切开

- **根因**：`_latinish()` 未覆盖**数学斜体区** `U+1D400–U+1D7FF`，`wrap()` 把斜体英文按汉字逐字符断行。
- **处置**：本 skill 的 `_latinish()` 已含 `0x1D400 <= o <= 0x1D7FF`；若自行改过，勿删这条。

### 7. 小写 `h` 变方框 / 缺字

- **根因**：数学斜体小写 `h`（`U+1D455`）**Unicode 未分配**，属字体缺口。
- **处置**：`mit()` 已特判 `h → U+210E ℎ`；勿改成 `0x1D44E + 7`。

### 8. 花括号数目对不上

- **症状**：成品里花括号折线数 ≠ 预期的 `brace` 个数。
- **根因（最常见）**：本该包成 `{"brace":[…]}` 的串**写成了普通字符串**。
- **处置**：查 `content.json` 里每条 `extra`；用 `workflow.md` 第 6 步脚本数 `type:line` 且 `points` 很长的元素，与 `brace` 总数对账。
- **次因**：一条 `brace` 里的条目太少（h 很小），视觉上像虚线——属正常，非缺数目。

### 9. 花括号不包住整列条目 / 高度不对

- **根因**：花括号高度取 `e["h"]`（整列条目测高）；若某条目折行数变了（字宽表不同），高度随之变。**这是设计行为**。
- **处置**：确认用**同一份** `_charmetrics.json` 出的场景 + 渲染；不要中途换字宽表。

### 10. 批注跨页时花括号被拆开

- **根因**：`brace` 条目作为**一个排版单元**整体测高；放不下时**整列**续到下一页（`cont_marker()` 打「承接上页」提示）。
- **处置**：属正常。若不想跨页，把该句的批注写短些，或减少 `brace` 条目数。

---

## 三、产物类

### 11. PDF 多页 / 少页 / 顺序错乱

- **多页**：`_exr_pages/` 里残留**上一版**多出的 `page_k.png` → 重跑前先 `rm -rf _exr_pages`（`build_notes.py` 只覆写、不清旧）。
- **顺序错**：`build_pdf.py` 按**文件名里的数字**排序（`page_2` 在 `page_10` 前）；不要手改文件名格式。
- **少页**：`_exr_pages/` 缺某页 PNG（渲染中途失败）→ 重渲缺的那页。

### 12. PDF 体积过大

- **根因**：`--scale 2` 出的位图很宽。
- **处置**：`build_pdf.py` 已对 **宽 >2600px** 的位图 `pix.shrink(1)` 降采样。仍大 → 渲染时降 `--scale` 或调 `--width`。

### 13. `.excalidraw.md` 在 Obsidian 打不开 / 空白

- 见 `excalidraw-format.md` 第六节：查 frontmatter `raw`、Drawing 分块结构、`lz-string.js` 版本。
- 运行 `gen_md.js` 应打印 `[OK] 生成 …`；若打印「压缩回读不一致」→ `lz-string.js` 被换过，恢复 skill 自带那份。

### 14. `.excalidraw.md` 能打开但搜不到图里的字

- **根因**：`## Text Elements` 段缺失或不完整。
- **处置**：确认 `_pages_meta.json` 的 `texts` 完整（重跑 `build_notes.py`，勿手改 meta）。

---

## 四、路径 / 规则类

### 15. 找不到脚本 / 相对路径失败

- 本 skill 的脚本用**绝对路径**调用最稳：`python "<KB>/.claude/skills/英语与笔记整理/scripts/build_notes.py" …`。
- **知识库内文件**用相对 vault 根的路径（如 `总结好的大纲以及笔记/…`）；**外部的 `<EXR>`/`<SKILL>`** 用绝对路径。

### 16. 中间文件散落

- 统一放 `<KB>\资料库\中间文件\` 按其类型子目录（脚本/文本/提取目录等），**勿**落在 vault 根或成品目录（知识库硬性规则）。
- 任务结束删中间产物，只留成品；`SessionEnd` hook 会清理根目录与 `lark-*` 的固定模式，**不碰** `资料库/中间文件/` 的分类子目录——需自行清。

---

## 五、视频截原文类（⓪ 自动截图）

### 17. `grab_article.py` 报 yt-dlp / ffmpeg 相关错误

- **需要两个外部工具**：`yt-dlp`（下载）与 `ffmpeg`（合并音视频 / 按段时间下载）。先 `yt-dlp --version`、`ffmpeg -version` 自查。
- 找不到 ffmpeg 时脚本会自动尝试 `D:\ffmpeg\bin\ffmpeg.exe`；仍失败就给 `yt-dlp` 装/指定：`--ffmpeg-location <路径>`。
- B 站登录/风控限制（报 403 / 需要登录）→ 浏览器导出 `cookies.txt`，加 `--cookies "<cookies.txt>"` 重跑；**不要**去改代理或重装 yt-dlp。

### 18. 下载整部视频太慢

- 先翻纪要的「字幕」段，找到范文朗读/讲解的时间段，用 `--section "08:00-20:00"` 只下这一段（实测 3 分钟片段约 5.5 MB / 7 秒）。
- `--height 720`（默认）足够看清讲义正文；只有小字看不清才 `--height 1080`。
- 视频缓存名自带 `--section` + `--height` 指纹（`video_00-00-01-30_720.mp4`），换参数会自动另存；同一参数重跑才跳过下载。

### 19. 画面里的字幕条遮住原文某一行

- 本课视频把字幕**烧在画面里**（常在约 70% 高度，带黑底框），`finalize` 默认只抹**底部 12%**，抹不到它。
- 处置：多挑几张候选帧——同一页在不同时刻字幕位置/内容不同，换一张该行没被遮住的图交叉拼；实在全被遮 → 停下来问用户，**不许猜词**。
- 这也是为什么挑页要求「宁多勿少」：拼接时用来互补被遮挡的行。

### 20. 工作目录被 SessionEnd hook 删了

- 知识库清理 hook 会**全库删除 `_` 开头且以 `img` 结尾的文件夹**。工作目录必须用 `资料库/中间文件/图片/视频抽帧/<名字>`（脚本默认值），**不要**命名成 `_vidimg` / `_frame_img` 之类。

---

## 六、还是解决不了

1. 先翻本文件与 `workflow.md`；
2. 仍报错 → 按知识库规则走 **`/知识库报错修复`**（记录时间 → 查 FAQ → 三层诊断 → 备份 → 修复 → 验证 → 归档到 `总结好的大纲以及笔记/知识库FAQ/` 并更新 `00-报错统计台账.md`）。
3. 修复后把**新坑**补进本文件（症状 / 根因 / 处置）。
