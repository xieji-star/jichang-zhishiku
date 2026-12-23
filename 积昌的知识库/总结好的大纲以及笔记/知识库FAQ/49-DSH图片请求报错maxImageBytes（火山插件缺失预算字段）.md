---
title: "DSH图片请求报错maxImageBytes（火山插件缺失预算字段）"
type: 知识库 FAQ / 报错修复
date: 2026-12-16
created: 2026-12-16
updated: 2026-12-16
tags:
  - 报错修复
  - DSH
  - 火山方舟
  - dsh-volcengine-plugin
  - 图片附件
  - INVALID_ATTACHMENT_REF
source: 'DSH 桌面端报错截图（2026-12-16 22:45 三连报错）+ 会话存档 session-19d6cd92-4c4f-49f0-a96e-898af9f65234（session.v4.jsonl.zstd 解压 468 行 / 2.9 MB）+ app.asar 的 resolveImageRequestBudget / checkedInteger 源码 + dsh-volcengine-plugin 0.8.5 与 npm 官方 0.8.6 逐行 diff + 插件 model-overrides.json'
---

# 49-DSH图片请求报错maxImageBytes（火山插件缺失预算字段）

> [!summary] 📊 报错统计速览（截至 2026-12-16）
> ① 总事件数：**<span style="color:#e74c3c">原始事件 1 次 + 复发 0 次</span>**
> ② 根因拆分：
>
> | 根因 | 台账累计 | 主要发生地 |
> |---|---|---|
> | dsh-volcengine-plugin 0.8.5 绕过 DSH 配置 schema 直接注入 pi-ai 路由 profile，缺 `requestImageBudgetCount` 字段 → 图片字节预算算出 NaN → 附件校验抛 INVALID_ATTACHMENT_REF | 1（F44） | DSH 桌面端（DeepSeek Harness 0.3.0-rc.2）+ 火山方舟 provider 插件 |
>
> 📊 完整统计口径见 [[00-报错统计台账]]

> [!summary] 概要
> 2026-12-16 22:44:46，用户在 DSH（DeepSeek Harness）桌面端的一个进行中会话里发送了一张截图（PNG，340×328 像素，26,947 字节）并问「调用的时候这个模式我选择哪个？」，此后连续三个回合（第 5/6/7 回合）全部失败，界面显示 <span style="color:#e74c3c">**「本轮运行失败 / Image request maxImageBytes must be a positive integer. / INVALID_ATTACHMENT_REF」**</span>，造成「聊到一半突然变砖」的假象。根因＝火山方舟插件 **dsh-volcengine-plugin 0.8.5** 手工构造 pi-ai 路由 profile 时**漏写 `requestImageBudgetCount` 字段**（DSH 自身配置 schema 的默认值是 20，但原始 profile 注入不经过 schema 默认值），图片字节预算因此算成 `Math.floor(20 MiB / undefined / 4) × 3 = NaN`；上游守卫 `if (maxImageBytes < 1)` 对 NaN 恒为 false（NaN 与任何数比较都是 false），**守卫被绕过**，最终在附件层 `checkedInteger(NaN)` 抛错。又因那张图片作为历史附件被每个后续回合重新投影（re-project），<span style="color:#e67e22">**任何后续消息都会重复报同一个错**</span>。修复＝就地给插件补上 `requestImageBudgetCount: 20` 与 `imageRequestTarget` 的 `super` 回退，使补丁文件与 npm 官方 0.8.6 **逐字节一致**（diff 为空、`node --check` 通过、修复后预算 = 786,432 字节）；DSH 当前 6 个进程仍在运行，**需完全重启后补丁才生效**。

## 相关笔记

- [[46-DSH更新安装失败（MoveFileExW error 32 目录被占用）]] — 同一款 DSH 桌面端的更新档案（0.2.2-rc.5 → 0.3.0-rc.2）；本次出错的就是更新后的 0.3.0-rc.2 运行环境
- [[48-ChatGPT切换DeepSeek后仍报401 Missing bearer（配置未重启生效）]] — 同为「改完配置/模块必须重启才生效」类问题；对照：那个是配置文件未热加载，这是插件模块未热加载
- [[37-WebSearch火山方舟403与WebFetch域名验证失败的联网调研替代方案]] — 另一类「火山方舟（Volcano Ark）」链路问题；对照：那个是网络/鉴权层，本次是插件参数层
- [[00-报错统计台账]] — 本类报错（F44）的统计来源

