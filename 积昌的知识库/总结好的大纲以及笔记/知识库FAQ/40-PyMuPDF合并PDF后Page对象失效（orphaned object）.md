---
title: "PyMuPDF 合并 PDF 后 Page 对象失效（orphaned object）"
type: 知识库FAQ / 报错记录
date: 2026-12-05
created: 2026-12-05
updated: 2026-12-06
tags:
  - 报错记录
  - PyMuPDF
  - PDF合并
  - orphaned object
  - 知识库FAQ
source: "合并《45 篇短文搞定 3500 词》第 9–45 篇 PDF（封面 + 目录页）时，对 doc.new_page() 取得的 Page 对象在 doc.insert_pdf() 之后调用 insert_font 报 ValueError: orphaned object: parent is None"
---

# 🧾 PyMuPDF 合并 PDF 后 Page 对象失效（orphaned object）

> [!summary] 📊 报错统计速览（截至 2026-12-06）
> - **总事件数**：原始事件 **<span style="color:#e74c3c">1</span>** 次 + 复发 **<span style="color:#e74c3c">1</span>** 次
> - **根因拆分**：
>
> | 根因 | 台账累计 | 主要发生地 |
> |:---|:---:|:---|
> | 页树结构变动（`insert_pdf()` 追加 / `new_page(pno=)` 插页）后，先前取得的 Page 对象成孤儿（parent=None），再次调用即报错 | 2 | PDF 合并脚本（封面/目录绘制阶段）；紧凑版重排脚本（插入目录页后注册字体） |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

## 相关笔记

- [[总结好的大纲以及笔记/学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf|《45 篇短文搞定 3500 词》第 9–45 篇 合集（附目录）]] — 本次修复后成功产出的成品（726 页）
- [[资料库/中间文件/英语笔记/进度|英语笔记批量整理进度]] — 本次合并任务的来源：45 篇旁批笔记全部完成后的收尾合并
- [[00-报错统计台账]] — 文件/环境类 F37 记录

## 索引

