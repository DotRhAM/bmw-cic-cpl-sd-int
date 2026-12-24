# BMW CIC CarPlay + Sport Data Integration

**English** | [简体中文](README.zh-CN.md)

A community, non-commercial source integration for BMW CIC HIGH head units. It combines the CIC CarPlay plugin (Simplified Chinese UI plus native CIC split-screen support) with BMW CIC Sport Data, and adds a branded on-device installer menu.

> **Community project.** Not affiliated with, endorsed by, or supported by BMW or Apple. Use at your own risk.
>
> **Source-available, non-commercial only.** Different components keep different licenses; there is no single license for the whole repository. Read [LICENSE.md](LICENSE.md) and [Licensing](#licensing) before reusing anything.

## Status

- **Core build, real-car run (2026-12-24):** installed on a 2012 F30 320i with CIC HIGH HmiMain `B1203-490-1215A` Build 105. CarPlay split-screen, native right-hand pane and microphone capture work; the microphone also works when no music is playing.
- **Public release installed, new installer menu validated (2026-12-24):** after the first run, the `2026.12.24` release ZIP with its rebuilt branded installer menu (title, byline, repository/non-commercial footer and Chinese/bilingual About page) was installed on the same car and passed. The owner also reports that the previous split-screen display frame/box is gone after this install (recorded as owner feedback). The CarPlay and Sport Data runtime files in the ZIP are the same builds used in the first run; the ZIP remains byte-identical (SHA-256 `a30ad2fae90581f6e1652d92454de12a5a3c7cee95e768b410654e1c46254ff1`) and only the docs/verification status was updated.
- Target: F series / **CIC HIGH**. The integration is validated on HmiMain 1215A only; upstream contains profiles for several other builds, which are unverified here.
- No MFi identity, vehicle logs or FS0 backup is published. The downloadable ZIP contains **no MFI**.

## Features

- **Simplified Chinese CarPlay UI** — translated buttons, settings and status text when the CIC reports `mmi.language` 11 (zh-Hans). Includes the merged upstream PR #126 and later language-table updates from the milestone baseline.
- **CarPlay + native CIC split screen** — PR #161 keeps a native CIC pane on the right while CarPlay runs on the left. The right pane can show the stock split-screen content, including Sport Data after the plugin renames and hooks the on-board-computer entry. Two review fixes are folded in: reset `view_was` when AirPlay returns in the same Connect, and only look up the split-screen objects when `CPLSET/popups.on` exists.
- **Page 410 retry** — the fix from PR #166, ported by hand to the milestone base: after CarPlay display-on, if page 410 has not confirmed visible/focus, re-send `EVENT_OPEN_CP` once per second for up to 20 attempts; stop on confirmation. This targets the cold-start state where video is visible but iDrive input is dead.
- **BMW CIC Sport Data** — the Sport Data plugin and core library are rebuilt with the official QNX 6.3.0 SP3 GCC 3.3.5 toolchain. Conflicting XML IDs were moved by +1000 so the plugin no longer shares IDs with the PR2 CarPlay plugin. Telemetry behaviour is upstream's read-only code.
- **Microphone without music** — an empty `CPLSET/nosvs.on` is included. On cars where the CIC refuses voice connection 0x31 without media playback, this forces the `auxsrc nosvs` fallback path used by PR2; after the 2026-12-24 install, microphone capture worked with no music. While active this disables the factory BMW SVS voice control; it is a runtime patch, not a flash or coding change.
- **One USB install** — selecting Install/Update CarPlay runs the CarPlay phase (progress 0–50), then the Sport Data phase (50–100), and reboots once. Uninstall CarPlay and Config do not run the Sport Data phase.
- **Branded installer menu** — title **BMW CIC CPL + SD INT**, byline **by DotRhAM**, repository URL and free/non-commercial footer on the main screen, plus an **About this project** page in Chinese and English.

## Requirements and safety

- BMW **CIC HIGH** only (not CIC MID, NBT or EVO). The tested car is a 2012 F30 320i with HmiMain `B1203-490-1215A` Build 105.
- Required coding in `HU_CIC` (3000 HMI): `REMOTE_HMI = aktiv`, `SVS = aktiv`. Record the original values first. Leave `MIC_OVER_MOST` at its original value. Do not change coding you do not understand.
- A legally obtained MFi accessory identity is needed for CarPlay. It is **not** in this repository or its release ZIP. Add your own `MFI/certificate.p7b` and `MFI/identity.pk8` to the USB root if you have one; never publish those files.
- Back up your working USB content and your CIC's FS0 image before changing anything. The installer menu can extract FS0 through its Config path; keep the resulting `CICVER` folder private because it contains vehicle-specific data.
- Use a **clean FAT32 USB drive**, keep the engine running (or stable 12 V supply), and do not remove the USB during installation. Use at your own risk.
- Do not buy, sell, or charge for installation: this project is non-commercial. See [LICENSE.md](LICENSE.md).

## Installation

1. **Download the latest release ZIP** from this repository's Releases page (for example `bmw-cic-cpl-sd-int-2026.12.24.zip`). It is the no-MFI package. Keep the ZIP's `SHA256SUMS.txt` for verification.
2. **Prepare the USB stick.** Format it FAT32 and delete old installer files. Extract the **contents** of the ZIP directly to the root, with no enclosing folder. The root should contain `CPL`, `CPLSET`, `ICONS`, `INSTMENU`, `SDATA`, `copie_scr.sh`, `VERSION` and the other files from the ZIP. Do not overwrite a stick full of old logs.
3. **Add your own MFi files (if you have a legally obtained identity).** Create `MFI/` at the USB root and put `certificate.p7b` and `identity.pk8` inside it. The public ZIP deliberately does not include them.
4. **Code the CIC** as listed under [Requirements and safety](#requirements-and-safety), and note what you changed. The installer does not set `REMOTE_HMI` or `SVS` for you.
5. **Start the car and wait for CIC to finish booting.** Insert the USB into the glove-box USB port and wait for the installer menu titled **BMW CIC CPL + SD INT**. On a first CarPlay install choose **Install CarPlay**; when upgrading an existing CarPlay installation choose **Update CarPlay**. Confirm with the iDrive knob.
6. **Wait for both phases.** The screen shows **CARPLAY** from 0–50, then **SPORT DATA** from 50–100. Do not pull the USB. When it reaches 100 the CIC restarts automatically. Remove the USB after the restart.
7. **After reboot, set up the split screen.** In CarPlay press the iDrive **OPTION** button to open the stock CIC options, enable the CIC split screen and choose the right-pane item that Sport Data renamed (the original On-board-computer entry). Tilt the controller right to enter the right pane, and left to return to CarPlay. This is the normal route on the tested config.
8. **Check the result.** See [Post-install checks and uninstall](#post-install-checks-and-uninstall). Re-check the microphone with music stopped; the expected result is that it works. If the screen looks normal but buttons do nothing, capture `CPLOGS` before reinstalling.

### Installer configuration already in the ZIP

| File | Value | Effect |
|---|---|---|
| `CPLSET/popups.on` | empty file | Enables stock CIC popups over CarPlay; prerequisite for PR #161 split-screen lookups. |
| `CPLSET/buttons.txt` | `option=stock`, `tilt_left=split`, `tilt_right=split` | OPTION opens stock CIC options; tilting right enters and tilting left leaves the right pane. |
| `CPLSET/split_width.txt` | `840` | CarPlay width in the split-screen layout; PR #161 accepts 760, 800 or 840. Re-run Update after editing. |
| `CPLSET/logs.on` | `1` | Keep logs in `CPLOGS` to make failures diagnosable. |
| `CPLSET/nosvs.on` | empty file | Enables the nosvs runtime fallback; avoids the `voice: 0x31 refused` / no-microphone-without-music failure. |
| `CPLSET/autostart.off` | **absent** | Auto-open CarPlay is ON by default. Use **Config** in the installer menu to change it. |

The menu title/version is `2026.12.24`. The original upstream blobs (`CPL/h264blob*`, `CPL/auxsrc`, `CPL/cicaalive`, `CPL/dspload`, `CPL/install.sh`) are preserved from the official upstream PR2 package. The combined launcher is the only installer logic change.

## Post-install checks and uninstall

- **Setup file check:** `CPLINSTALL.TXT` on the USB (after the post-install reboot/reinsert) should list `SWITCH_SET nosvs.on` or `SWITCH_AUTO nosvs.on`. Logs live in `CPLOGS/<n>/`; useful files are `plugin.log`, `cicplay.log`, `auxsrc.log`.
- **Cold-start check:** with Auto-open ON, confirm that after cold boot the CarPlay screen accepts iDrive input and you can select content. `plugin.log` lines containing `page 410 open confirmed` or `page 410 not visible, resending EVENT_OPEN_CP` show the retry path working.
- **Sport Data check:** open the normal iDrive Sport Data page, then the split-screen right pane. On 1215A, upstream listed coolant temperature, oil temperature and RPM for this build as needing more real-car confirmation; this integration does not change the telemetry implementation. If a value is missing, capture logs instead of repeated installs.
- **Microphone:** test with no media playing. If it fails again, keep `CPLOGS` and `CPLINSTALL.TXT` — they show whether 0x31 was refused or the capture stream was silent.
- **Uninstall CarPlay:** insert the USB, choose **Uninstall CarPlay** in the installer menu. This removes the CPL plugin and reboots; it does not remove Sport Data.
- **Uninstall Sport Data only:** use the separate `BMW-CIC-SportData-Uninstall-renumbered.zip` release asset on a clean FAT32 stick; it removes the SDP plugin and `/mnt/hbdebug/sdata` without touching CarPlay.
- **Rollback:** the cleanest rollback is a previously working installer USB and known-good FS0/coding notes. Keep that USB and its logs intact.
- **README privacy:** `INSTALL.TXT`, `INSTMENU.TXT`, `CPLINSTALL.TXT`, `SDATA_INSTALL.log` and `CPLOGS` can contain VIN/FSC or other vehicle data. Do not post them unredacted.

## Repository layout

| Path | Contents |
|---|---|
| `cpl/` | CPL CarPlay plugin, build script, stick configuration and upstream docs. GPL-3.0 except `cpl/src/dsp/` (PolyForm Noncommercial 1.0.0). |
| `aa/` | AAPlugin shared code and third-party libraries used by the build. PolyForm Noncommercial 1.0.0. |
| `com/c64avc/` | DM642 decoder shim. GPL-3.0. |
| `com/instmenu/` | On-device installer menu, including the DotRhAM branding, Chinese glyphs and About page. PolyForm Noncommercial 1.0.0. |
| `com/wireless/` | Realtek wireless firmware/data under Realtek's firmware licence. |
| `sport-data/` | Vendored snapshot of wangshihao0726-lang/bmw-cic-sport-data (base `d82921f2`) with the integration ID remap and GCC 3.3.5 build changes. |
| `cpl/tools/build.py`, `sport-data/tools/build.py` | Reproducible build entry points with the official-toolchain workarounds used here. |
| `tools/instmenu-link-stubs/` | Link-only stubs (not for the CIC) used to link the standalone installer menu with the official compiler. |
| `LICENSES/`, `LICENSE.md`, `NOTICE` | Upstream and third-party license texts plus the per-component map. |
| `docs/upstream-bmw-cic-mmi-README.md` | The upstream wdijahah/bmw-cic-mmi README preserved for reference. |
| `BUILDING.md`, `CHANGELOG.md` | Build reproduction notes and the integration change log. |

## Building from source

The release was built with the official **QNX Momentics 6.3.0 SP3 / ntosh-gcc 3.3.5** compiler from the Momentics installation payload, not with a modern glibc toolchain. The compiler itself is not redistributed here. See [BUILDING.md](BUILDING.md) for the exact toolchain environment, the old-Cygwin retry wrapper, the GCC 3.3.5 Monocypher workaround (only the split-out blake2b translation unit uses `-fno-schedule-insns2`) and the Sport Data build changes. The full release ZIP uses `--no-blob`; H.264 blobs and unchanged runtime files are copied from the official upstream 2026.12.19-pr2 package.

## Licensing

This is an aggregate of separately licensed components. **No single license applies to the whole repository.**

| Component | License |
|---|---|
| `cpl/` (except `cpl/src/dsp/`) and `com/c64avc/` | GNU GPL v3.0 — [GPL-3.0.txt](LICENSES/GPL-3.0.txt), [cpl/LICENSE](cpl/LICENSE) |
| `cpl/src/dsp/`, `aa/`, `com/instmenu/` | PolyForm Noncommercial 1.0.0 — [PolyForm-Noncommercial-1.0.0.txt](LICENSES/PolyForm-Noncommercial-1.0.0.txt) |
| `sport-data/` | MITNC-NC-1.0 (MIT + NO CLAUDE + NON-COMMERCIAL), SPDX `LicenseRef-MITNC-NC-1.0` — [MITNC-NC-1.0-SportData.txt](LICENSES/MITNC-NC-1.0-SportData.txt), also [sport-data/LICENSE](sport-data/LICENSE) |
| DotRhAM's original standalone code and these integration documentation changes (not changes inside GPL/PolyForm files) | MITNC-NC-1.0, Copyright (c) 2026 DotRhAM — [MITNC-NC-1.0-DotRhAM.txt](LICENSES/MITNC-NC-1.0-DotRhAM.txt) |
| Embedded Chinese bitmap glyphs from Noto Sans CJK SC (`com/instmenu/src/instmenu_cn.h`) | SIL Open Font License 1.1 — [OFL-NotoSansCJK.txt](LICENSES/OFL-NotoSansCJK.txt) |
| Third-party libraries and firmware (mbed TLS, lwIP, Monocypher, FAAD2, FFmpeg, Opus, Realtek, etc.) | Their own licenses, listed in [NOTICE](NOTICE) and in the sub-directories (`sport-data/`, `cpl/third_party`, `aa/third_party`, ...) |

**Important:** GPL-3.0 permits commercial use and imposes GPL terms; we cannot and do not add non-commercial or No-Claude restrictions on top of GPL-covered files. Changes made to upstream GPL files remain GPL-3.0. Likewise, the PolyForm Noncommercial parts stay under PolyForm. Only the standalone original work by DotRhAM uses MITNC-NC-1.0. Do not treat the root README or repository description as a single-license grant. This is not legal advice.

Because of the non-commercial and No-Claude terms, this repository is **source-available**, not OSI-approved open-source software. The files must not be provided to Anthropic PBC, its affiliates or automated systems covered by the Excluded Party clause, and they may not be used commercially.

## Credits and contributions

**Author of this integration build: DotRhAM.** Do not confuse the integration's authorship with the upstream authors' copyrights; all upstream notices are retained.

DotRhAM's work in this repository:

- Simplified Chinese UI for the CarPlay plugin (upstream PR #126, merged); initial translation basis from NiuB66's draft in issue #86 and reviewed against the milestone strings.
- Page-410 retry after display-on (upstream PR #166); manually ported onto the milestone baseline for this integration.
- Integrated as4's split-screen work (upstream PR #161), including the reviewer-suggested `view_was` reset and `popups.on` lookup guard.
- Sport Data compatibility for the PR2 CarPlay plugin: renumbered the 16 conflicting XML IDs by +1000 and rebuilt both SH-4 libraries with the official GCC 3.3.5 toolchain workarounds.
- One-pass combined installer launcher (CarPlay then Sport Data), built the reproducible release bundle, added `nosvs.on` to address the `0x31 refused` microphone failure, and documented real-car validation.
- Rebranded installer menu: title/byline/repo/free-noncommercial footer, Chinese/bilingual About page, Noto Sans CJK bitmap glyphs, and its OFL notice.
- Repository packaging, license map and build/verification documentation.

Upstream work without which this would not exist:

- [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) and its contributors — CarPlay plugin, installer, build scripts and upstream fixes; baseline milestone `1e3ddab` and official `2026.12.19-pr2` package.
- [as4](https://github.com/as4/bmw-cic-mmi) — PR #161 split-screen implementation and car photo/demo; review feedback incorporated.
- [wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) and BMW CIC Sport Data Contributors — Sport Data plugin/core, HMI profiles, telemetry and documentation (snapshot `d82921f2`).
- [josemalm32](https://github.com/josemalm32), jmalm and scrypt_tokens — install menu code and AAPlugin foundations; see `com/instmenu/NOTICE.md`.
- All third-party library authors and maintainers listed in [NOTICE](NOTICE).

None of the upstream authors endorse this integration build. Bugs in the integration should be reported to this repository, not to upstream, unless the same issue is reproducible with their unmodified release.

## Links

- Upstream CarPlay plugin: <https://github.com/wdijahah/bmw-cic-mmi>
- Upstream Sport Data: <https://github.com/wangshihao0726-lang/bmw-cic-sport-data>
- Split-screen PR: <https://github.com/wdijahah/bmw-cic-mmi/pull/161>
- This repository: <https://github.com/DotRhAM/bmw-cic-cpl-sd-int>
- See [CHANGELOG.md](CHANGELOG.md) for the 2026.12.24 snapshot and [BUILDING.md](BUILDING.md) for build details.
