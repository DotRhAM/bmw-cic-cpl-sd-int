# Licensing overview / 许可总览

This repository is a distribution of **separately licensed components**. It is not released under one license. Use the map below, the original `LICENSE`/`NOTICE` files and the sub-project directories together. If any statement here is unclear, the original license text of the relevant component controls for that component.

本仓库汇集了多个**各自独立授权**的组件，不存在全仓统一的许可证。请结合本表、原项目的 LICENSE/NOTICE 文件与各子目录共同理解；有疑义时，以对应组件原来的许可证全文为准。

## Component map / 分组件对照

| Path / files | License | Full text / notice |
|---|---|---|
| `cpl/` except `cpl/src/dsp/` | **GPL-3.0** (GNU GPL v3.0); includes DotRhAM's changes to those upstream files | [LICENSES/GPL-3.0.txt](LICENSES/GPL-3.0.txt), [cpl/LICENSE](cpl/LICENSE), [NOTICE](NOTICE) |
| `com/c64avc/` | **GPL-3.0** | [com/c64avc/LICENSE](com/c64avc/LICENSE), [NOTICE](NOTICE) |
| `cpl/src/dsp/` | **PolyForm Noncommercial 1.0.0** | [cpl/src/dsp/LICENSE.md](cpl/src/dsp/LICENSE.md), [LICENSES/PolyForm-Noncommercial-1.0.0.txt](LICENSES/PolyForm-Noncommercial-1.0.0.txt) |
| `aa/` | **PolyForm Noncommercial 1.0.0** | [aa/LICENSE.md](aa/LICENSE.md), [NOTICE](NOTICE) |
| `com/instmenu/` (installer menu; includes DotRhAM's branding, Chinese About page and `src/instmenu_cn.h` generated bitmaps) | **PolyForm Noncommercial 1.0.0**; embedded Noto Sans CJK glyph data also carries **SIL OFL 1.1** | [com/instmenu/LICENSE.md](com/instmenu/LICENSE.md), [com/instmenu/NOTICE.md](com/instmenu/NOTICE.md), [LICENSES/OFL-NotoSansCJK.txt](LICENSES/OFL-NotoSansCJK.txt) |
| `com/wireless/` | Realtek firmware license(s), see the files in that directory | [NOTICE](NOTICE) |
| `sport-data/` | **MITNC-NC-1.0** (MIT + NO CLAUDE + NON-COMMERCIAL); SPDX `LicenseRef-MITNC-NC-1.0` | [sport-data/LICENSE](sport-data/LICENSE), [LICENSES/MITNC-NC-1.0-SportData.txt](LICENSES/MITNC-NC-1.0-SportData.txt) |
| Original standalone work authored by DotRhAM, and standalone integration docs (`README.md`, `README.zh-CN.md`, `BUILDING.md`, `CHANGELOG.md`, `LICENSE.md`, `CREDITS.md`), plus `tools/instmenu-link-stubs/*.c` | **MITNC-NC-1.0**, Copyright (c) 2026 DotRhAM | [LICENSES/MITNC-NC-1.0-DotRhAM.txt](LICENSES/MITNC-NC-1.0-DotRhAM.txt) |
| Third-party libraries statically linked or vendored (mbed TLS, lwIP, Monocypher, FAAD2, FFmpeg portions, Opus, playfair, UxPlay, rtw88 tables, etc.) | Their own licenses (GPL-2.0+ / LGPL-2.1+ / Apache-2.0 / BSD-2 / BSD-3 / CC0 and others) | [NOTICE](NOTICE) and the license files under `aa/third_party`, `cpl/third_party`, `sport-data/`, etc. |

## Why there is no single repository license / 为什么不是单一许可证

- **GPL-3.0** permits commercial use and requires that derivative works remain GPL-3.0. DotRhAM's modifications inside `cpl/` and `com/c64avc/` are derivatives of GPL code and therefore remain GPL-3.0. They are **not** relicensed under a non-commercial or No-Claude term. The non-commercial/No-Claude terms used for non-GPL components do not override that grant for GPL-covered components.
- **PolyForm Noncommercial 1.0.0** applies to `aa/`, `cpl/src/dsp/` and `com/instmenu/` (including our modified installer menu). It is a non-commercial license; separate permission from the relevant copyright holder would be needed for commercial use.
- **MITNC-NC-1.0** is used for `sport-data/` and for DotRhAM's standalone original work. Its full terms, including the Excluded Party (Anthropic PBC and affiliates) and non-commercial restrictions, are in the two MITNC text files above. DotRhAM's copy keeps the exact same terms and only changes the copyright holder line.
- **SIL OFL 1.1** accompanies the generated Noto Sans CJK bitmaps (source `com/instmenu/src/instmenu_cn.h`); the font file itself is not included.
- Third-party notices in [NOTICE](NOTICE) are retained verbatim. Not all third-party licenses are non-commercial; consult each one.

If you need a different license for a component, ask that component's copyright holders. Nothing here is legal advice.

## Is this open source? / 是否开源

Speaking precisely: this is **source-available**. The OSI definition of open source does not allow the non-commercial and No-Claude restrictions carried by MITNC-NC-1.0 (and the PolyForm parts are also non-commercial). The code and build files are public and free for personal, educational and non-commercial community use under the terms above. The project uses the phrase 'free and open source - non-commercial only' on the installer screen in the colloquial sense of public source and free-of-charge use, not as an OSI certification.

## Plain-language summary (non-binding) / 通俗摘要（非正式）

- Don't sell it, don't charge for installation, don't ship it in a commercial bundle without permission. / 不要卖包、收费安装或未获许可放进商业产品。
- Don't feed the MITNC-covered work to Anthropic or its covered automated systems. / 不要把 MITNC 覆盖的作品交给 Anthropic 或其条款涵盖的自动化系统。
- GPL parts remain GPL: if you receive them, GPL-3.0 gives you its usual rights and duties. / GPL 部分仍给你 GPL-3.0 的通常权利和义务。
- Keep copyright notices and the full license texts with copies. / 转发时保留版权声明与许可证全文。
- This summary is only orientation; the actual license texts control. / 本摘要仅为提示，以许可证原文为准。