- 🧩 [[#1. 报错概况]] — ValueError 原文、变体文案与触发代码
- 🔍 [[#2. 根因分析]] — 三层诊断定位到 Page 对象生命周期
- 📊 [[#3. 诊断数据]] — 最小复现输出与版本数据
- 🛠️ [[#4. 修复过程]] — 合并后重新取页的代码对照
- 🧱 [[#5. 技术栈]] — 本次运行环境与文档规模
- ⚠️ [[#6. 遇到的问题]] — 静默失效、文案分裂等踩坑
- ✅ [[#7. 验证结果]] — 重跑后的页数、书签、链接与目视核对
- 📌 [[#8. 使用建议与遗留事项]] — PyMuPDF 结构修改的口诀

## 1. 报错概况

合并「45 篇短文搞定 3500 词」第 9–45 篇（37 个 PDF，723 页正文）时，脚本先用 `doc.new_page()` 建了封面与两页目录的占位页，再循环 `doc.insert_pdf()` 追加上全部正文，最后回填封面和目录内容。**数据采集阶段全部正常**（37/37 找到、页数统计正确），崩溃发生在绘制封面这一步，退出码 1，报错原文（节选）：

```text
found 37 / 37, missing=[]
  ...
body=723, total=726
Traceback (most recent call last):
  File "...\资料库\中间文件\脚本\_merge_pdf_9_45.py", line 292, in <module>
    main()
  File "...\_merge_pdf_9_45.py", line 255, in main
    draw_cover(cover, total_all)
  File "...\_merge_pdf_9_45.py", line 123, in draw_cover
    reg(page)
  File "...\_merge_pdf_9_45.py", line 96, in reg
    page.insert_font(fontname="hei", fontfile=FONT_HEI)
  File "C:\Users\asus\AppData\Local\Programs\Python\Python313\Lib\site-packages\pymupdf\__init__.py", line 12247, in insert_font
    raise ValueError("orphaned object: parent is None")
ValueError: orphaned object: parent is None
```

🔥 **<span style="color:#e74c3c">关键判断一：崩溃前日志已完整打印 37 篇清单与 `body=723, total=726`，说明路径匹配、PDF 打开、页数统计全部正常——问题不在数据层，只在"画封面"这一步的 API 使用上。</span>**

🔥 **<span style="color:#e74c3c">关键判断二：错误对象是 Page（不是 Document），`parent is None` 表明这个 Page 已与其所属文档断链——典型的"对象生命周期"问题，而不是字体文件或 PDF 内容问题。</span>**

💡 **<span style="color:#2980b9">同一个孤儿 Page 在不同方法上会报不同文案：`insert_font` 走显式检查抛 `ValueError("orphaned object: parent is None")`；`insert_text` 则因先访问 `parent.is_pdf` 抛 `AttributeError: 'NoneType' object has no attribute 'is_pdf'`（最小复现实测，见第 3 节）。文案不同，根因相同。</span>**

## 2. 根因分析

三层诊断结论如下：

| 层级 | 检查项 | 结果 | 判断 |
|:---|:---|:---|:---|
| 文件层 | 37 个源 PDF 是否可打开、页数是否正常 | 全部可打开；合计 723 页，与预期完全一致 | ✅ 正常 |
| 环境层 | PyMuPDF 版本与字体文件 | PyMuPDF 1.28.0、Python 3.13 正常；`simhei.ttf` / `msyh.ttc` 均可加载与测宽 | ✅ 正常 |
| 工具/会话层（API 使用） | Page 对象的获取时机 | **`doc.new_page()` 取得的 Page 引用，在 `doc.insert_pdf()` 之后 parent 被置为 None，成为孤儿对象** | 🔥 **根因所在** |

**机理**：PyMuPDF 的 Page 是挂在文档页树上的包装对象，内部持有 parent 文档引用。`insert_pdf()` 属于结构性修改，会重建/重载页树，**先前缓存的 Page 对象不会自动更新、也不会当场报错**，其 parent 被静默置为 None；此后对该 Page 调用任何方法，都会在入口检查时失败。本次脚本把 `cover / toc1 / toc2` 的引用跨越了 37 次 `insert_pdf()` 一直持有到绘制阶段，正好踩中这条生命周期规则。

💡 **<span style="color:#2980b9">正确姿势只有一句：结构修改完成后重新取页——`cover = doc[0]`、`toc1 = doc[1]`、`toc2 = doc[2]`，或干脆不保留任何 Page 引用、绘制时再取。</span>**

## 3. 诊断数据

- 崩溃前脚本状态：`found 37 / 37, missing=[]`；正文 `body=723`、合计 `total=726`——数据层全部就绪。
- 环境：`pymupdf version: 1.28.0`，Python 3.13（`C:\Users\asus\AppData\Local\Programs\Python\Python313`）。
- **最小复现**（10 行代码，排除字体与源 PDF 因素）：

```python
import pymupdf as fitz

doc = fitz.open()
page = doc.new_page(width=300, height=300)   # 先取页
src = fitz.open()
src.new_page(width=300, height=300)
doc.insert_pdf(src)                          # 结构修改

print("old page.parent after insert_pdf:", page.parent)
page.insert_text((50, 50), "hello")          # 触发孤儿检查
```

实测输出：

```text
pymupdf version: 1.28.0
old page.parent after insert_pdf: None
old page -> AttributeError : 'NoneType' object has no attribute 'is_pdf'
refetched page.parent: OK
refetched page insert_text: OK
```

🔥 **<span style="color:#e74c3c">最小复现坐实两点：① `insert_pdf()` 之后旧 Page 的 parent 立即变 None（无需等 insert_font 才触发）；② 重新 `doc[0]` 取页后一切正常——问题 100% 在对象获取时机，与字体格式（.ttc）、源 PDF 编码、磁盘权限均无关。</span>**

## 4. 修复过程

出错代码（引用跨越了合并循环）：

```python
doc = fitz.open()
cover = doc.new_page(width=W, height=H)   # ← 旧引用
toc1 = doc.new_page(width=W, height=H)
toc2 = doc.new_page(width=W, height=H)

for e in entries:
    src = fitz.open(e["pdf"])
    doc.insert_pdf(src)
    src.close()

draw_cover(cover, total_all)             # ← 此处崩溃：cover 已失效
```

修复后（占位页不保留引用，合并完成再取页）：

```python
doc = fitz.open()
doc.new_page(width=W, height=H)          # 只建 3 页占位
doc.new_page(width=W, height=H)
doc.new_page(width=W, height=H)

for e in entries:
    src = fitz.open(e["pdf"])
    doc.insert_pdf(src)
    src.close()

# insert_pdf 之后旧 Page 对象会失效（orphaned），必须重新取页
cover = doc[0]
toc1 = doc[1]
toc2 = doc[2]
draw_cover(cover, total_all)
draw_toc(toc1, entries[:19], 1, 2, total_all)
draw_toc(toc2, entries[19:], 2, 2, total_all)
```

🚨 **<span style="color:#e67e22">备选方案"先在空文档上画好封面/目录、再 insert_pdf"同样可行；本次没有采用，是因为目录页码依赖合并后的连续页码，必须先合并、算好起始页，再绘制。</span>**

## 5. 技术栈

| 项目 | 内容 |
|---|---|
| 运行环境 | Windows + Python 3.13 |
| PDF 库 | PyMuPDF（`import pymupdf as fitz`）1.28.0 |
| 字体 | SimHei（`simhei.ttf`，标题）+ Microsoft YaHei（`msyh.ttc`，目录与正文信息） |
| 合并规模 | 源 37 个 PDF / 723 页 / 298.6 MB → 输出 726 页 / 315.1 MB |
| 保存参数 | `doc.save(OUT, garbage=4, deflate=True)` |
| 产物 | [[总结好的大纲以及笔记/学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf|第 9–45 篇 合集（附目录）]] |

## 6. 遇到的问题

- 🚨 **<span style="color:#e67e22">旧 Page 的失效是"静默"的：`insert_pdf()` 当场不抛错、不断言，parent 悄悄变 None，异常被延迟到下一次 Page 调用——控制台最后一行统计看起来一切正常，很容易误判成"合并已完成、只是画图出错"。</span>** 实际此时输出文件尚未 `save()`，磁盘上什么都没有。
- 🚨 **<span style="color:#e74c3c">同一根因的报错文案会分裂：`insert_font` → `ValueError: orphaned object: parent is None`；`insert_text` → `AttributeError: 'NoneType' object has no attribute 'is_pdf'`。</span>** 不要按文案分别排查，统一回到"Page 是什么时候取的"。
- 💡 **<span style="color:#2980b9">控制台把中文路径显示成乱码（GBK 控制台）不影响判断；栈里 `pymupdf/__init__.py line 12247, in insert_font` 才是定位关键——异常来自库内部的孤儿检查，而非我们传入的字体参数。</span>**
- 🚨 **<span style="color:#e67e22">不要被"字体"带偏：`insert_font(fontfile=...ttc)` 对 .ttc 集合字体本身支持良好；本次最小复现在完全不涉及字体的情况下照样复现孤儿问题，可 10 秒证伪"字体不兼容"的猜想。</span>**
- 💡 **<span style="color:#2980b9">大文档保存（300 MB 级）用 `garbage=4, deflate=True` 一次通过；输出比源增大 16.5 MB，主要来自封面/目录的字体嵌入与结构开销，属正常范围。</span>**

## 7. 验证结果

修复后原脚本重跑一次，全部通过：

| 检查项 | 结果 |
|---|---|
| 源收集 | `found 37 / 37, missing=[]` |
| 总页数 | 726 页（封面 + 目录 3 页 + 正文 723 页 = 预期值）✅ |
| 书签 | 39 条（封面 + 目录 + 37 篇）✅ |
| 目录内链 | 第 2 页 19 条、第 3 页 18 条，合计 37 条 ✅ |
| 目视核对 | 封面、两页目录、第 9 篇首页共 4 张预览渲染正常 ✅ |
| 文件体积 | 315.1 MB（源 298.6 MB）✅ |

🔥 **<span style="color:#e74c3c">成品即 [[总结好的大纲以及笔记/学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf|第 9–45 篇 合集（附目录）]]：726 页、37 篇、目录可点击、书签可按篇跳转。</span>**

## 8. 使用建议与遗留事项

- 📌 **<span style="color:#2980b9">口诀：结构改完再取页。`insert_pdf` / `insert_page` / 删除页 / reload 之后，一律用 `doc[i]` 重新获取 Page，绝不复用旧引用。</span>**
- 📌 **<span style="color:#2980b9">补充（2026-12-06）：`new_page(pno=…)` 插页同样会让旧 Page 变孤儿——插入目录/封面页后，一律用 `doc[i]` 重新取页再绘制。</span>**
- 💡 **<span style="color:#2980b9">页码口径：`doc.set_toc()` 的书签页码从 1 开始；`insert_link({"kind": LINK_GOTO, ...})` 的目标 `page` 从 0 开始——两者差 1，批量生成目录时最易错。</span>**
- 🚨 **<span style="color:#e67e22">遇到 `orphaned object` / `'NoneType' object has no attribute 'is_pdf'` 时，排查顺序应为：Page 获取时机 → 文档是否经历结构修改 → 最后才怀疑库版本。重装库、换字体、重导 PDF 都是无效操作。</span>**
- 一次性脚本 `_merge_pdf_9_45.py` 与最小复现 `_repro_orphan.py` 已按临时文件清理规则删除；需要复跑时照本文第 4 节重建即可。
- 遗留事项：无。

## 🔁 复发记录（2026-12-06 12:54）：插入目录页后旧 Page 失效（紧凑版 v4 排版）

重排《第 9–45 篇 合集（紧凑版）》时，正文渲染完成后用 `doc.new_page(pno=1)` / `doc.new_page(pno=2)` 在封面之后插入两页目录，紧接着对插入时返回的 Page 对象调用 `register()`（`insert_font`），首张目录页即报同文案：

```text
passages: 37
missing: []
Traceback (most recent call last):
  File "...\资料库\中间文件\脚本\_compact_merge_9_45_v4.py", line 489, in main
    draw_toc_pages(doc, toc_rows, start_records)
  File "...\_compact_merge_9_45_v4.py", line 408, in draw_toc_pages
    register(p1)
  File "...\_compact_merge_9_45_v4.py", line 174, in register
    page.insert_font(fontname=name, fontfile=path)
ValueError: orphaned object: parent is None
```

🔥 **<span style="color:#e74c3c">与首发完全同根因：第二次 `new_page()` 插入页后，第一次返回的 Page 对象立刻变成孤儿——旧引用失效不只发生在 `insert_pdf()`，任何改动页树的操作（含 `new_page(pno=…)` 夹插）都会触发，且同样延迟到下一次 Page 调用才暴露。</span>**

处置（插入完成后按索引重取）：

```python
doc.new_page(pno=1, width=W, height=H)
doc.new_page(pno=2, width=W, height=H)
# 注意：插入页面会使此前取得的 Page 对象失效（orphaned object），必须按索引重新取回
p1 = doc[1]
p2 = doc[2]
register(p1)
register(p2)
```

验证：`--dry` 空跑阶段即暴露此错（未写盘、无半成品）；修复后空跑三轮调参（336 → 303 → 296 页），正式落盘一次通过——296 页 / 39 书签 / 目录链接 19+18 / 24.1 MB。
