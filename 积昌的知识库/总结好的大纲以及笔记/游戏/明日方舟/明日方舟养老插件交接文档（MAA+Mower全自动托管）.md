---
title: "明日方舟养老插件交接文档（MAA + Mower 全自动托管）"
type: 交接文档
date: 2026-12-07
tags:
  - 明日方舟
  - 明日方舟养老插件
  - MAA
  - Mower
  - 交接文档
source:
  - "D:\\MAA\\config\\gui.new.json"
  - "D:\\mower\\mower\\config\\conf.yml"
  - "D:\\mower\\mower\\config\\plan.json"
  - "D:\\mower\\start_mower.bat"
  - "D:\\雷电\\leidian\\LDPlayer14\\vms\\config\\leidian0.config"
created: 2026-12-07
updated: 2026-12-07
---

# 明日方舟养老插件交接文档（MAA + Mower 全自动托管）

> [!summary] 概要
> 本文档为 **「明日方舟养老插件」** 的完整技术交接与运维手册。整套方案采用 **MAA 负责日常刷图与杂项 + Mower 负责 24 小时基建跑单与换班** 的双端协同架构，并通过 `PostRunScript` 实现 MAA 跑完自动拉起 Mower、配合“永不息屏/永不待机”电源策略，实现电脑不关机全天候无人值守养老。

## 相关笔记

- [[总结好的大纲以及笔记/游戏/明日方舟/MAA全自动日常与基建自动换班完全指南]] — MAA 与 Mower 核心机制、排班工具与教程汇总
- [[总结好的大纲以及笔记/游戏/明日方舟/243钱书均衡干员培养方案与三换排班表]] — 基于一图流 V3 同步 398 名干员生成的 243 排班与 7 人培养清单

## 索引

