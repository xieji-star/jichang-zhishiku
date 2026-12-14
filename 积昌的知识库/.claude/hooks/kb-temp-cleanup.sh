#!/usr/bin/env bash
# ============================================================
# 知识库中间文件自动清理脚本（SessionEnd hook）
# ------------------------------------------------------------
# 触发时机：每次工作结束（会话结束）时自动运行
# 清理对象：
#   1) 知识库根目录的临时输出/测试文件（_*.txt、_test_*.pdf、_test_*.png、_preview_bg/、临时_* 等）
#   2) 根目录损坏路径文件（F:积昌的知识库）、临时脚本（*_update_doc_*.py）、
#      命名错误的重名 .md、未完成的模型下载（*.part）
#   3) 资料库/中间文件/lark-resources 下的中间产物（认证二维码、学员案例提取、群消息图片、近期爆款 dump）
#   4) 资料库/中间文件/lark-im-resources 下的所有下载/转换中间文件（保留空目录）
#   5) 全库范围内以 _ 开头且以 img 结尾的图片中间产物文件夹（_pdf_img、_sany_img 等
#      PDF 转图/材料图片下载提取产物，可随时由源文件重新生成；资料库/源文件/ 保留目录除外）
#   6) Claudian 会话记录：删除超过 30 天未使用（按 lastActivityAt 判断，非创建时间）的会话元数据
# 保留对象：
#   - 资料库/中间文件/lark-resources/数字人口播脚本发音处理.html （TTS 纠错工具，业务在用）
#   - 根目录标记文件 .last-github-backup / .last-wiki-maintain / .last-maintenance-prompt
#   - 30 天内使用过的 Claudian 会话（.claudian/sessions 及其 devices 子目录）
#   - 其余所有已整理笔记、技能、配置
# 安全：所有 rm 均带 -f，文件不存在时不报错；set -u 仅防未定义变量。
# ============================================================
set -u

VAULT="$(cd "$(dirname "$0")/../.." && pwd)"
[ -n "$VAULT" ] || exit 0

# ---- 1. 根目录临时输出 / 测试文件 ----
rm -f "$VAULT"/_*.txt 2>/dev/null
rm -f "$VAULT"/_test_*.pdf 2>/dev/null
rm -f "$VAULT"/_test_*.png 2>/dev/null
rm -f "$VAULT"/临时_* 2>/dev/null
rm -f "$VAULT"/_preview_*.png 2>/dev/null
rm -rf "$VAULT"/_preview_bg 2>/dev/null

# ---- 2. 根目录损坏/临时/重复文件 ----
rm -f "$VAULT/F:积昌的知识库" 2>/dev/null
rm -f "$VAULT"/积昌的知识库\ -\ 副本_update_doc_*.py 2>/dev/null
rm -f "$VAULT"/积昌的知识库\ -\ 副本总结好的大纲* 2>/dev/null
rm -f "$VAULT"/.yolov8m-seg.pt.*.part 2>/dev/null

# ---- 3. 资料库/中间文件/lark-resources 中间产物（保留 数字人口播脚本发音处理.html）----
rm -f "$VAULT"/资料库/中间文件/lark-resources/_*.png 2>/dev/null
rm -f "$VAULT"/资料库/中间文件/lark-resources/近期爆款-3人小组.txt 2>/dev/null
rm -f "$VAULT"/资料库/中间文件/lark-resources/近期爆款-可读版.txt 2>/dev/null
rm -rf "$VAULT"/资料库/中间文件/lark-resources/学员案例提取 2>/dev/null
rm -rf "$VAULT"/资料库/中间文件/lark-resources/学员案例打包文件 2>/dev/null
rm -rf "$VAULT"/资料库/中间文件/lark-resources/群消息图片 2>/dev/null

# ---- 4. 资料库/中间文件/lark-im-resources 下载/转换中间文件（保留空目录）----
if [ -d "$VAULT/资料库/中间文件/lark-im-resources" ]; then
  rm -rf "$VAULT"/资料库/中间文件/lark-im-resources/* 2>/dev/null
fi

# ---- 5. 全库图片中间产物文件夹（以 _ 开头且以 img 结尾：_pdf_img、_sany_img 等；资料库/源文件/ 保留目录除外，直接剪枝跳过整棵子树）----
find "$VAULT" -path "$VAULT/源文件" -prune -o -type d -name "_*img" -prune -exec rm -rf {} + 2>/dev/null

# ---- 6. Claudian 会话记录：清理 30 天未使用的会话（按 lastActivityAt 判断，不看创建时间/文件时间）----
# 规则：只删除 .meta.json 中 lastActivityAt（旧格式回退 updatedAt / lastResponseAt）早于
#       “当前时间 - 30 天”的会话；无法解析或缺少时间字段的文件一律跳过（安全优先）。
# 范围：.claudian/sessions 及其 devices 子目录；30 天内使用过的会话全部保留。
# 可用环境变量 CLAUDIAN_SESSION_MAX_AGE_DAYS 覆盖保留天数（默认 30，最小 1）。
# @sync claudian-session-cleanup v1
SESS_DIR="$VAULT/.claudian/sessions"
if [ -d "$SESS_DIR" ]; then
  PY_BIN=""
  for c in python3 python; do
    if command -v "$c" >/dev/null 2>&1 && "$c" -c "" >/dev/null 2>&1; then
      PY_BIN="$c"
      break
    fi
  done
  if [ -n "$PY_BIN" ]; then
    SESS_DIR_WIN="$SESS_DIR"
    if command -v cygpath >/dev/null 2>&1; then
      SESS_DIR_WIN="$(cygpath -w "$SESS_DIR")"
    fi
    PYTHONUTF8=1 "$PY_BIN" - "$SESS_DIR_WIN" "${CLAUDIAN_SESSION_MAX_AGE_DAYS:-30}" <<'PYCLEAN' 2>/dev/null || true
import json, os, sys, time
try:
    days = max(1, int(sys.argv[2]))
except (TypeError, ValueError):
    days = 30
cutoff = (time.time() - days * 86400) * 1000
for root, _dirs, files in os.walk(sys.argv[1]):
    for fn in files:
        if not fn.endswith(".meta.json"):
            continue
        path = os.path.join(root, fn)
        try:
            with open(path, encoding="utf-8") as f:
                meta = json.load(f)
            last = None
            for key in ("lastActivityAt", "updatedAt", "lastResponseAt"):
                value = meta.get(key)
                if type(value) in (int, float):
                    last = value
                    break
            if last is not None and last < cutoff:
                os.remove(path)
        except (OSError, ValueError):
            continue
PYCLEAN
  fi
fi

exit 0
