# BMW CIC CarPlay + Sport Data 整合包

[English](README.md) | **简体中文**

面向 BMW CIC HIGH 的社区非商业整合包：通过同一个 U 盘安装，提供带简体中文界面的 Apple CarPlay（支持与原厂 CIC 分屏同时显示）以及 BMW CIC Sport Data 只读数据页面。

> 社区项目，与 BMW、Apple 无关联，也未获其认可或支持。使用风险自担。
>
> **源码状态（2026-12-25）：** `main` 已同步上游 BMW CIC Sport Data **v1.1.6**。GitHub 最新发布仍是 **2026.12.24**；本次源码同步尚未发布，也尚未重新实车验证。

## 实车展示

![2012 F30 320i：CarPlay 与 CIC 原厂分屏，右侧显示 Sport Data](docs/images/f30-carplay-sportdata-split.jpg)

*实车照片：左侧 CarPlay，右侧原厂分屏窗显示 Sport Data（2026-12-24）。*

![安装器 About 页面](docs/images/installer-about.jpg)

*安装器 About 页面。*

## 兼容性

- 仅适用于 **BMW CIC HIGH** 车机（不适用于 CIC MID、NBT、EVO）。
- 实车验证：2012 F30 320i，HmiMain `B1203-490-1215A` Build 105（2026-12-24）。其它 CIC HIGH 配置没有验证。2026-12-25 的 Sport Data v1.1.6 源码同步尚未再次实车验证。
- 需要在 `HU_CIC`（3000 HMI）里设置 `REMOTE_HMI = aktiv`、`SVS = aktiv`；先记录原值。`MIC_OVER_MOST` 保持原车值。
- CarPlay 需要合法的 MFi 身份。公开安装包**不含 MFI**，请使用你自己合法取得的 `certificate.p7b` 和 `identity.pk8`。

## 功能

- CarPlay 简体中文界面（CIC 语言为简体中文时显示）。
- CarPlay 与 CIC 原厂分屏同时显示：CarPlay 在左，原厂分屏窗在右。分屏窗可选择 Sport Data。
- BMW CIC Sport Data：水温、油温、转速、电压、剩余油量等只读数据，可读取时也支持车速（具体可用项目以车型配置为准）。
- 最新的 v1.1.6 核心：背景采集默认开启，可在 Sport Data 页面切换；新增车型配置，并更新原厂分屏的焦点处理。
- 一个安装包完成 CarPlay 与 Sport Data 的安装／更新。

## 安装前准备

1. **备份**：保留现在能用的 U 盘、车机 FS0 和原厂 coding 记录。FS0 含车辆专属信息，请勿公开。
2. **准备 U 盘**：干净的 FAT32 U 盘；把 release ZIP 的**内容**直接解压到根目录，不要外面再套文件夹。根目录应看到 `CPL`、`CPLSET`、`ICONS`、`INSTMENU`、`SDATA`、`copie_scr.sh`、`VERSION` 等。
3. **放入你自己的 MFi**：在 U 盘根目录建 `MFI/`，放入 `certificate.p7b` 与 `identity.pk8`。
4. **着车**，等 CIC 完全启动。保持供电稳定。

## 安装

1. 从本仓库 Release 下载最新的 `bmw-cic-cpl-sd-int-*.zip`（无 MFI），可用 `SHA256SUMS.txt` 校验。
2. 把 U 盘插入手套箱 USB，等待安装界面出现。
3. 首次安装选 **Install CarPlay**；已有旧版时选 **Update CarPlay**。用 iDrive 旋钮选择并确认。
4. 等待进度：**CARPLAY** 0–50，然后 **SPORT DATA** 50–100。中途不要拔 U 盘。
5. 完成后 CIC 会自动重启一次；重启后拔下 U 盘。

安装完成后 Auto-open 为开启状态，冷启动会自动连接 CarPlay。

## 使用

### 分屏与 Sport Data

- 在 CarPlay 画面按 iDrive 的 **OPTION** 键，打开原厂 **分屏显示 / Split screen**。
- 要在右栏显示 Sport Data，请选择原厂分屏内容菜单里的 **Sport Data**。启用 Sport Data 的右侧分屏后，菜单里原来的旅程电脑项会改名为 **Sport Data**；右侧窗格标题仍由原厂显示为 **旅程电脑**。关闭后菜单项恢复原状。
- 菜单里仍显示旅程电脑就直接选它，显示 Sport Data 就选 Sport Data。旋钮向右推进入右侧分屏，向左推回到 CarPlay。
- 也可以直接从 iDrive 常规页面的 Sport Data 页面查看数据。

### 常用设置

- **Auto-open**：默认开启。需要开关时，插入本 U 盘，在安装界面选 **Config**。
- **背景采集（Background polling）**：默认开启，为顶栏和分屏刷新数据；在 Sport Data 页面设为关闭后，只在查看该页面时采集，也可为其它诊断软件释放诊断连接。
- **分屏宽度**：默认 840；可把 U 盘 `CPLSET/split_width.txt` 改为 `760` 或 `800`，再插入 U 盘选择 **Update CarPlay** 生效。
- **更新版本**：下载新 release，清空 U 盘后解压新包（保留你自己的 MFi），再选 **Update CarPlay**。
- **卸载 CarPlay**：插入 U 盘，在安装界面选 **Uninstall CarPlay**（CIC 会重启）。
- **只卸载 Sport Data**：用单独的 `BMW-CIC-SportData-Uninstall-renumbered.zip` 放到干净 FAT32 U 盘安装；不会动 CarPlay。

### 注意事项

- 使用本包时，原厂 BMW SVS 语音控制不可用。
- Sport Data 为只读显示，数据是否可用依车型和配置而定。
- 如安装失败或显示异常，请先保留并查看 U 盘上的 `CPLINSTALL.TXT`、`SDATA_INSTALL.log` 和 `CPLOGS/`。这些文件可能含 VIN 等车辆信息，不要直接公开发布。
- 请勿把含 `MFI/` 的 U 盘或安装包发给别人。

## 许可与致谢

整合与维护：**DotRhAM**。本项目基于 [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi)、[wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) 等上游作品，完整贡献与致谢见 [CREDITS.md](CREDITS.md)。

不同组件使用不同许可证，详见 [LICENSE.md](LICENSE.md) 与 [NOTICE](NOTICE)。除 GPL-3.0 覆盖的部分外，其余许可禁止商业使用。本仓库不是 OSI 定义的开源许可；GPL 部分仍按 GPL-3.0 授权。构建与变更记录见 [BUILDING.md](BUILDING.md)、[CHANGELOG.md](CHANGELOG.md)。