- 🏗️ [[#1. 整体架构与职责分工]] — MAA、Mower、雷电 14 与联动脚本的协同关系
- 📂 [[#2. 关键文件与路径清单]] — 所有程序、配置、日志与双平台插件目录
- ⚙️ [[#3. 已落地的核心配置明细]] — 关卡、基建布局、跑单、无人机与电源设置
- 🛠️ [[#4. 日常运维与常见故障排查]] — 换活动关卡、更新排班、防踩坑指南

## 1. 整体架构与职责分工

```text
定时 / 手动启动 MAA (D:\MAA\MAA.exe)
   ├─ 1. 自动拉起雷电模拟器 14 (D:\雷电\leidian\LDPlayer14\dnplayer.exe)
   ├─ 2. 执行日常：开始唤醒 → 刷理智 (DS-8) → 公招 → 信用商店 → 领取奖励
   ├─ 3. 基建换班已关闭 (InfrastTask.IsEnable = false)
   └─ 4. 全部完成后自动执行 PostRunScript (D:\mower\start_mower.bat)
           └─ 拉起 / 保持 Mower (D:\mower\mower\mower.exe, start_automatically = true)
                   ├─ 24h 动态监控基建心情与替补轮换 (243 布局)
                   ├─ 但书 + 龙舌兰专职实时跑单
                   └─ 无人机 >= 80 自动加速贸易站 room_1_1（产龙门币）
```

## 2. 关键文件与路径清单

### 2.1 运行程序与配置文件

| 模块 | 路径 | 说明 |
|---|---|---|
| **MAA 主程序** | `D:\MAA\MAA.exe` | 当前版本 `v6.22.0` |
| **MAA 主配置** | `D:\MAA\config\gui.new.json` | 任务队列、`StagePlan`、`Timers`、`PostRunScript`（已备份 `gui.new.json.bak-20261204`） |
| **MAA 日志** | `D:\MAA\debug\gui.log` / `asst.log` | 排查启动、连接与任务状态 |
| **Mower 主程序** | `D:\mower\mower\mower.exe` | 当前版本 `v4.1.6-alpha.16` |
| **Mower 全局配置** | `D:\mower\mower\config\conf.yml` | 雷电 14 ADB、`start_automatically: true`、`drone_room` |
| **Mower 排班配置** | `D:\mower\mower\config\plan.json` | 243 布局 13 个已建造房间主力与替补、`refresh_trading` |
| **Mower 原表备份** | `D:\mower\mower\yituliu_243_3_times_a_day.json` | 一图流 V3 导出的原始 243 三换排班表 |
| **Mower 日志** | `D:\mower\mower\log\runtime.log` | 排查房间识别、收菜、无人机、休眠周期 |
| **自动交接脚本** | `D:\mower\start_mower.bat` | MAA 结束自动检查并拉起 Mower（日志 `D:\mower\handoff.log`） |
| **雷电模拟器 14** | `D:\雷电\leidian\LDPlayer14\dnplayer.exe` | 实例 0，ADB 地址 `emulator-5554` |
| **雷电实例配置** | `D:\雷电\leidian\LDPlayer14\vms\config\leidian0.config` | `1920×1080`、60 FPS、`adbDebug: 1` |

### 2.2 双平台插件位置（明日方舟养老插件）

- **Google Antigravity（谷歌反重力）插件**：
  - 插件目录：`C:\Users\asus\.gemini\config\plugins\arknights-yanglao\`
  - 清单与技能：`plugin.json`、`skills/arknights-yanglao/SKILL.md`
  - 已在 `C:\Users\asus\.gemini\config\config.json` 中启用 `"arknights-yanglao": { "enabled": true }`
- **DeepSeek Harness（DSH）插件**：
  - 插件包目录：`D:\Programs\dsh-arknights-yanglao\package.json`
  - DSH 技能目录：`C:\Users\asus\.dsh\skills\arknights-yanglao\SKILL.md`

## 3. 已落地的核心配置明细

### 3.1 MAA 配置要点（`D:\MAA\config\gui.new.json`）

- **理智作战（`FightTask`）**：`StagePlan: ["DS-8"]`（当期活动），开启 `UseExpiringMedicine: true`（自动吃快过期理智药）。
- **基建开关（`InfrastTask`）**：`IsEnable: false`（已关闭，防止与 Mower 抢占基建）。
- **公招 / 信用 / 奖励**：均已开启，邮箱、免费抽、合成玉、矿区、签到全自动领取。
- **容错与定时**：`EmulatorWaitSeconds: 90`、`StallTimeoutMinutes: 10`、`RestartEmulatorWhenAdbFailed: true`；定时唤醒开启 `09:00` / `15:00` / `21:00`。

### 3.2 Mower 配置要点（`conf.yml` + `plan.json`）

- **自动启动**：`conf.yml` 已配置 `start_automatically: true`，启动即自动执行。
- **无人机加速**：`conf.yml` 已配置 `drone_room: room_1_1`（贸易站 B101）、`drone_count_limit: 80`、`drone_interval: 3`。
- **实测基建物理布局（243 满级基建，未建回收站）**：
  - 贸易站：`room_1_1`、`room_2_1`（由一图流 `243` A/B 班干员驻守，`但书,龙舌兰` 专职跑单）
  - 制造站：`room_1_2`、`room_2_2`、`room_3_2`、`room_3_3`（2 经验 + 2 赤金）
  - 发电站：`room_1_3`、`room_2_3`、`room_3_1`
  - 右侧设施：`central`、`meeting`、`factory`、`contact`、`train`（已刻意移除未建造的 `recycle`）。

### 3.3 系统电源策略

- 已通过 `powercfg` 将交流（插电）与直流（电池）下的 **息屏、睡眠、休眠** 全部设为 `0`（**永不**），保障 24 小时常驻不断线。

## 4. 日常运维与常见故障排查

1. **活动结束后如何更换 MAA 刷图关卡？**
   - 先退出 `MAA.exe`，修改 `D:\MAA\config\gui.new.json` 的 `StagePlan`（例如改为 `["CE-6", "LS-6", "1-7"]` 或新活动关卡代号），再启动 `MAA.exe`。
2. **为什么 Mower 日志结尾偶现 `MAA 安装目录缺少核心运行库`？**
   - 这是 Mower 在做完基建收菜后试图顺带调用旧版 MAA 核心接口所致，**不影响基建换班、收菜与无人机使用**；你的日常刷图由独立的 `D:\MAA` v6.22.0 负责。
3. **修改 Mower 排班表的三条红线**：
   - 未建造的设施（如当前未建 `recycle`）绝不能写进 `plan.json`，否则会反复进出基建死循环；
   - `refresh_trading`（`但书,龙舌兰`）与所有房间主力 `agent` 不能出现在任何 `replacement` 中；
   - 每位 `agent` 必须至少配置 1 名 `replacement`，否则校验报错。
4. **若未来建造了回收站或升级了干员（如红云精一、可露希尔精二）**：
   - 重新在 `https://ark.yituliu.cn/tools/scheduleV3` 同步并导出排班后，按上述三条红线更新 `D:\mower\mower\config\plan.json` 即可。
