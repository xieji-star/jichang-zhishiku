---
title: "git clone GitHub 大仓库被连接重置（RPC failed / curl 56 / Connection was reset）"
type: "知识库 FAQ / 报错记录"
date: 2026-10-02
created: 2026-10-02
updated: 2026-10-02
environment: "🏠 本地（Windows 11 / git 2.54.0.windows.1 / 系统代理 ProxyEnable=1 指向 127.0.0.1:7897 但无监听）"
tags:
  - 报错
  - 知识库FAQ
  - GitHub
  - git
  - clone
  - Connection-was-reset
  - RPC-failed
  - curl-56
  - 直连长传输
  - 代理
source: "2026-10-02 从 GitHub 下载 nature-skills skill 项目时，git clone --depth 1 报 error: RPC failed; curl 56 Recv failure: Connection was reset"
---

# 🧵 git clone GitHub 大仓库被连接重置（RPC failed / curl 56）

> [!summary] 📊 报错统计速览（截至 2026-10-02）
> 🔥 **本文档共记录 <span style="color:#e74c3c">1 次报错/修复事件</span>**（2026-10-02 原始事件 1 次，暂无复发）。主根因为 **「裸 `git clone` 直连 GitHub 大仓库，长传输（git-upload-pack sideband 流）中途被连接重置」**（台账 N20，累计 1 次）。
>
> | 根因 | 台账累计 | 主要发生地 |
> |------|:---:|------|
> | 🔴 裸 git clone 直连 GitHub，大仓库长传输中途被 RESET（未走代理） | **1** | 28 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]。

> [!info] 📍 适用环境：🏠 本地 Windows 11
> 本文档记录**一次"下载 GitHub 项目"任务中，`git clone` 直连失败**的问题。与既有两条"GitHub 连不上"档案的<span style="color:#1e90ff">根因层次完全不同</span>，务必区分：
> - [[22-机场订阅到期导致小火箭节点清空（全站境外无法访问）]]（**N16**）——报错文案同为 `Recv failure: Connection was reset`，但根因是**代理订阅到期 / 节点清空**，属**账号有效期**问题；
> - [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]]（**N19**）——根因是**备份脚本把代理端口写死**，属**脚本配置脱节**问题；
> - **本文**——压根**没有走代理**（裸直连），是 **git 长传输本身被重置**，属**传输/协议层**问题。

> [!SUMMARY] 📌 结论摘要
> 从 GitHub 下载 `nature-skills` 项目时，`git clone --depth 1`（克隆到 F 盘）连报 `error: RPC failed; curl 56 Recv failure: Connection was reset`，进度条卡在 **"56499 bytes of body are still expected"** 后 `early EOF`。逐层排查发现：<span style="color:#e74c3c">**不是机场订阅到期、不是代理端口写死，而是本次 clone 根本没走代理**</span>——`git` 未配置 `http.proxy`（全局为空），而系统代理虽 `ProxyEnable=1` 指向 `127.0.0.1:7897`，该端口却<span style="color:#ff8c00">**无进程监听**</span>（代理客户端未运行）。于是 git 以**裸直连**方式向 `github.com` 拉取约 135 MB 的仓库，小请求能通（`git ls-remote` 成功列出分支、`curl github.com` 返 200/1.1s），但**大仓库的长传输流在 ~99.8% 处被中途 RESET**。<span style="color:#1e90ff">决定性验证：改用 **`git -c http.version=HTTP/1.1 -c http.postBuffer=524288000 clone`** 重试，一次通过（EXIT=0）；同理用 **`curl` 直下 codeload tarball**（35 MB，HTTP=200）也能绕过。</span>最终以 HTTP/1.1 clone 得到的**正式 git 仓库**替换 F 盘副本（可 `git pull` 更新），并把 20 个技能复制进 `D:\积昌的知识库\.claude\skills\`。

> [!note] 🔗 相关笔记
> - [[22-机场订阅到期导致小火箭节点清空（全站境外无法访问）]] —— 同款报错文案、不同根因（订阅到期）
> - [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]] —— git 走代理的端口问题
> - [[24-系统代理总开关关闭导致梯子开着也连不上外网（ProxyEnable=0）]] —— 系统代理开关类问题（本文叠加观察到"代理开着但客户端未运行"）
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

**触发任务**：从 GitHub 下载 "Nature Skill" 项目（`Yuan1z0825/nature-skills`）。

**执行命令**：

```bash
cd /f/Programs && git clone --depth 1 https://github.com/Yuan1z0825/nature-skills.git nature-skills
```

**报错原文**（完整）：

```text
Cloning into 'nature-skills'...
error: RPC failed; curl 56 Recv failure: Connection was reset
error: 56499 bytes of body are still expected
fetch-pack: unexpected disconnect while reading sideband packet
fatal: early EOF
fatal: fetch-pack: invalid index-pack output
```

**报错变体**（同一根因的常见不同文案，供日后关键词匹配）：

| 变体文案 | 含义 |
|---------|------|
| `curl 56 Recv failure: Connection was reset` | 传输中被对端/中间设备重置连接 |
| `RPC failed` | git 的 HTTP 远程调用失败（多为连接层） |
| `early EOF` / `unexpected disconnect while reading sideband packet` | 包体（pack）没传完就断流 |
| `fetch-pack: invalid index-pack output` | 断流导致索引打包器输出不完整 |
| `Failed to connect to github.com port 443`（若无 `via`） | 连不上（对照 [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]]，那条含 `via 127.0.0.1`） |

> <span style="color:#e74c3c">**关键特征：报错伴随"进度几乎走完才断"**（`56499 bytes ... still expected`）——说明**不是连不上**，而是**大传输中途被掐断**，这与"代理端口写死/订阅到期"的"连不上"型报错机理不同。</span>

## 🔍 二、根因分析（三层诊断）

按本 skill 的三层框架定位：

### ① 文件层（报错对象本身）
- 本例报错对象是**远程 Git 仓库**，非本地文件，跳过 PDF/文件层体检。
- 唯一相关的"体积"事实：该仓库**工作树约 135 MB**、压缩后 tarball **约 35 MB**——属"大仓库"，长传输是触发条件。

### ② 环境层（机器依赖与代理配置）——**主根因所在**
- <span style="color:#e74c3c">**`git` 未配置任何代理**</span>：`git config --global --get http.proxy` / `https.proxy` 均返回**空**。→ 本次 clone 是**裸直连** `github.com`。
- <span style="color:#ff8c00">**系统代理"开着但没人接"**</span>：注册表 `ProxyEnable = 0x1`、`ProxyServer = 127.0.0.1:7897`，但 `netstat` 显示 **7897 端口无任何进程监听**（代理客户端未运行）。这是**独立于本次报错的潜在隐患**（与 [[24-系统代理总开关关闭导致梯子开着也连不上外网（ProxyEnable=0）]] 同类：代理栈"名存实亡"）。因 git/curl 不读 WinINET 系统代理，此项**未直接影响**本次 clone，但说明本机**没有可用的代理在兜底**。

### ③ 网络/传输层（当前链路）——**触发点**
- **小请求全通**：`curl https://github.com` → 200 / 1.11s；`curl https://codeload.github.com` → 301 / 0.70s；`git ls-remote` 成功列出分支。→ <span style="color:#1e90ff">**基础连通性 OK，排除"整站被墙/断网"**</span>。
- **大传输被重置**：直连拉取 ~135 MB 仓库时中途 `Connection was reset`。`git-upload-pack` **sideband 长连接流**（服务端边打包边推送的复用通道）在国内网络下容易被中间设备干扰/重置；git 2.54 默认走 **HTTP/2**，多路复用流在弱网下更易触发 `curl 56`。

