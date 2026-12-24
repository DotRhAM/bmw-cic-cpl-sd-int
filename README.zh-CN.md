# BMW CIC CarPlay + Sport Data 整合项目

[English](README.md) | **简体中文**

面向 BMW CIC HIGH 车机的社区非商业源码整合：把 CIC CarPlay 插件（带简体中文界面、原厂分屏）与 BMW CIC Sport Data 放在同一个可安装包里，并提供重新命名的安装菜单。

> **社区实验项目。** 与 BMW、Apple 无关联，也未获其认可或支持。使用风险由使用者自行承担。
>
> **源码公开、免费、禁止商用。** 仓库内不同组件沿用各自的原许可证，并不存在覆盖整个仓库的单一许可证。复用前请读 [LICENSE.md](LICENSE.md) 与[许可证](#许可证)一节。

## 当前状态

- **核心构建实车通过（2026-12-24）**：在一台 2012 F30 320i、CIC HIGH、HmiMain `B1203-490-1215A` Build 105 上安装。CarPlay 分屏、右侧原厂分屏窗和麦克风均正常；**不放音乐也能收音**。
- **公开 release 安装实车通过（2026-12-24）**：之后用公开发布的 `2026.12.24` release ZIP 在同一台车上再次安装，重新编译并改版的安装菜单（标题、byline、仓库/免费非商业页脚以及以中文为主的中英 About 页面）实车通过。车主反馈这次安装后原先分屏显示的那个框也去掉了（记为实车反馈）。ZIP 内的 CarPlay 与 Sport Data 运行时文件仍是首次通过的同一次构建；ZIP 本体保持逐字节不变（SHA-256 `a30ad2fae90581f6e1652d92454de12a5a3c7cee95e768b410654e1c46254ff1`），本次仅更新文档和验证状态。
- 目标：F 系 **CIC HIGH**。本整合只在 HmiMain 1215A 上验证；其它 HmiMain 配置沿用上游源码支持，但本整合没有实车验证。
- 公开仓库不含 MFi 身份、车辆日志或 FS0 备份。可下载的 ZIP **不含 MFI**。

## 功能

- **CarPlay 简体中文界面** — 当 CIC 报告 `mmi.language` 11（zh-Hans）时，显示简体中文的按钮、设置和状态文字。包含已合并的上游 PR #126 及 milestone 基线中的后续语言表更新。
- **CarPlay + 原厂 CIC 分屏** — PR #161：CarPlay 显示在左侧，右侧保留原厂 CIC 分屏窗。Sport Data 给原厂 on-board computer 项改名后，右栏可选 Sport Data。本整合补进了两条 review 修正：在同一次 Connect 中 AirPlay 返回时重置 `view_was`；只有 `CPLSET/popups.on` 存在时才查找分屏对象。
- **Page 410 重试** — PR #166 的修复手工移植到 milestone 基线：显示 CarPlay 后，如果 page 410 尚未确认 visible/focus，每秒重发一次 `EVENT_OPEN_CP`，最多 20 次，确认后停止。针对冷启动时画面已显示但 iDrive 输入无反应的竞态。
- **BMW CIC Sport Data** — Sport Data 插件和 core 库用官方 QNX 6.3.0 SP3 GCC 3.3.5 重新编译；与 PR2 CarPlay 插件冲突的 16 个 XML ID 统一 +1000 避让。遥测逻辑仍是上游的只读实现。
- **无音乐时麦克风** — 包内包含空的 `CPLSET/nosvs.on`。当 CIC 没放音乐时拒绝语音连接 0x31，它启用 PR2 的 `auxsrc nosvs` 回退路径；2026-12-24 实车确认无音乐也能收音。生效时会禁用原厂 BMW SVS 语音控制；这是运行时 patch，不改 coding、不刷写。
- **一个 U 盘一次安装** — 选 Install/Update CarPlay 后，先 CarPlay（进度 0–50），再 Sport Data（50–100），最后只重启一次。Uninstall CarPlay 和 Config 不会触发 Sport Data 阶段。
- **重命名安装菜单** — 主菜单标题 **BMW CIC CPL + SD INT**，署名 **by DotRhAM**，显示仓库地址和免费/非商业页脚；另外有中英双语 **About this project** 页面（内容以中文为主）。

## 环境要求与安全

- 仅 BMW **CIC HIGH**（不是 CIC MID、NBT 或 EVO）。实车是 2012 F30 320i，HmiMain `B1203-490-1215A` Build 105。
- `HU_CIC`（3000 HMI）需要编码：`REMOTE_HMI = aktiv`、`SVS = aktiv`。先记下原值；`MIC_OVER_MOST` 保持原车值。不明白的编码不要改。
- CarPlay 需要合法的 MFi accessory identity。**本仓库和 release ZIP 都不含它**；如果你自己合法持有，请在 U 盘根目录建 `MFI/`，放入 `certificate.p7b` 和 `identity.pk8`。绝不要公开这两个文件。
- 动手前备份现在能用的 U 盘内容和车机 FS0。安装菜单 Config 里可抽取 FS0；`CICVER` 文件夹含车辆专属数据，请保密。
- 使用**干净的 FAT32 U 盘**；保持发动机运转或稳定 12 V 供电；安装中不要拔 U 盘。风险自担。
- 不得买卖、收费安装或用于其它商业用途。详见 [LICENSE.md](LICENSE.md)。

## 安装步骤

1. **下载最新 release ZIP**（本仓库 Releases 页，例如 `bmw-cic-cpl-sd-int-2026.12.24.zip`，不含 MFI）。同时保存 `SHA256SUMS.txt` 以便校验。
2. **准备 U 盘。** 格式化为 FAT32，清掉旧安装文件。把 ZIP 里的**内容直接解压到根目录**，不要再套一层文件夹。根目录应直接有 `CPL`、`CPLSET`、`ICONS`、`INSTMENU`、`SDATA`、`copie_scr.sh`、`VERSION` 等。不要直接覆盖满是旧日志的 U 盘。
3. **放入你自己的 MFi（如合法持有）。** 在 U 盘根建 `MFI/`，放 `certificate.p7b` 和 `identity.pk8`。公开 ZIP 故意不含这些。
4. **按要求给 CIC 编码**（见上一节），并记录改了什么。安装器不会帮你设置 `REMOTE_HMI`、`SVS`。
5. **着车，等 CIC 完全启动。** 把 U 盘插进手套箱 USB，等待标题为 **BMW CIC CPL + SD INT** 的安装菜单。首次安装 CarPlay 选 **Install CarPlay**；已有 CarPlay 需要升级选 **Update CarPlay**；用 iDrive 旋钮确认。
6. **等待两个阶段都完成。** 屏幕先显示 **CARPLAY** 0–50，再显示 **SPORT DATA** 50–100。中途不要拔 U 盘；到 100 后 CIC 会自动重启，重启后拔掉 U 盘。
7. **重启后设置分屏。** 在 CarPlay 画面按 iDrive **OPTION** 打开原厂 CIC options，打开原厂分屏，右栏内容选择 Sport Data 改过名的那一项（原名 On-board computer 的那个条目即可）。旋钮右推进入右栏，左推回到 CarPlay。测试过的配置使用这条路径。
8. **检查结果。** 见[装后检查与卸载](#装后检查与卸载)。一定试一次停掉音乐后的麦克风，预期可正常收音。若画面正常但按键无反应，请先抓 `CPLOGS` 再重装。

### 包内已有配置

| 文件 | 值 | 作用 |
|---|---|---|
| `CPLSET/popups.on` | 空文件 | 启用原厂 CIC 弹窗覆盖 CarPlay，是 PR #161 分屏查找的前提。 |
| `CPLSET/buttons.txt` | `option=stock`、`tilt_left=split`、`tilt_right=split` | OPTION 打开原厂 CIC options；旋钮右推进右栏、左推回 CarPlay。 |
| `CPLSET/split_width.txt` | `840` | 分屏时 CarPlay 的宽度；PR #161 支持 760、800、840。改后重新 Update。 |
| `CPLSET/logs.on` | `1` | 保留日志到 `CPLOGS`，便于定位失败。 |
| `CPLSET/nosvs.on` | 空文件 | 启用 nosvs 运行时回退，规避 `voice: 0x31 refused` / 没音乐就没麦克风。 |
| `CPLSET/autostart.off` | **不存在** | 默认 Auto-open = ON。想改可用安装菜单 **Config**。 |

菜单显示的版本为 `2026.12.24`。原上游官方 PR2 的二进制与数据（`CPL/h264blob*`、`CPL/auxsrc`、`CPL/cicaalive`、`CPL/dspload`、`CPL/install.sh`）均原样保留；安装逻辑的改动只有合并版 launcher。

## 装后检查与卸载

- **配置检查：** 装完重启后再插 U 盘，`CPLINSTALL.TXT` 应有 `SWITCH_SET nosvs.on` 或 `SWITCH_AUTO nosvs.on`。日志在 `CPLOGS/<n>/`；常用 `plugin.log`、`cicplay.log`、`auxsrc.log`。
- **冷启动检查：** Auto-open 开启时，冷启动后确认 CarPlay 画面能接受 iDrive 输入、能选内容。`plugin.log` 的 `page 410 open confirmed` / `page 410 not visible, resending EVENT_OPEN_CP` 可看重试是否生效。
- **Sport Data 检查：** 先看普通 iDrive 的 Sport Data 页面，再看分屏右栏。上游原 README 把 1215A 的冷却水水温、油温、转速列为尚待更多实车复验；本整合不改遥测实现。某项没数字就抓日志，不要反复重装。
- **麦克风：** 不放音乐测一次。若又失败，保存 `CPLOGS` 和 `CPLINSTALL.TXT`——能看出是 0x31 被拒还是采集静音。
- **卸载 CarPlay：** 插主 U 盘，安装菜单选 **Uninstall CarPlay**，会卸载 CPL 并重启，不卸载 Sport Data。
- **只卸载 Sport Data：** 用独立 release 资产 `BMW-CIC-SportData-Uninstall-renumbered.zip` 放到干净 FAT32 U 盘，卸 SDP 插件和 `/mnt/hbdebug/sdata`，不动 CarPlay。
- **回退：** 最稳是保留之前能用的安装 U 盘、已知正常的 FS0 和 coding 原值。
- **隐私：** `INSTALL.TXT`、`INSTMENU.TXT`、`CPLINSTALL.TXT`、`SDATA_INSTALL.log`、`CPLOGS` 可能含 VIN/FSC 等车辆数据，不要未脱敏就公开发布。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `cpl/` | CPL CarPlay 插件、构建脚本、U 盘配置和上游文档；除 `cpl/src/dsp/` 为 PolyForm Noncommercial 1.0.0 外，为 GPL-3.0。 |
| `aa/` | CarPlay 构建共用的 AAPlugin 代码和第三方库，PolyForm Noncommercial 1.0.0。 |
| `com/c64avc/` | DM642 decoder shim，GPL-3.0。 |
| `com/instmenu/` | 车机上的安装菜单；包含 DotRhAM 的标题、署名、中文字形和 About 页面。PolyForm Noncommercial 1.0.0。 |
| `com/wireless/` | Realtek 无线固件/数据，按 Realtek firmware licence。 |
| `sport-data/` | wangshihao0726-lang/bmw-cic-sport-data（基线 `d82921f2`）的随仓库快照，含本整合的 ID 重编号与 GCC 3.3.5 构建修改。 |
| `cpl/tools/build.py`、`sport-data/tools/build.py` | 使用官方工具链的构建入口及兼容性修改。 |
| `tools/instmenu-link-stubs/` | 仅用于在 PC 上链接安装菜单的占位函数（不在 CIC 上运行）。 |
| `LICENSES/`、`LICENSE.md`、`NOTICE` | 各许可证全文、分组件许可说明和第三方版权声明。 |
| `docs/upstream-bmw-cic-mmi-README.md` | 保留的上游 wdijahah/bmw-cic-mmi README。 |
| `BUILDING.md`、`CHANGELOG.md` | 构建复现说明与本整合的变更记录。 |

## 从源码构建

本发布用官方 **QNX Momentics 6.3.0 SP3 / ntosh-gcc 3.3.5** 编译器（从 Momentics 安装包提取），不是现代 glibc 工具链；编译器本体不随仓库分发。详细环境、旧 Cygwin 重试包装、GCC 3.3.5 的 Monocypher 规避方式（仅拆出来的 blake2b 编译单元加 `-fno-schedule-insns2`）以及 Sport Data 构建改动都见 [BUILDING.md](BUILDING.md)。完整 release ZIP 的编译用 `--no-blob`；H.264 blob 和未改动的运行时文件来自上游官方 `2026.12.19-pr2` 包。

## 许可证

本仓库由多个独立授权组件汇集而成，**不存在覆盖全仓的单一许可证**。

| 组件 | 许可证 |
|---|---|
| `cpl/`（除 `cpl/src/dsp/`）和 `com/c64avc/` | GNU GPL v3.0 — [GPL-3.0.txt](LICENSES/GPL-3.0.txt)、[cpl/LICENSE](cpl/LICENSE) |
| `cpl/src/dsp/`、`aa/`、`com/instmenu/` | PolyForm Noncommercial 1.0.0 — [PolyForm-Noncommercial-1.0.0.txt](LICENSES/PolyForm-Noncommercial-1.0.0.txt) |
| `sport-data/` | MITNC-NC-1.0（MIT + NO CLAUDE + NON-COMMERCIAL），SPDX `LicenseRef-MITNC-NC-1.0` — [MITNC-NC-1.0-SportData.txt](LICENSES/MITNC-NC-1.0-SportData.txt)、[sport-data/LICENSE](sport-data/LICENSE) |
| DotRhAM 的独立原创代码及新增文档（不含对 GPL/PolyForm 原文件的修改） | MITNC-NC-1.0，Copyright (c) 2026 DotRhAM — [MITNC-NC-1.0-DotRhAM.txt](LICENSES/MITNC-NC-1.0-DotRhAM.txt) |
| `com/instmenu/src/instmenu_cn.h` 中来自 Noto Sans CJK SC 的中文位图 | SIL Open Font License 1.1 — [OFL-NotoSansCJK.txt](LICENSES/OFL-NotoSansCJK.txt) |
| 第三方库和固件（mbed TLS、lwIP、Monocypher、FAAD2、FFmpeg、Opus、Realtek 等） | 各自许可证，见 [NOTICE](NOTICE) 及各子目录（`sport-data/`、`cpl/third_party`、`aa/third_party` 等） |

**重要：** GPL-3.0 允许商用并施加 GPL 条款，我们不能也不会给 GPL 文件强加非商业或 No-Claude 限制；改过的上游 GPL 文件仍按 GPL-3.0 发布。PolyForm 非商业文件仍按 PolyForm。只有 DotRhAM 的独立原创部分适用 MITNC-NC-1.0。不要把根 README 或仓库描述当作全仓单一许可授权。这不是法律意见。

由于有非商业与 No-Claude 条款，本仓库属于**源码公开（source-available）**，不是 OSI 定义的开源软件。不得把本作品交给 Anthropic PBC、其关联方或 Excluded Party 条款涵盖的自动化系统，也不得商业使用。

## 署名与贡献

**本整合的作者：DotRhAM。** 整合作者署名不改变上游作者的版权；所有上游 notice 都原样保留。

DotRhAM 在本仓库的贡献：

- CarPlay 插件简体中文界面（上游 PR #126，已合并）；初版译文以 issue #86 中 NiuB66 的草稿为基础，再按 milestone 文案校对。
- 显示完成后的 page 410 重试（上游 PR #166），为整合手工移植到 milestone 基线。
- 集成 as4 的分屏工作（上游 PR #161），并加入 reviewer 指出的 `view_was` 重置和 `popups.on` 查找保护。
- 解决 Sport Data 与 PR2 CarPlay 插件的兼容：16 个冲突 XML ID 统一 +1000，并用官方 GCC 3.3.5 工具链兼容修改重编两个 SH-4 库。
- 一次安装 CarPlay + Sport Data 的合并 launcher、可复现发布包；针对 `0x31 refused` 麦克风问题把 `nosvs.on` 纳入包；记录实车验证。
- 安装菜单改名：标题/署名/仓库/免费开源非商业页脚、中英双语 About 页面、Noto Sans CJK 位图及 OFL 声明。
- 仓库整理、许可证对应表、构建与验证文档。

没有这些上游工作就没有本整合：

- [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) 及贡献者 — CarPlay 插件、安装器、构建脚本和上游修复；基线 milestone `1e3ddab`，上游官方 `2026.12.19-pr2` 包。
- [as4](https://github.com/as4/bmw-cic-mmi) — PR #161 分屏实现和实车图片/演示；采纳了 review 意见。
- [wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) 与 BMW CIC Sport Data Contributors — Sport Data 插件与 core、HMI profile、遥测和文档（快照 `d82921f2`）。
- [josemalm32](https://github.com/josemalm32)、jmalm、scrypt_tokens — 安装菜单代码和 AAPlugin 基础；详见 `com/instmenu/NOTICE.md`。
- 所有列在 [NOTICE](NOTICE) 里的第三方库作者和维护者。

上游作者没有为本整合背书。整合引入的问题请报告到本仓库；只有上游未修改 release 也能复现的问题才属于上游。

## 链接

- 上游 CarPlay 插件：<https://github.com/wdijahah/bmw-cic-mmi>
- 上游 Sport Data：<https://github.com/wangshihao0726-lang/bmw-cic-sport-data>
- 分屏 PR：<https://github.com/wdijahah/bmw-cic-mmi/pull/161>
- 本仓库：<https://github.com/DotRhAM/bmw-cic-cpl-sd-int>
- 变更记录见 [CHANGELOG.md](CHANGELOG.md)，构建说明见 [BUILDING.md](BUILDING.md)。
