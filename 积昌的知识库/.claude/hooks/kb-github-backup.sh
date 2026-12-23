#!/usr/bin/env bash
# ============================================================
# 知识库 GitHub 增量备份脚本（单一目录）
# ------------------------------------------------------------
# 用法：bash .claude/hooks/kb-github-backup.sh
# 说明：将知识库备份范围增量同步到本地镜像仓库 D:/jichang-backup
#       的单一目录「积昌的知识库/」，git add -A + commit + push，
#       仅提交变更与新增文件（未改动文件跳过），完成后更新标记。
# 备份范围（固定，与远程最新快照一致）：
#   .claude .claudian .obsidian AGENTS.md CLAUDE.md
#   总结好的大纲以及笔记 自动维护知识库
# 不备份（排除）：
#   lark-resources、lark-im-resources、
#   飞书智能助手、收件箱 等大体积/临时资源目录
#   （2026-08-29 起：智能助手已移入 总结好的大纲以及笔记/个人/技能/AI/智能助手的配置/，
#   其 config.json 含 API 密钥、logs/积昌 为运行态，一律排除，防密钥泄露）
# ============================================================
set -u

VAULT="$(cd "$(dirname "$0")/../.." && pwd)"
BACKUP_DIR="D:/jichang-backup"
TARGET="$BACKUP_DIR/积昌的知识库"
REPO_URL="https://github.com/xieji-star/jichang-zhishiku.git"

ITEMS=(.claude .claudian .obsidian AGENTS.md CLAUDE.md "总结好的大纲以及笔记" "自动维护知识库")

# 网络出口：国内直连 GitHub 会被重置/超时，必须经本机代理。
# 本机代理（Vortex / mihomo 内核）mixed 端口 7897（可用 KB_GIT_PROXY 覆盖）。
# ⚠️ 代理端口会随客户端升级/重装漂移（历史用过 4780）。失效时脚本会报
#    "Failed to connect to github.com port 443 via 127.0.0.1"——此时用
#    `netstat -ano | findstr LISTENING` 找到实际 mixed 端口，覆盖 KB_GIT_PROXY 即可。
# 用 http_proxy/https_proxy 环境变量让 git（libcurl）走代理——只对本脚本内的 git 生效，
# 不改动任何 git config（全局/仓库配置均保持原样）。
GIT_PROXY="${KB_GIT_PROXY:-http://127.0.0.1:7897}"
export http_proxy="$GIT_PROXY"
export https_proxy="$GIT_PROXY"

# 网络重试：应对 GitHub 瞬时 SSL/网络抖动（最多 4 次，间隔 3s）
retry() {
  local n=1 max=4 delay=3
  until "$@"; do
    if [ "$n" -ge "$max" ]; then return 1; fi
    echo "  ⏳ 网络重试第 ${n} 次: $*"
    sleep "$delay"
    n=$((n+1))
  done
}

echo "=== [1/5] 确保镜像仓库 $BACKUP_DIR ==="
if [ ! -d "$BACKUP_DIR/.git" ]; then
  echo "镜像仓库不存在，首次克隆（仅最新提交）..."
  git clone --depth 1 --filter=blob:none --no-checkout "$REPO_URL" "$BACKUP_DIR" || { echo "❌ 克隆失败"; exit 1; }
  git -C "$BACKUP_DIR" sparse-checkout init --cone
  git -C "$BACKUP_DIR" sparse-checkout set "积昌的知识库"
  git -C "$BACKUP_DIR" checkout || { echo "❌ 检出失败"; exit 1; }
fi

echo "=== [2/5] git pull 拉取远端最新 ==="
retry git -C "$BACKUP_DIR" pull --quiet || { echo "❌ git pull 失败"; exit 1; }
mkdir -p "$TARGET"

echo "=== [3/5] 增量同步备份范围（robocopy，经 Python 传中文路径）==="
WIN_VAULT="$(cygpath -w "$VAULT")"
WIN_TARGET="$(cygpath -w "$TARGET")"
ITEMS_STR="$(IFS='|'; echo "${ITEMS[*]}")"
if ! PYTHONUTF8=1 python - "$WIN_VAULT" "$WIN_TARGET" "$ITEMS_STR" <<'PY'
import os, subprocess, sys, shutil
vault, backup, items_str = sys.argv[1], sys.argv[2], sys.argv[3]
items = [i for i in items_str.split("|") if i]

