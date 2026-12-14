// 由 _scene_combined.json + _pages_meta.json 生成 Obsidian Excalidraw 插件的 .excalidraw.md
// 结构完全对齐插件输出：frontmatter -> 警告行 -> # Excalidraw Data -> ## Text Elements
//                        -> %% ## Drawing ```compressed-json <lz-string>``` %%
// 用法：node gen_md.js <workdir> [输出文件名]
//   workdir 下需有 _scene_combined.json 与 _pages_meta.json，输出 _out.excalidraw.md（默认）
const fs = require("fs");
const path = require("path");
const LZString = require(path.join(__dirname, "lz-string.js"));

const workdir = process.argv[2] || ".";
const outName = process.argv[3] || "_out.excalidraw.md";

const scene = JSON.parse(fs.readFileSync(path.join(workdir, "_scene_combined.json"), "utf8"));
const meta = JSON.parse(fs.readFileSync(path.join(workdir, "_pages_meta.json"), "utf8"));

// 1) 压缩绘图数据
const json = JSON.stringify(scene);
const compressed = LZString.compressToBase64(json);

// 自检：解压回读必须与原文完全一致（不一致说明 lz-string 版本不兼容，插件将打不开）
const back = LZString.decompressFromBase64(compressed);
if (back !== json) {
  console.error("!! 压缩回读不一致，中止");
  process.exit(1);
}

// 2) 每 256 字符分块，用 \n\n 连接
const chunks = [];
for (let i = 0; i < compressed.length; i += 256) {
  chunks.push(compressed.slice(i, i + 256));
}

// 3) Text Elements 段：每个文本 + " ^id"，空行分隔
const textBlocks = meta.texts.map((t) => `${t.text} ^${t.id}`).join("\n\n");

const WARN =
  "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== " +
  "You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. " +
  "For more info check in plugin settings under 'Saving'";

const out =
  "---\n" +
  "excalidraw-plugin: raw\n" +
  "tags: [excalidraw]\n" +
  "---\n" +
  WARN +
  "\n\n\n# Excalidraw Data\n\n## Text Elements\n" +
  textBlocks +
  "\n\n%%\n## Drawing\n" +
  "```compressed-json\n" +
  chunks.join("\n\n") +
  "\n```\n%%";

const dest = path.join(workdir, outName);
fs.writeFileSync(dest, out, "utf8");
console.log(`[OK] 生成 ${dest}`);
console.log(`     文本元素 ${meta.texts.length} 个，压缩 ${compressed.length} 字符，分 ${chunks.length} 块，文件 ${Buffer.byteLength(out, "utf8")} 字节`);
