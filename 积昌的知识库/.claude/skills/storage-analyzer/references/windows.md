# Windows 数据布局与分级参考

分析 Windows 扫描结果时读这份。讲"东西存在哪、怎么辨认、归哪一级"。
注意：下面的路径是常见位置，不同版本和安装方式会有出入，分析时先确认路径在这台机器上真实存在。

## 多盘符

Windows 通常有多个固定盘（C:、D:、E:…）。`scan.py` 会：

- `system.disks` 列出所有可访问盘符（含类型标记，如 fixed/removable/network）；
- `drives` 只对**固定本地磁盘**（`GetDriveTypeW == DRIVE_FIXED`）做顶层只读扫描，给出每盘 `top` 顶层目录、`root_files` 根目录大文件、`recycle_bin` 回收站、`denied` 不可读目录和 `scan_seconds`。

移动硬盘、网络盘、光驱默认不深扫：慢、可能中途掉盘，也不属于"电脑磁盘满了"的常见对象。用户点名要分析指定固定盘时用 `py -3 scan.py --drives D,E`；移动盘请先确认再单独查看。大容量机械盘扫描数分钟到十几分钟是正常的。

## D/E 等数据盘的常见占用

| 目录 / 类型 | 装什么 | 典型分级 |
|---|---|---|
| `D:\Steam`、`E:\SteamLibrary`、Epic / Hypergryph / 模拟器 | 游戏本体与用户数据 | 🟡/🔴，应用内卸载或移动游戏库，不手删 |
| `D:\download`、`E:\BaiduNetdiskDownload` | 下载文件、安装包、课程视频 | 先看一层：纯安装包残留 🟢，资料/视频 🟡 |
| `E:\微信`、`vx&QQ` | 聊天文件、图片、视频 | 🟡，应用内清理；无安全子路径只给打开 |
| `E:\JianyingPro`、`JianyingPro Drafts`、PR 工程 | 剪辑缓存与创作草稿 | 缓存可 🟢；Drafts/工程 🟡，不能删 |
| `D:\DeliveryOptimization` | Windows 更新传递优化缓存 | 🟢，用系统工具清理；确认不是项目目录 |
| 素材库 / 文档 / 项目代码 / 虚拟机镜像 | 用户资料 | 🟡/🔴，只给审查路径和正规迁移/卸载步骤 |
| `X:\$RECYCLE.BIN` | 该盘回收站 | 🟡，提示清空可释放；不提供路径删除按钮 |
| `X:\System Volume Information` | 系统还原 / 索引 | 通常读不到，标 `denied`，不列清理项 |

数据盘上的 App 托管目录（微信、网盘、游戏库）往往体积大但删除会破坏应用；优先在应用内清理或迁移，只有在核实过安全子路径后才给 `trash_paths`。

## 关键目录

| 目录（环境变量） | 装什么 | 典型分级 |
|---|---|---|
| `%LOCALAPPDATA%`（`C:\Users\<u>\AppData\Local`） | 浏览器缓存、应用数据、Temp，最大头 | 缓存 🟢 / 应用数据 🟡 |
| `%LOCALAPPDATA%\Temp`、`%TEMP%` | 临时文件 | 🟢 |
| `%APPDATA%`（Roaming） | 应用配置/数据 | 🟡 |
| 浏览器缓存 `%LOCALAPPDATA%\Google\Chrome\User Data\*\Cache`、Edge 同构 | 浏览器缓存 | 🟢 |
| 浏览器 `User Data\<Profile>`（非 Cache 部分） | 书签/登录态 | 🟡 |
| `%USERPROFILE%\.cache`、`.npm`、`.gradle`、`.m2`、`.nuget\packages`、`%LOCALAPPDATA%\pip\Cache`、`Yarn` | 开发缓存 | 🟢 |
| `C:\Program Files`、`Program Files (x86)` | 应用本体 | 🔴 仅重复/想卸时上灯，否则归蓝色 |
| `%USERPROFILE%\Downloads` 的安装包 | exe/msi 残留 | 🟢 |
| `C:\$Recycle.Bin` | 回收站 | 🟡 提示用户清空 |

## 系统占用（不上灯，归蓝色"系统及其他"，间接释放写 long_term）

- `C:\Windows\WinSxS`：组件存储，**绝不能手删**，用 `DISM /Online /Cleanup-Image /StartComponentCleanup`
- `C:\Windows\SoftwareDistribution\Download`：Windows Update 缓存，用磁盘清理处理
- `hiberfil.sys`（休眠）、`pagefile.sys`（虚拟内存）：系统管理，别手动删
- 间接释放：设置 > 系统 > 存储 > 存储感知；`cleanmgr`（磁盘清理）；扩展磁盘清理选 Windows 更新清理

## 删除机制

`server.py` 在 Windows 用 ctypes 调 `SHFileOperationW`(FOF_ALLOWUNDO) 送进回收站；纯标准库。白名单边界：

- 绿灯 `trash_paths`：可在任意固定盘（C/D/E…），但实际路径必须在分析 JSON 白名单内；
- 橙灯 `trash_paths`：同样可跨盘，但只能移回收站，不能直接删；
- `open`：橙灯真实 `path`、红灯 `app_paths` 可在任意固定盘打开。

服务端拒绝：磁盘根目录、`Windows` / `Program Files` / `Program Files (x86)` / `ProgramData` / `Recovery` / `$Recycle.Bin` / `System Volume Information` / `$WinREAgent`、`Users` 目录根与每个用户配置目录本身（其下的 Temp、浏览器缓存、开发缓存仍可清理）、主目录、链接，以及目标自身或任一上级目录含 `.git` 的项目/worktree。缓存内部嵌套的 `.git` 不再整块拒绝（uv/pip 缓存可能含依赖的 `.git`）。应用安装目录只允许打开，让用户走应用自带卸载。

## 联接目录与项目

先用 `Get-Item -Force` 检查 LinkType、Target，junction 不计入实体大小；`.git` 文件也是 worktree 标识。项目和工具安装目录不能仅凭体积大、时间久就列入可清理项。顶层扫描已跳过 reparse point；目录带 `partial: true` 表示有子目录读不到，实际大小可能更大。UTF-8 输出在 PowerShell 用 `Out-File -Encoding utf8` 保存。
