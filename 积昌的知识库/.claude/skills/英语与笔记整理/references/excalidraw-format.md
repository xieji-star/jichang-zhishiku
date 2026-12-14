# .excalidraw.md 字节格式与原理

`gen_md.js` 产出的 `.excalidraw.md` 必须**和 Obsidian Excalidraw 插件自己导出的格式逐字节对齐**，否则切到 EXCALIDRAW VIEW 会打不开或显示空白。本文说明这个格式与压缩原理。

---

## 一、文件骨架（自上而下）

```
---
excalidraw-plugin: raw
tags: [excalidraw]
---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'


# Excalidraw Data

## Text Elements
<文本1> ^<id1>

<文本2> ^<id2>

...

%%
## Drawing
```compressed-json
<lz-string 分块1>

<lz-string 分块2>
...
```
%%
```

逐段说明：

| 段 | 内容 | 说明 |
|----|------|------|
| **frontmatter** | `excalidraw-plugin: raw` + `tags: [excalidraw]` | `raw` 表示绘图数据是「压缩原始 JSON」，由插件解压；缺了插件会当普通 md 打不开 |
| **警告行** | `==⚠ …==` 一段 | 提醒用户在 MORE OPTIONS 里切 EXCALIDRAW VIEW；原样照抄插件文案 |
| `# Excalidraw Data` | 一级标题 | 固定 |
| `## Text Elements` | 文本清单 | 每个文本 = `<原始文本> ^<元素id>`，**空行分隔**；用于**搜索**（Obsidian 能搜到图里的字） |
| **Drawing 块** | `%% ## Drawing ```compressed-json … ``` %%` | `%% … %%` 是 Obsidian 注释；内嵌 `compressed-json` 代码块 = 压缩后的整份场景 |

---

## 二、`## Text Elements` 段

- 来源：`_pages_meta.json` 的 `texts[]`，每项 `{id, text}`（`build_notes.py` 生成）。
- 每块写成 `${text} ^${id}`——`^id` 是 Obsidian **块引用锚点**，id 必须与绘图数据里该 text 元素的 `id` **完全一致**。
- 块与块之间用**空行**分隔。

```js
const textBlocks = meta.texts.map(t => `${t.text} ^${t.id}`).join("\n\n");
```

---

## 三、Drawing 压缩块（核心）

### 1. 序列化

把整份合并场景（`_scene_combined.json`，含所有页、所有元素、页间 `+dy` 位移）`JSON.stringify` 成一行字符串：

```js
const json = JSON.stringify(scene);
```

### 2. 压缩（lz-string）

用 **lz-string** 的 `compressToBase64` 压成 base64 文本：

```js
const LZString = require(path.join(__dirname, "lz-string.js"));   // 已随 skill 打包
const compressed = LZString.compressToBase64(json);
```

> Excalidraw 插件读的是 **lz-string** 这一套（不是 zlib/gzip）。**必须**用打包的 `scripts/lz-string.js`——版本不匹配时压缩串对不上，插件解不开。**不要**换成别的库或新版。

### 3. 自检（防翻车）

压缩后立刻解压回读，必须与原文**逐字节一致**，否则中止：

```js
const back = LZString.decompressFromBase64(compressed);
if (back !== json) { console.error("!! 压缩回读不一致，中止"); process.exit(1); }
```

### 4. 分块

压缩串按 **256 字符**切块，块与块之间用**空行**（`\n\n`）连接（插件按此分割还原）：

```js
const chunks = [];
for (let i = 0; i < compressed.length; i += 256) chunks.push(compressed.slice(i, i+256));
chunks.join("\n\n");
```

### 5. 落块

```js
"\n\n%%\n## Drawing\n```compressed-json\n" + chunks.join("\n\n") + "\n```\n%%"
```

---

## 四、为什么这样做

| 设计 | 原因 |
|------|------|
| **压缩 JSON 塞进 md** | Excalidraw 场景元素多（本笔记 200+ 元素），明文 JSON 会让 md 膨胀数倍；lz-string 压到 ~1/4 且仍是纯文本 |
| **Text Elements 段冗余存一份文本** | 让 Obsidian **全文搜索**能命中图里的文字（绘图块本身是压缩串，搜不到） |
| **块引用锚点 `^id`** | 让「文本 ↔ 图形元素」可跳转对应 |
| **`raw` 而非 `parse`** | 数据是「已压缩的原始 JSON」；`parse` 用于「md 文本可解析成元素」的场景 |
| **256 字符分块** | 插件的既定切分粒度；块间空行是它的分隔符 |

---

## 五、验证一份 `.excalidraw.md` 是否合法

```bash
# 1) 压缩回读自检（gen_md.js 运行时已做，通过会打印「[OK] 生成 …」）
node "<SKILL>/scripts/gen_md.js" "<WORK>"     # 应打印 [OK] 且无「不一致」

# 2) 人工：把文件放进 Obsidian vault，用 MORE OPTIONS → EXCALIDRAW VIEW 打开
#    能正常显示全部页 → 合法
```

自检输出会给出：文本元素数、压缩字符数、分块数、文件字节数——与 `_pages_meta.json` 的 `texts` 长度对得上即正常。

---

## 六、常见坑

- **压缩回读不一致** → `lz-string.js` 被换过 / 版本不符 → 恢复 skill 自带的那份。
- **`^id` 与实际元素 id 不符** → 手工改过 `_pages_meta.json` → 别手改，重跑 `build_notes.py`。
- **打开是空白** → frontmatter 不是 `raw`，或 Drawing 块的分块/空行结构被破坏。
- **能打开但缺字** → `## Text Elements` 段缺项（不影响图形，仅影响搜索），检查 `meta.texts` 是否完整。