> <span style="color:#e74c3c">**主根因判定**：裸 `git clone` 直连 GitHub 大仓库，长传输流（HTTP/2 git-upload-pack）中途被连接重置——**未走代理 + 长连接大传输**共同导致。</span>

## 🧪 三、诊断数据

| 检查项 | 命令 | 结果 | 判读 |
|--------|------|------|------|
| git 代理配置 | `git config --global --get http.proxy` | 空 | 未走代理 |
| 系统代理开关 | `reg query ...Internet Settings /v ProxyEnable` | `0x1` | 代理"名义开启" |
| 系统代理地址 | `reg query ... /v ProxyServer` | `127.0.0.1:7897` | 指向 7897 |
| 7897 是否在听 | `netstat -ano \| grep :7897` | **无监听** | 代理客户端未运行 |
| 直连 github.com | `curl -o /dev/null -w "%{http_code}" https://github.com` | **200 / 1.11s** | 小请求通 |
| 直连 codeload | `curl ... https://codeload.github.com` | **301 / 0.70s** | 下载站通 |
| git 小请求 | `git ls-remote --heads <repo>` | 成功列分支 | git 协议层可达 |
| tarball 直下 | `curl -L codeload.../tar.gz/refs/heads/main` | **HTTP=200 / 35,025,090 B** | 可绕过 |
| 复现实验 | `git -c http.version=HTTP/1.1 -c http.postBuffer=524288000 clone --depth 1` | **EXIT=0 成功** | 修法有效 |

## 🔧 四、修复过程

### 方案 A（最终采用）：`http.version=HTTP/1.1` + 大 `postBuffer` 重试

```bash
git -c http.postBuffer=524288000 -c http.version=HTTP/1.1 \
    clone --depth 1 https://github.com/Yuan1z0825/nature-skills.git nature-skills
# → Cloning into 'nature-skills'...  EXIT=0（一次通过）
```

- `http.version=HTTP/1.1`：关掉 HTTP/2 多路复用，回到更"皮实"的 1.1 长连接，规避弱网下的流重置；
- `http.postBuffer=524288000`（500 MB）：加大本地缓冲，减少大包分块推送时的中断概率。

### 方案 B（更稳的绕过）：`curl` 直下 codeload tarball

