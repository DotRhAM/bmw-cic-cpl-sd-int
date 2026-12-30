# BMW CIC CarPlay + Sport Data Integration

**English** | [简体中文](README.zh-CN.md)

A community, non-commercial package for BMW CIC HIGH head units. One USB install adds Apple CarPlay with a Simplified Chinese UI and native CIC split-screen support, plus the BMW CIC Sport Data readout page.

> Community project. Not affiliated with, endorsed by, or supported by BMW or Apple. Use at your own risk.
>
> **Build 1.1.11 RU/EN:** Sport Data is based on [upstream a196d79](https://github.com/wangshihao0726-lang/bmw-cic-sport-data/commit/a196d79e2231866cc4967f2f688041783137dd3f). The combined package targets E60 B1107-501-1121A Build 11. The language button alternates between Russian and English. Existing Chinese preferences open in Russian. The right pane follows CIC language and displays ATF for supported GS19 and GSB233 profiles. The package uses a 760-pixel CarPlay view area. In-car validation is pending.

## Gallery

![2012 F30 320i: CarPlay beside the CIC native split screen, with Sport Data on the right](docs/images/f30-carplay-sportdata-split.jpg)

*Real-car photo: CarPlay on the left and the native CIC split-screen pane showing Sport Data on the right (2026-12-24).*

![Installer About page](docs/images/installer-about.jpg)

*Installer About page.*

## Compatibility

- **BMW CIC HIGH only** (not CIC MID, NBT or EVO).
- Verified on a 2012 F30 320i, HmiMain `B1203-490-1215A` Build 105 (2026-12-24). Other CIC HIGH configurations have not been verified. The 2026-12-25 Sport Data v1.1.6 source sync has not yet been re-verified in a car.
- Set `REMOTE_HMI = aktiv` and `SVS = aktiv` in `HU_CIC` (3000 HMI), and record the original values first. Leave `MIC_OVER_MOST` unchanged.
- CarPlay requires a legally obtained MFi identity. The public package contains **no MFI**; use your own `certificate.p7b` and `identity.pk8`.

## Features

- Simplified Chinese CarPlay interface when the CIC language is Simplified Chinese.
- CarPlay together with the CIC's native split screen: CarPlay on the left, the native split-screen pane on the right. The right pane can show Sport Data.
- BMW CIC Sport Data: read-only coolant temperature, oil temperature, RPM, voltage and fuel data, plus vehicle speed where available (available items depend on the vehicle and profile).
- Latest v1.1.6 core: background polling is on by default and can be toggled on the Sport Data page; expanded vehicle profiles and updated native split-screen focus handling.
- One package installs or updates both CarPlay and Sport Data.

## Before you install

1. **Back up** your working USB content, the CIC FS0 image and the original coding values. FS0 contains vehicle-specific data; keep it private.
2. **Prepare a clean FAT32 USB stick.** Extract the **contents** of the release ZIP directly to its root; do not add an enclosing folder. You should see `CPL`, `CPLSET`, `ICONS`, `INSTMENU`, `SDATA`, `copie_scr.sh`, `VERSION` and the other files at the root.
3. **Add your own MFi files:** create `MFI/` at the USB root and place `certificate.p7b` and `identity.pk8` inside.
4. **Start the car** and wait for the CIC to finish booting. Keep the power supply stable.

## Installation

1. Download the latest `bmw-cic-cpl-sd-int-*.zip` (no MFI) from this repository's Releases page; verify it with `SHA256SUMS.txt` if desired.
2. Insert the USB into the glove-box USB port and wait for the installer screen.
3. Choose **Install CarPlay** for a first install, or **Update CarPlay** if you already have an older version. Select and confirm with the iDrive controller.
4. Wait for the progress bar: **CARPLAY** 0–50, then **SPORT DATA** 50–100. Do not remove the USB drive in the middle.
5. The CIC restarts automatically when finished. Remove the USB after the restart.

Auto-open is enabled after installation; on a cold start the car connects to CarPlay automatically.

## Using

### Split screen and Sport Data

- While CarPlay is on screen, press the iDrive **OPTION** button and open the native **Split screen** setting.
- To show Sport Data, select **Sport Data** in the native split-screen content menu. When Sport Data's right pane is active, the original On-board-computer menu entry is renamed **Sport Data**; the pane heading remains the stock **On-board computer**. Disabling the overlay restores the original entry.
- If the menu still shows **On-board computer**, select it; if it shows **Sport Data**, choose that. Tilt the controller right to enter the split pane, and left to return to CarPlay.
- Sport Data is also available from its normal iDrive page.

### Common settings

- **Auto-open:** on by default. To toggle it, insert this USB stick and choose **Config** on the installer screen.
- **Background polling:** on by default; it refreshes the top bar and split screen. Turn it off on the Sport Data page to poll only while viewing that page or to release the diagnostic connection for another app.
- **Split-screen width:** default 760. Change `CPLSET/split_width.txt` on the USB to `800` or `840`, then insert the USB and choose **Update CarPlay** to apply it.
- **Update:** download a newer release, clear the USB, extract the new package (keep your own MFi files), then choose **Update CarPlay**.
- **Uninstall CarPlay:** insert the USB and choose **Uninstall CarPlay** on the installer screen; the CIC restarts.
- **Uninstall Sport Data only:** use the separate `BMW-CIC-SportData-Uninstall-renumbered.zip` on a clean FAT32 USB stick; it does not touch CarPlay.

### Notes

- The original BMW SVS voice control is unavailable while this package is in use.
- Sport Data is read-only; whether a value is available depends on the vehicle configuration.
- If installation fails or the display is abnormal, keep and inspect `CPLINSTALL.TXT`, `SDATA_INSTALL.log` and `CPLOGS/` on the USB. These may contain VIN or other vehicle data; do not publish them unredacted.
- Do not share a USB stick or installation ZIP that contains `MFI/`.

## Licence and credits

Integration and maintenance: **DotRhAM**. This project builds on [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi), [wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) and other upstream work. Full credits and contribution notes are in [CREDITS.md](CREDITS.md).

Different components keep different licences; see [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). Except for components under GPL-3.0, commercial use is not permitted. This repository is not under a single OSI-approved open-source licence; GPL-covered components remain GPL-3.0. Build and change records: [BUILDING.md](BUILDING.md), [CHANGELOG.md](CHANGELOG.md).
