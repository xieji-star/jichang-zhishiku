---
title: "知识库增量备份单次 push 被重置（积压过大 + 超 100MB 大文件）"
type: "知识库 FAQ / 报错记录"
date: 2026-12-14
created: 2026-12-14
updated: 2026-12-14
environment: "🏠 本地（Windows 11 / git 2.54.0.windows.1 / 代理 127.0.0.1:7897 / 镜像仓库 D:/jichang-backup）"
tags:
  - 报错
  - 知识库FAQ
  - GitHub
  - git-push
  - RPC-failed
  - curl-55
  - Connection-was-reset
  - 大文件超限
  - 分批推送
  - 代理
source: "2026-12-14 定期 GitHub 增量备份执行 bash .claude/hooks/kb-github-backup.sh 时 push 连续失败（RPC failed; curl 55 Send failure: Connection was reset）"
---

# 🧵 知识库增量备份单次 push 被重置（积压过大 + 超 100MB 大文件）

> [!summary] 📊 报错统计速览（截至 2026-12-14）
> 🔥 **本文档共记录 <span style="color:#e74c3c">1 次报错/修复事件</span>**（2026-12-14 原始事件 1 次，暂无复发）。主根因拆分为两个：**① 单次 push 积压体量过大（74 天增量 1817 文件 / 1.37GB）经代理长传输被重置（台账 N25）**；**② 备份镜像含超 GitHub 单文件 100MB 上限的大文件（台账 F40）**。
>
> | 根因 | 台账累计 | 主要发生地 |
> |------|:---:|------|
> | 🔴 单次 push 积压体量过大（74 天 / 1.37GB）经代理长传输被重置 | **1** | 44 |
> | 🔴 备份镜像含超 GitHub 100MB 单文件上限的大文件（315.1MB PDF / 288.1MB ZIP） | **1** | 44 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]。

> [!SUMMARY] 📌 结论摘要
> 2026-12-14 执行每周 GitHub 增量备份时，`git push` 连续报 `error: RPC failed; curl 55 Send failure: Connection was reset`（重试变体：`schannel: server closed abruptly (missing close_notify)`、`Proxy CONNECT aborted`），脚本最终报 `❌ push 失败`。三层诊断定位：<span style="color:#e74c3c">**不是代理端口配错，而是 74 天积压把"增量"变成了全量**</span>——上次备份停在 2026-10-01，本次待推 **1817 个文件 / 未压缩约 1370.1 MB**，经代理单次长传输被中途重置；同时镜像里还有两个**超过 GitHub 单文件 100MB 硬上限**的大文件（315.1MB PDF、288.1MB ZIP），即便传完也会被仓库拒收。修复分两步：<span style="color:#2980b9">**① 从镜像工作区剔除两个超限大文件（源 vault 原件保留）；② 软重置未推送的单一提交，按目录切成 6+1 批（每批约 20–170 MB）逐批 add/commit/push**</span>。7 个批次全部推送成功，远端 HEAD 与本地一致（`33153d2`），`.last-github-backup` 已更新；并已把两个大文件固化进备份脚本的 `/XF` 与 `CLEANUP` 排除表，防止日后重新同步。

> [!info] 📍 与既有 GitHub 档案的区别（同族不同根因，务必区分）
> - [[28-git clone GitHub大仓库被连接重置（RPC failed curl 56）]]（**N20**）——**clone 方向**、裸直连、`curl 56 Recv failure`，修法是 `http.version=HTTP/1.1` + tarball 绕过；
> - [[12-GitHub推送被Secret-Scanning拦截（快照含API密钥）]]（**F13**）——push 被拒，但根因是**快照含真实密钥**，与传输无关；
> - **本文**——**push 方向**、已走代理、`curl 55 Send failure`，根因是<span style="color:#e67e22">**积压体量过大 + 超 100MB 单文件**</span>，修法是**剔除超限文件 + 分批推送**。

> [!note] 🔗 相关笔记
> - [[28-git clone GitHub大仓库被连接重置（RPC failed curl 56）]] —— 同族「大传输被重置」，方向与修法不同
> - [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]] —— 备份脚本的代理配置类问题
> - [[12-GitHub推送被Secret-Scanning拦截（快照含API密钥）]] —— 另一次 push 被拒（密钥泄漏，非传输）
> - [[00-报错统计台账]] —— 全局统计口径

