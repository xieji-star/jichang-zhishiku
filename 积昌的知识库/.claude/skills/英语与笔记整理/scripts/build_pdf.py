# -*- coding: utf-8 -*-
"""把 <workdir>/_exr_pages/page_*.png 合成 A4 纵向 PDF。

用法：python build_pdf.py <workdir> [输出文件名]
  - 默认输出 <workdir>/_out.pdf
  - 页面按文件名里的数字排序（page_2 排在 page_10 前）
  - 宽 > 2600px 的位图自动降采样（shrink），控制 PDF 体积
依赖：PyMuPDF（pip install pymupdf）
"""
import sys
from pathlib import Path

import fitz

sys.stdout.reconfigure(encoding="utf-8")

workdir = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
outname = sys.argv[2] if len(sys.argv) > 2 else "_out.pdf"

SRC = workdir / "_exr_pages"
OUT = workdir / outname

W, H = 595.276, 841.890          # A4 pt

pngs = sorted(SRC.glob("page_*.png"), key=lambda p: int(p.stem.split("_")[1]))
if not pngs:
    print(f"ERROR: {SRC} 下没有 page_*.png", file=sys.stderr)
    sys.exit(1)

doc = fitz.open()
for png in pngs:
    pix = fitz.Pixmap(str(png))
    if pix.width > 2600:
        pix.shrink(1)
    page = doc.new_page(width=W, height=H)
    page.insert_image(page.rect, pixmap=pix)
doc.save(str(OUT), deflate=True)
doc.close()
print(f"[OK] {len(pngs)} 页 -> {OUT}  {OUT.stat().st_size:,} 字节")