# 敏感/运行态内容排除（不进 GitHub 公开仓库）：
#   ROBO_EXTRA = robocopy 额外参数（优先避免复制）
#   CLEANUP    = 同步后强制清理的相对路径（防 /MIR 残留历史数据）
ROBO_EXTRA = {
    ".claudian": ["/XD", "sessions"],   # Claude 会话运行态目录（含密钥/对话记录）
    # draw.io 插件的客户端本体（约 147MB，3412 个文件），可随时重新下载，不进公开仓库
    ".obsidian": ["/XD", "plugins/drawio/webapp"],
    "总结好的大纲以及笔记": ["/XD",
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/logs",
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/积昌",
        # 超 GitHub 单文件 100MB 上限的大文件，排除以免 push 被拒：
        #   废才俱乐部-我用AI搭了一个分镜师团队.mp4（113.9MB，内嵌视频）
        "/XF", "废才俱乐部-我用AI搭了一个分镜师团队.mp4",
        #   45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf（315.1MB，2026-12-14 首次全量补传时发现）
        "45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf",
        #   AI开发平台演示视频.zip（288.1MB，2026-12-14 首次全量补传时发现）
        "AI开发平台演示视频.zip",
        # Sensitive deployment note: contains a real API key; never copy it to the public backup. / 敏感部署文档含真实 API key，禁止进入公开备份。
        "本地部署短视频分析程序介绍文档.md",
    ],
}
CLEANUP = {
    ".claudian": ["sessions"],
    ".obsidian": ["plugins/drawio/webapp"],
    "总结好的大纲以及笔记": [
        "实习就业/实习岗位/创业黑马——数智科技部门/全自动爬取短视频、推文爆款程序/本地部署短视频分析程序介绍文档.md",
        # 兼容旧目录结构，防止历史残留再次进入备份。/ Keep the legacy path so stale mirrored copies are removed too.
        "实习就业/创业黑马——数智科技部门/全自动爬取短视频、推文爆款程序/本地部署短视频分析程序介绍文档.md",
        # 智能助手配置（2026-08-29 迁移入此目录）：排除密钥与运行态
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/config.json",
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/logs",
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/admin_state.json",
        "技能/AI/智能助手的配置/飞书智能助手/飞书智能助手/积昌",
        # 大体积内嵌视频（113.9MB），强制清理以防 /MIR 残留（见 ROBO_EXTRA）
        "技能/自媒体/AI短剧/附件资料/废才俱乐部-我用AI搭了一个分镜师团队.mp4",
        # 超 GitHub 单文件 100MB 上限的大文件，强制清理以防 /MIR 残留（见 ROBO_EXTRA）
        "学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf",
        "实习就业/作品集AAA/AI开发平台演示视频.zip",
    ],
    "自动维护知识库": [".obsidian/plugins/infio-copilot/data.json"],
}
failed = 0
for item in items:
    src = os.path.join(vault, item)
    dst = os.path.join(backup, item)
    if not os.path.exists(src):
        print("  ⚠ 跳过（源不存在）:", item)
        continue
    if os.path.isdir(src):
        os.makedirs(dst, exist_ok=True)
        cmd = ["robocopy", src, dst, "/MIR", "/R:2", "/W:2", "/NFL", "/NDL", "/NJH", "/NJS"]
        cmd += ROBO_EXTRA.get(item, [])
        r = subprocess.run(cmd, capture_output=True)
        rc = r.returncode
        if 0 <= rc <= 7:
            print("  ✔ 同步:", item)
        else:
            print("  ❌ 同步失败:", item, "(rc=%d)" % rc)
            failed = 1
    else:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        print("  ✔ 同步:", item)
    # 同步后清理敏感/运行态路径（防止 /MIR 不清理已存在的排除项）
    for rel in CLEANUP.get(item, []):
        p = os.path.join(dst, rel)
        if os.path.isdir(p):
            shutil.rmtree(p, ignore_errors=True)
            print("  🧹 已排除目录:", rel)
        elif os.path.isfile(p):
            os.remove(p)
            print("  🧹 已排除文件:", rel)
sys.exit(failed)
PY
then
  echo "❌ 同步存在失败项，中止上传"
  exit 1
fi

echo "=== [4/5] git add -A + commit + push ==="
git -C "$BACKUP_DIR" add -A
if git -C "$BACKUP_DIR" diff --cached --quiet; then
  echo "  无变更，跳过提交与推送。"
else
  git -C "$BACKUP_DIR" commit --quiet -m "知识库备份 $(date '+%Y-%m-%d')（增量）" || { echo "❌ commit 失败"; exit 1; }
  retry git -C "$BACKUP_DIR" push --quiet || { echo "❌ push 失败"; exit 1; }
  echo "  已提交并推送变更。"
fi

echo "=== [5/5] 更新 .last-github-backup ==="
echo "$(date '+%Y-%m-%d')" > "$VAULT/.last-github-backup"
echo "✅ 增量备份完成。"