## 🧭 快速索引

- 🧨 [[#🧨 一、报错概况|报错概况]]
- 🔍 [[#🔍 二、根因分析（三层诊断）|根因分析（三层诊断）]]
- 🧪 [[#🧪 三、诊断数据|诊断数据]]
- 🔧 [[#🔧 四、修复过程|修复过程]]
- 🧱 [[#🧱 五、遇到的问题（踩坑）|遇到的问题（踩坑）]]
- ✅ [[#✅ 六、验证结果|验证结果]]
- 📌 [[#📌 七、使用建议与遗留事项|使用建议与遗留事项]]

## 🧨 一、报错概况

**触发任务**：2026-12-14 定期 GitHub 增量备份（距上次备份 2026-10-01 已 **74 天**）。

**执行命令**：

```bash
bash .claude/hooks/kb-github-backup.sh
```

**报错原文（关键行）**：

```text
error: RPC failed; curl 55 Send failure: Connection was reset
fatal: the remote end hung up unexpectedly
```

**重试变体**（同一根因的常见不同文案，供日后关键词匹配）：

| 变体文案 | 含义 |
|---------|------|
| `RPC failed; curl 55 Send failure: Connection was reset` | <span style="color:#2980b9">RPC（远程过程调用）</span>上传过程中连接被对端/中间设备重置 |
| `schannel: server closed abruptly (missing close_notify)` | <span style="color:#2980b9">schannel（Windows 的 TLS 实现）</span>发现服务器异常断开，缺少 TLS 关闭通知 |
| `Proxy CONNECT aborted` | 经代理的 CONNECT 隧道被中断 |
| `❌ push 失败`（脚本重试 4 次后的最终输出） | 备份脚本判定推送失败并中止 |

> <span style="color:#e74c3c">**关键特征：小请求全通、大传输必断**</span>——`api.github.com/zen` 快速返回 200、`github.com` 约 25 秒返回 200，直连返回 000（不可用）；说明**不是连不上，而是大体量长传输经代理时被掐断**。

## 🔍 二、根因分析（三层诊断）

### ① 文件层（报错对象本身）——**超限文件根因（F40）**

- 镜像仓库 `D:/jichang-backup` 中存在两个**超过 GitHub 单文件 100MB 硬上限**的文件：
  - `积昌的知识库/总结好的大纲以及笔记/学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf` —— <span style="color:#e67e22">**315.1 MB**</span>
  - `积昌的知识库/总结好的大纲以及笔记/实习就业/作品集AAA/AI开发平台演示视频.zip` —— <span style="color:#e67e22">**288.1 MB**</span>
- 判据：GitHub 对**单个文件**有 100MB 硬性上限，超限会在推送后段被拒绝（错误码 GH001），<span style="color:#e74c3c">**即使网络传完，push 也不可能成功**</span>——属于必须在推送前处理的阻塞项。

### ② 环境/传输层（当前链路）——**传输根因（N25）**

- 本机访问 GitHub **必须经代理**：直连 `github.com` 返回 `000`（不可用），代理为 `http://127.0.0.1:7897`（<span style="color:#2980b9">mixed 端口，代理客户端的混合入站端口</span>）。
- 增量体量已统计：`origin/main..HEAD` 共 **1817 个文件**，`git rev-list --objects` + `git cat-file --batch-check` 求和得**未压缩总量约 1370.1 MB**。
- git 已配置 `http.version=HTTP/1.1`（关闭 HTTP/2 多路复用）与 `http.postBuffer=524288000`（<span style="color:#2980b9">本地发送缓冲，约 500MB</span>），仍然失败——说明问题不在 HTTP/2，而在**单次传输体量本身超出代理链路的稳定承载能力**。

### ③ 流程层（备份机制）——**放大因素**

- 备份本应每周增量执行，单次只推少量变更；本次因 **74 天未执行**，增量一次性膨胀到接近全量（1817 文件 / 1.37GB），把"平时几十 MB 的小推送"变成了"单次 1GB 级长传输"。
- 备份脚本原先只排除了一个 113.9MB 的 mp4，**没有覆盖全部超 100MB 文件**，也没有"大体量自动分批"机制——两个新增大文件便成了阻塞项。

> <span style="color:#e74c3c">**主根因判定**：① 单次 push 积压体量过大（74 天 / 1817 文件 / 约 1.37GB）经代理长传输被重置；② 镜像含两个超过 GitHub 100MB 单文件上限的大文件，构成必然拒收的阻塞项。二者互相叠加，导致 push 连试 4 次均失败。</span>

## 🧪 三、诊断数据

| 检查项 | 命令 / 方法 | 结果 | 判读 |
|--------|------------|------|------|
| 上次备份日期 | 读取 `.last-github-backup` | `2026-10-01` | 积压 **74 天** |
| 待推文件数 | `git diff --name-only origin/main..HEAD \| wc -l` | **1817** | 增量≈全量 |
| 未压缩总量 | `git rev-list --objects` + `cat-file --batch-check` 求和 | **约 1370.1 MB** | 单次传输过大 |
| 超限文件 | 逐文件体积排查 | 315.1MB PDF、288.1MB ZIP | 超 100MB 硬上限 |
| GitHub API 连通 | `curl https://api.github.com/zen` | 200，快速 | 小请求通 |
| GitHub 主页连通 | `curl https://github.com` | 200，约 25s | 小请求通但慢 |
| 直连 GitHub | 不走代理 curl | **000** | 必须走代理 |
| 代理端口 | `netstat -ano \| findstr 7897` | LISTENING（node.exe） | 代理存活 |
| git 传输配置 | `git config --get http.version` / `http.postBuffer` | `HTTP/1.1` / `524288000` | 已做常规优化仍失败 |
| 分批后单批体积 | 按目录统计 | 约 20–170 MB/批 | 代理可承载 |

## 🔧 四、修复过程

### 步骤 1：软重置未推送的单一积压提交

```bash
git -C D:/jichang-backup reset --soft origin/main
git -C D:/jichang-backup reset
```

- 目的：把 `c72c1db 知识库备份 2026-12-14（增量）` 这一个"全量级"提交拆回工作区，改为**分批提交**。

### 步骤 2：从镜像工作区剔除两个超限大文件（源 vault 原件保留）

```text
积昌的知识库/总结好的大纲以及笔记/学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf
积昌的知识库/总结好的大纲以及笔记/实习就业/作品集AAA/AI开发平台演示视频.zip
```

- <span style="color:#e74c3c">**只删镜像仓库里的副本**</span>，`D:\积昌的知识库` 中的原文件完好无损；这两个文件从此不进 GitHub 备份。

### 步骤 3：按目录切分为 6+1 批，逐批 add / commit / push

每批最多重试 4 次（间隔 3 秒），全部经代理 `http://127.0.0.1:7897` 推送：

| 批次 | 提交信息 | 覆盖范围 | 结果 |
|:---:|---------|---------|:---:|
| 1/6 | 知识库备份 2026-12-14（增量 1/6 配置与杂项） | `.claude` `.claudian` `.obsidian` `AGENTS.md` `CLAUDE.md` `自动维护知识库` 及杂项目录 | ✅ |
| 2/6 | 知识库备份 2026-12-14（增量 2/6 实习就业） | `总结好的大纲以及笔记/实习就业` | ✅ |
| 3/6 | 知识库备份 2026-12-14（增量 3/6 个人） | `总结好的大纲以及笔记/个人` | ✅ |
| 4/6 | 知识库备份 2026-12-14（增量 4/6 学校） | `学校/比赛`、`工具`、`相关工作流程`、`保研&评奖评优`、`校园大使` | ✅ |
| 5/6 | 知识库备份 2026-12-14（增量 5/6 课程） | `学校/课程/大二上`、`作业`（`AI`/`自媒体` 目录不存在，自动跳过） | ✅ |
| 6/6 | 知识库备份 2026-12-14（增量 6/6 英语课程） | `学校/课程/英语`（已剔除 315.1MB PDF） | ✅ |
| 7/7 | 知识库备份 2026-12-14（增量 7/7 收尾） | 其余遗漏变更（含已删除目录） | ✅ |

- 结果提交链：`4fcf302 → fd33cf6 → 37f23ab → 9714db5 → 6e9efc5 → 65374c5 → 33153d2`。

### 步骤 4：固化修复到备份脚本（防复发）

修改 `.claude/hooks/kb-github-backup.sh`：

1. `ROBO_EXTRA["总结好的大纲以及笔记"]` 增加 `/XF` 排除两个文件名：
   - `45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf`
   - `AI开发平台演示视频.zip`
2. `CLEANUP["总结好的大纲以及笔记"]` 增加两条相对路径（防止 `/MIR` 残留）：
   - `学校/课程/英语/45篇短文搞定3500词 第9-45篇 合集（附目录）.pdf`
   - `实习就业/作品集AAA/AI开发平台演示视频.zip`
3. `bash -n .claude/hooks/kb-github-backup.sh` 语法校验通过。

## 🧱 五、遇到的问题（踩坑）

1. **定期备份不能拖**：74 天不备份，增量会膨胀成全量，原本几十 MB 的推送变成 1.37GB 长传输——<span style="color:#e74c3c">**备份频率是第一道防线**</span>。
2. **小请求通 ≠ 大传输能成**：`api.github.com/zen` 秒回 200、`github.com` 25 秒 200，但 1GB 级 push 仍被重置；排查时必须把"连通性"和"长传输稳定性"分开测。
3. **超 100MB 文件必须预检**：GitHub 的 100MB 是**单文件硬上限**，超了必然拒收（GH001）；备份范围里新增素材时要先扫一遍文件体积。
4. **分批是有效解法**：同一代理链路，单批 20–170MB 全部成功——说明代理能扛"中小批量长传输"，扛不住"单次 1GB+ 长传输"。
5. **后台脚本日志缓冲坑**：Python 脚本重定向输出时未加 `-u`，进程结束前日志文件为空；排查进度改用 `git log --oneline` 观察镜像提交即可。
6. **镜像里的改名/删除目录告警无碍**：`could not open directory ...第38篇...` 是镜像工作区中目录已改名/删除的告警，删除操作被收尾批次正常收录，不影响推送。

## ✅ 六、验证结果

| 验证项 | 命令 | 结果 |
|--------|------|------|
| 远端与本地一致 | `git ls-remote origin main` vs `git rev-parse HEAD` | ✅ 均为 `33153d2fa682aaa2a4b695ccab5da6d830ae044a` |
| 推送同步状态 | `git status -sb` | ✅ `## main...origin/main`（无 ahead/behind） |
| 7 个提交全部推送 | `git log --oneline -8` | ✅ 6+1 批全部成功 |
| 超限大文件未入库 | `git cat-file -e HEAD:<path>` | ✅ 两个文件均不存在于仓库 |
| 备份标记更新 | 读取 `.last-github-backup` | ✅ `2026-12-14` |
| 备份脚本语法 | `bash -n .claude/hooks/kb-github-backup.sh` | ✅ 通过 |

## 📌 七、使用建议与遗留事项

- <span style="color:#2980b9">**维持每周备份节奏**</span>：积压越久、单次传输越大、失败概率越高；如长时间未备份，先按本档流程评估增量体量（文件数 / 未压缩总量）再推送。
- **新增素材先做体积预检**：单个文件 >100MB 的一律加入备份脚本 `ROBO_EXTRA`（`/XF`）与 `CLEANUP`，不进 GitHub；源 vault 原文件照常保留。
- **再遇 `RPC failed; curl 55` 的处置顺序**：① 查待推体量（`origin/main..HEAD` 文件数与总大小）→ ② 查是否有超 100MB 文件 → ③ 按目录分批推送（每批 ≤ 约 200MB）→ ④ 每批重试 4 次仍失败再查代理链路。
- **遗留事项**：两个超限大文件（315.1MB PDF、288.1MB ZIP）仍保留在本地知识库，GitHub 端不备份；如未来需要云端留存，可另行压缩分卷（每卷 <100MB）后再纳入备份范围。

> [!WARNING] ⚠️ 记录诚实性说明
> 本次修复同时做了"剔除大文件"与"分批推送"两个动作，无法单独隔离出"哪一个动作是成功的必要条件"；但从证据链看——单批 20–170MB 全部成功、单次 1.37GB 全部失败——**"单次传输体量过大"是充分解释**；而两个 >100MB 文件（GitHub 硬上限）属于无论网络如何都必然失败的独立阻塞项。