## 索引

- 🧩 [[#报错概况]] — 截图文案与会话日志原文
- 🔍 [[#🧩 根本原因（三层诊断）]] — 插件绕过 schema 的 NaN 预算链
- 📊 [[#📊 诊断数据]] — 会话时间线、图片元数据、源码证据
- 🛠️ [[#🛠️ 修复过程]] — 0.8.5 → 0.8.6 同构补丁与验证
- ⚙️ [[#⚙️ 技术栈]] — DSH / pi-ai / 火山插件版本组成
- ⚠️ [[#⚠️ 遇到的问题（踩坑）]] — NaN 绕过守卫、图片滞留历史等
- ✅ [[#✅ 验证结果]] — 补丁 diff、语法校验、预算数学
- 📌 [[#📌 使用建议与遗留事项]] — 重启生效与升级建议

## 报错概况

用户在 DSH 桌面端会话「GPT绘图脱敏工作流修改」中，先后发送了三条消息，界面均以同一张错误卡结束：

```text
处理失败
本轮运行失败
Image request maxImageBytes must be a positive integer.
INVALID_ATTACHMENT_REF
```

三条消息依次为：

1. 「调用的时候这个模式我选择哪个？」——附带一张 PNG 截图（图片附件）
2. 「继续你的任务」——纯文本
3. 「？」——纯文本

会话日志（`session.v4.jsonl.zstd` 解压后）里同样留存三处结构化报错，分别属于第 5、6、7 回合：

```text
"turn":5 ... {"kind":"error","failure":{"message":"Image request maxImageBytes must be a positive integer.","code":"INVALID_ATTACHMENT_REF"}}   # 22:44:46.486
"turn":6 ... {"kind":"error","failure":{"message":"Image request maxImageBytes must be a positive integer.","code":"INVALID_ATTACHMENT_REF"}}   # 22:45:09.817
"turn":7 ... {"kind":"error","failure":{"message":"Image request maxImageBytes must be a positive integer.","code":"INVALID_ATTACHMENT_REF"}}   # 22:45:16.082
```

<span style="color:#e67e22">注意第 6、7 回合本身**不含图片**却同样报错</span>——这正是「聊到一半突然坏了」的关键线索，见根因第三层。

## 🧩 根本原因（三层诊断）

- **触发层：第 5 回合首次把图片附件送进模型请求。** 附件元数据：`image/png`、340×328 像素、26,947 字节、sha256 `cad3563b5d1aa7885ba2ea396931db951bda292b3050be69894340d96ec47cbb`。在此之前该会话从未发过图片，所以问题潜伏到这一刻才引爆。
- **文件/插件层（主因）：dsh-volcengine-plugin 0.8.5 注入的原始路由 profile 缺少 `requestImageBudgetCount` 字段。** 插件在 `delegate()` 里手工拼了一个 pi-ai profile 对象，图片相关字段只写了 `maxRequestImageBytes: 20 * 1024 * 1024`、`requestImagePixelBudget: 2048 * 2048`、`requestImageMaxBytes: 1024 * 1024`，<span style="color:#e74c3c">**唯独漏了 `requestImageBudgetCount`**</span>。DSH 自身经过配置 schema 校验的路由会把该字段默认成 **20**（应用内置配置文档原文：「`requestImageBudgetCount` | `20` | Fixed divisor of the aggregate image budget」，且「Defaults allocate 0.75 MiB per image」），但插件**直接注入原始对象、绕过了 schema 默认值**，于是：
  1. 预算计算（`resolveImageRequestBudget`）：
     ```js
     const allocatedBytes = Math.floor(profile.maxRequestImageBytes / profile.requestImageBudgetCount / 4) * 3;
     const maxImageBytes = Math.min(allocatedBytes, profile.maxImageBytes ?? catalogBytes ?? 1048576);
     ```
     代入 `20971520 / undefined` → <span style="color:#e74c3c">**NaN**</span> → `Math.floor(NaN / 4) * 3` 仍是 NaN → `Math.min(NaN, 1048576)` 仍是 **NaN**。
  2. 守卫失效：`if (maxImageBytes < 1) throw new LlmError(..., "INVALID_CONFIG")` —— <span style="color:#e74c3c">**`NaN < 1` 为 false（NaN 与任何数比较都是 false），守卫被悄悄绕过**</span>，错误被推给更下游。
  3. 附件层校验（`lib/types/request-image.js`）：
     ```js
     function checkedInteger(value, name) {
       if (!Number.isSafeInteger(value) || value <= 0) throw new AttachmentError(`${name} must be a positive integer.`, "INVALID_ATTACHMENT_REF");
       return value;
     }
     // validateTarget 中：checkedInteger(target.maxImageBytes, "Image request maxImageBytes");
     ```
     `Number.isSafeInteger(NaN) === false` → 抛出 <span style="color:#e74c3c">**「Image request maxImageBytes must be a positive integer.」/ `INVALID_ATTACHMENT_REF`**</span>——报错文案出现在附件层，但病根在插件配置层。
- **会话层（为何连续三回合都失败）：图片附件滞留在会话历史里被反复投影。** DSH 每回合都会把历史中的附件重新纳入请求（request image 投影），第 5 回合那张图一直留在上下文里，所以第 6 回合（「继续你的任务」）和第 7 回合（「？」）虽然没带新图片，依然重复触发同一条 NaN 预算链，<span style="color:#e67e22">看起来就像「会话聊到一半坏掉了」，实际上是一个坏参数在此后每回合复现</span>。

> [!info] 已排除的两个假设（留档防再误判）
> ① **模型并非纯文本模型**：插件的 `model-overrides.json` 明确声明 `deepseek-v4-1-flash-261017` 的 `input` 为 `["text","image","video"]`，具备图片能力；
> ② **与 vision-router（识图路由）无关**：全部会话的 `vision_router_session_policy` 均为 `enabled:false`，出错会话没有任何策略记录——问题完全发生在请求参数构造阶段，与路由插件无关。

## 📊 诊断数据

| 检查项 | 实测结果 | 判定 |
|---|---|---|
| 报错回合与时间 | 第 5/6/7 回合，22:44:46 / 22:45:09 / 22:45:16（北京时间） | <span style="color:#e74c3c">三回合同错（截图三连）</span> |
| 触发附件元数据 | `image/png`，340×328，26,947 B，sha256 `cad3563b…ec47cbb`（第 5 回合） | <span style="color:#2980b9">正常图片</span> |
| 模型能力声明 | `model-overrides.json`：`input: ["text","image","video"]` | <span style="color:#27ae60">支持图片（非纯文本）</span> |
| 插件版本 | dsh-volcengine-plugin **0.8.5**（npm 官方已发 0.8.6） | <span style="color:#e67e22">落后一版</span> |
| 0.8.5 的 profile 字段 | 有 `maxRequestImageBytes` / `requestImagePixelBudget` / `requestImageMaxBytes`，**无 `requestImageBudgetCount`** | <span style="color:#e74c3c">主因字段缺失</span> |
| DSH schema 默认值 | `requestImageBudgetCount` 默认 `20`；默认每图分配 0.75 MiB | <span style="color:#2980b9">对照基准</span> |
| 预算计算 | `Math.floor(20971520 / undefined / 4) * 3` = **NaN**；`Math.min(NaN, 1048576)` = **NaN** | <span style="color:#e74c3c">预算为 NaN</span> |
| INVALID_CONFIG 守卫 | `NaN < 1` = `false` → 未抛出 | <span style="color:#e74c3c">守卫失效（放行 NaN）</span> |
| 附件校验 | `Number.isSafeInteger(NaN)` = `false` → 抛 `INVALID_ATTACHMENT_REF` | <span style="color:#e74c3c">报错最终出口</span> |
| vision-router 策略 | 全部会话 `enabled:false`；出错会话无策略文件 | <span style="color:#2980b9">已排除</span> |
| DSH 进程状态 | 6 个 `DeepSeek Harness` 进程运行中（22:57 检查） | <span style="color:#e67e22">补丁需重启生效</span> |
| 补丁后与官方 0.8.6 对比 | `diff` 输出为空（逐字节一致） | <span style="color:#27ae60">等价官方修复</span> |
| 补丁后预算数学 | `Math.floor(20971520 / 20 / 4) * 3` = **786,432 B**（0.75 MiB）→ `min(786432, 1048576)` = 786,432 | <span style="color:#27ae60">合法正整数</span> |

## 🛠️ 修复过程

1. **备份原文件**（改动前必做）：把 0.8.5 原版复制到 → `总结好的大纲以及笔记/知识库FAQ/原始文件备份/dsh-volcengine-plugin-index-v0.8.5.bak-20261216.js`（11,281 B）。
2. **取官方修复对照**：从 npm 下载 `dsh-volcengine-plugin@0.8.6` 的 tarball（108,138 B）解包对比，确认 0.8.6 相对 0.8.5 的改动正是两处：profile 补 `requestImageBudgetCount`、`imageRequestTarget` 加 `super` 回退。
3. **就地修补插件**（目标：`C:\Users\asus\.dsh\profiles\desktop\node_modules\dsh-volcengine-plugin\index.js`）：
   - 第一处：profile 字面量补字段（原版此处只有两行）：
     ```js
     requestImagePixelBudget: 2048 * 2048,
     // Direct profiles bypass DSH defaults. Newer SDKs split the base64 budget, older ones read the per-image cap.
     requestImageBudgetCount: 20, requestImageMaxBytes: 1024 * 1024,
     ```
   - 第二处：`imageRequestTarget` 增加回退，防止代理未就绪时调用落空：
     ```js
     imageRequestTarget(provider, model, image) {
       return this.current?.adapter.imageRequestTarget(provider, model, image) ?? super.imageRequestTarget(provider, model, image)
     }
     ```
4. **语法与等价性验证**：
   ```powershell
   node --check 'C:\Users\asus\.dsh\profiles\desktop\node_modules\dsh-volcengine-plugin\index.js'   # SYNTAX_OK
   diff 'C:\Users\asus\.dsh\profiles\desktop\node_modules\dsh-volcengine-plugin\index.js' 'D:\积昌的知识库\资料库\中间文件\提取目录\_volc86\package\index.js'   # 无输出 = 与官方 0.8.6 完全一致
   ```
5. **预算数学复核**：修复后 `Math.floor(20 MiB / 20 / 4) × 3 = 786,432` 字节，`min(786432, 1 MiB) = 786,432`——合法正整数，附件校验可通过。
6. **生效方式**：DSH 的插件模块在应用启动时载入，<span style="color:#e67e22">**当前运行中的 6 个进程仍持有旧模块，必须完全退出并重启 DSH 后补丁才生效**</span>。

## ⚙️ 技术栈

- **DSH（DeepSeek Harness）桌面端**：版本 **0.3.0-rc.2**（ProductVersion 0.3.0.0；`version` 文件 44.11.5 为 Electron 版本号），安装于 `E:\Programs\DeepSeekHarness`
- **插件安装位置**：`C:\Users\asus\.dsh\profiles\desktop\node_modules\dsh-volcengine-plugin`（DSH 按 profile 装第三方插件，不在全局 npm 目录）
- **dsh-volcengine-plugin**：0.8.5 → 本地补丁后与官方 **0.8.6** 逐字节一致；provider 名为 `volcengine`（火山方舟）
- **模型**：`deepseek-v4-1-flash-261017`（`model-overrides.json` 声明多模态 `input: ["text","image","video"]`）
- **pi-ai SDK**：`@earendil-works/pi-ai`，协议三选一（anthropic-messages / openai-completions / openai-responses），当前配置 `anthropic-messages`
- **DSH 附件服务**：`@deepseek-ai/dsh-attachment`，图片预算与校验实现在应用内 `lib/types/request-image.js`（`resolveImageRequestBudget` / `checkedInteger` / `validateTarget`）
- **会话存档**：`C:\Users\asus\.dsh\sessions\--E-~6587~6863-deepseek-harness-default-workspace--\session-19d6cd92-4c4f-49f0-a96e-898af9f65234\session.v4.jsonl.zstd`（多帧 zstd 拼接格式）

## ⚠️ 遇到的问题（踩坑）

1. **NaN 比 0 更难防**：守卫写的是 `maxImageBytes < 1`，而 NaN 参与任何比较都是 false，<span style="color:#e67e22">**坏值被放行到下游才炸**</span>，报错文案（「附件引用非法」）完全不指向插件配置。诊断时必须顺着「附件校验 → 预算计算 → profile 字段」往上游查，不能被文案带偏。
2. **「聊到一半突然坏了」是假象**：报错在第 6、7 回合（纯文本消息）重复出现，因为图片作为历史附件被每轮重新投影；<span style="color:#2980b9">截图上三张错误卡不是三个独立 Bug，而是同一根因的三次复现</span>。绕过方式：重启后在**新会话**重发图片，或避开含图上下文。
3. **先怀疑能力、再怀疑路由、最后查参数（本次顺序反了）**：曾误判模型是纯文本模型且 vision-router 关闭导致——实际 `model-overrides.json` 明确声明支持 `image`，且所有会话的识图策略均为关闭且与请求构造无关。教训：<span style="color:#2980b9">先看模型能力声明，再看路由插件，最后核对请求参数链</span>。
4. **原始 profile 绕过 schema 默认值**：DSH 的 schemastery 默认值只对「经过配置校验的路由」生效；插件直接 `registerAdapter` + 手写 profile 对象时，<span style="color:#e67e22">**每个 schema 有默认值的字段都必须显式补齐**</span>，漏一个就可能出现 NaN 这类隐蔽故障。
5. **`session.v4.jsonl.zstd` 是多帧拼接**：Node `zlib.zstdDecompressSync` 只能解出第一帧（约 223 字符），会误以为日志被截断；正确做法是用 `zstd -d -c` 命令行工具解全（本次 468 行 / 2.9 MB）。
6. **插件版本落后不自知**：0.8.5 与 0.8.6 的差异极小（就这两处），但没有任何版本提示；<span style="color:#2980b9">排查「参数类报错」时应顺手比对 npm 最新版源码</span>，往往能直接命中官方修复。
7. **运行中的 Electron 应用不热更模块**：改完插件文件后 DSH 不重新加载，容易误判「补丁无效」；改任何 `node_modules` 内代码后都要完全重启应用。

## ✅ 验证结果

| 指标 | 修复前 | 修复后 |
|---|---|---|
| profile 预算字段 | 缺 `requestImageBudgetCount`（undefined） | <span style="color:#27ae60">`requestImageBudgetCount: 20`（与官方 0.8.6 一致）</span> |
| `maxImageBytes` | **NaN**（每回合在附件校验处抛错） | <span style="color:#27ae60">786,432 B（0.75 MiB），合法正整数</span> |
| 补丁文件 vs npm 0.8.6 | 2 处差异（缺字段、无 super 回退） | <span style="color:#27ae60">diff 为空（逐字节一致）</span> |
| `node --check` | — | <span style="color:#27ae60">SYNTAX_OK</span> |
| 原版备份 | 无 | <span style="color:#27ae60">已存 `原始文件备份/dsh-volcengine-plugin-index-v0.8.5.bak-20261216.js`</span> |
| DSH 运行时 | 6 进程运行中，加载旧模块 | <span style="color:#e67e22">需完全重启后生效（待终验）</span> |
| 会话内图片实测 | 第 5/6/7 回合全部 `INVALID_ATTACHMENT_REF` | <span style="color:#e67e22">重启后在新会话重发图片终验</span> |

## 📌 使用建议与遗留事项

- **立即要做**：完全退出 DSH（确认 6 个 `DeepSeek Harness` 进程全部结束）→ 重新启动 → 在**新会话**里重发一张图片做终验；不要在旧会话里继续重试（那张图的上下文还在）。
- **建议升级**：把 dsh-volcengine-plugin 升到 npm 官方 **0.8.6**（本次本地补丁与其逐字节一致，升级不会产生任何合并成本，且避免下次插件更新时补丁被覆盖回退）。
- **快速判别同类报错**：看到 `must be a positive integer` + `INVALID_ATTACHMENT_REF`，≈ 请求侧图片预算参数非法（NaN / 0 / 负数），**不是**图片文件损坏；先查插件 profile 的 `maxRequestImageBytes`、`requestImageBudgetCount`、`requestImageMaxBytes` 三件套是否齐全。
- **上游改进建议（DSH）**：`resolveImageRequestBudget` 的守卫应把 NaN 判入 `INVALID_CONFIG`（例如 `if (!(maxImageBytes >= 1)) throw ...`），让报错直接指向配置层，而不是等到附件校验才暴露。
- **遗留**：DSH 当前仍在运行旧模块，本档案的「修复后实测」需在重启后补记；升级 0.8.6 后建议复查 profile 字段三件套仍在。
- **附件**：[插件原版备份](file:///D:/积昌的知识库/总结好的大纲以及笔记/知识库FAQ/原始文件备份/dsh-volcengine-plugin-index-v0.8.5.bak-20261216.js) · [出错会话存档（zstd）](file:///C:/Users/asus/.dsh/sessions/--E-~6587~6863-deepseek-harness-default-workspace--/session-19d6cd92-4c4f-49f0-a96e-898af9f65234/session.v4.jsonl.zstd) · 官方 0.8.6 tarball 与解包目录为临时中间文件，已按清理规则删除