```bash
curl -L --retry 5 --retry-delay 3 --retry-all-errors -C - \
  "https://codeload.github.com/Yuan1z0825/nature-skills/tar.gz/refs/heads/main" \
  -o ns.tar.gz
# → HTTP=200 SIZE=35025090（35 MB，一次成功）
mkdir -p nature-skills && tar -xzf ns.tar.gz -C nature-skills --strip-components=1
```

- <span style="color:#1e90ff">tarball 是**单发 HTTP GET 下载**，不走 git-upload-pack sideband，天然规避长传输重置——**下载源码包时优先选它**。</span>

### 收尾：安装到知识库

```bash
# 1) F 盘留一份稳定副本（正式 git 仓库，可 git pull 更新）
cp -r nature-skills "F:\Programs\nature-skills"   # 含 .git
# 2) 技能装进知识库（Skill 默认安装位置规则）
cp -r "F:\Programs\nature-skills\skills"/nature-* "D:\积昌的知识库\.claude\skills"/
# → 20 个 nature-* 技能全部就位
```

## 🧱 五、遇到的问题（踩坑）

1. **别被"同款报错文案"带偏**：本文与 [[22-机场订阅到期导致小火箭节点清空（全站境外无法访问）]] 的报错**一字不差**（都是 `Recv failure: Connection was reset`），但根因完全不同（订阅到期 vs 裸直连长传输被掐）。→ <span style="color:#ff8c00">**必须以诊断为准，不能凭文案直接套用旧档修法**</span>（本 skill 的固定原则）。
2. **"git 通不通"要分大小请求看**：`git ls-remote` 成功 ≠ `git clone` 能成。<span style="color:#e74c3c">小请求只验连通、不验长传输稳定性</span>，排查时两者都要测。
3. **`curl 56` 的正确读法**：`curl 56` = "接收失败、连接被重置"，发生在**传输中**而非建连时；配合 `error: N bytes of body are still expected` 即可判定"中途断流"。
4. **系统代理 ≠ git 代理**：`ProxyEnable=1` 只影响读 WinINET 的程序（浏览器等）；`git`、`curl`（bash 版）默认**不读**系统代理，只看 `http.proxy` / 环境变量。→ <span style="color:#1e90ff">排查 git 报错时，先确认 `git config --get http.proxy` 与环境变量，别想当然以为"系统代理开着 git 就走代理"</span>。
5. **代理"开着但没监听"**：`ProxyEnable=1` 指向 `7897` 却无监听，是另一类隐患（代理客户端未启动）。本次未致错，但若改成"给 git 配代理指向 7897"，就会立刻变成 [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]] 式的"连死端口"故障——**配代理前务必先 `netstat` 确认端口在听**。

## ✅ 六、验证结果

| 验证项 | 结果 |
|--------|------|
| HTTP/1.1 重试 clone | ✅ EXIT=0，`Cloning into 'nature-skills'...` 一次通过 |
| tarball 直下 | ✅ HTTP=200、35,025,090 B，解压出完整仓库 |
| F 盘副本 | ✅ `F:\Programs\nature-skills`（135 MB，含 `.git`，20 个技能） |
| 知识库安装 | ✅ `D:\积昌的知识库\.claude\skills\` 新增 20 个 `nature-*` 技能，均可被 Skill 工具发现 |
| 技能完整性 | ✅ 20 个技能 `SKILL.md` 齐全（其中 `nature-proposal-writer` 的 frontmatter 名为 `researchwrite`） |

## 📌 七、使用建议与遗留事项

- <span style="color:#e74c3c">**下载 GitHub 源码包优先用 tarball**（`curl codeload.../tar.gz`），比 `git clone` 稳得多，且不受 git-upload-pack sideband 干扰。</span>
- **必须用 git 时**：加 `-c http.version=HTTP/1.1`（必要时再加 `-c http.postBuffer=524288000`）；若本机有可用代理，也可 `-c http.proxy=http://127.0.0.1:<在听端口>`。
- **配任何代理前先 `netstat` 确认端口在监听**，避免"连死端口"（参见 [[25-知识库备份脚本代理端口漂移（GIT_PROXY写死4780）]]）。
- **遗留监测项**：本机 `ProxyEnable=1` → `127.0.0.1:7897` 但 7897 无监听（代理客户端未运行）——属独立隐患，若后续出现"梯子开着却上不了外网"，按 [[24-系统代理总开关关闭导致梯子开着也连不上外网（ProxyEnable=0）]] 同思路处置（启动代理客户端或关掉系统代理开关）。
- **更新 nature-skills**：`cd F:\Programs\nature-skills && git pull`（首次可复用 HTTP/1.1 参数），再把变更的 `skills/nature-*` 重新复制进 `.claude/skills\`。

> [!WARNING] ⚠️ 记录诚实性说明
> 单次复现即通过，**无法完全排除"瞬时链路抖动"因素**（本次既改了 HTTP/1.1 又加了 postBuffer，未能单独隔离变量）。但"小请求通、大传输断、tarball 通"的证据链足以支撑"长传输被重置"的主根因判定。后续如再现，可先只加 `http.version=HTTP/1.1` 单变量验证。
