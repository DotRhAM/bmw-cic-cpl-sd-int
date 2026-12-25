# Building and verification notes

This document describes how the 2026.12.24 integration build was produced and how the 2026-12-25 Sport Data v1.1.6 sync was rebuilt. It is a record of the build work, not a one-command SDK distribution. The official QNX compiler and proprietary data are not included in this repository.

## 1. Toolchain used

- Official **QNX Momentics 6.3.0 SP3** Windows host toolchain extracted from the installer payload: `ntosh-gcc-3.3.5.exe`, `ntosh-g++.exe`, `ntosh-as.exe`, `ntosh-ld.exe`, `ntosh-ar.exe`, `ntosh-strip.exe` and the matching SH-4 target headers/libraries.
- Environment: `QNX_HOST=<host/win32/x86>`, `QNX_TARGET=<target/qnx6>`, and the QNX host `usr/bin` directory on `PATH` (the old Cygwin `cygwin1.dll` is next to the compiler; without it `cc1.exe` fails to start).
- The compiler was invoked directly for the compile steps. The official `qcc` wrapper has its own license gate; no license-bypass is included or needed in these notes. Obtain the licensed toolchain from QNX/BlackBerry or use the equivalent official installation from your own licensed Momentics 6.3.0 SP3.
- Build host: Windows 11 + Git Bash/Python 3.13. The old Cygwin tools sometimes fail with empty stderr or `heap allocated`/`fork`/`died before initialization`; our build scripts retry only those transient failures. Real compiler diagnostics still fail the build.

## 2. CarPlay integration (cpl)

Baseline: `wdijahah/bmw-cic-mmi` milestone `1e3ddab` (with PR #126 Chinese UI already merged), plus the split-screen integration, manual #166 retry port, nosvs switch and the GCC 3.3.5 compatibility changes recorded in `CHANGELOG.md` and `docs/upstream-bmw-cic-mmi-README.md`.

Build entry point: `python cpl/tools/build.py --out <out-dir> --no-blob` with `QNX_HOST`, `QNX_TARGET`, `ICONS_DIR` set. `--no-blob` produces new runtime libraries without the proprietary H.264 blobs. In the release package the official upstream blobs (`CPL/h264blob*`), `CPL/auxsrc`, `CPL/cicaalive`, `CPL/dspload`, `CPL/install.sh` and icons come from the official upstream `2026.12.19-pr2` package unchanged.

Important build-only changes in `cpl/tools/build.py`:

- Long compiler commands containing quoted macro values are written to a temporary Bash script and executed through `bash`; this avoids Windows command-line quoting and length limits with old Cygwin GCC.
- Old-Cygwin transient failures with empty stderr are retried a small number of times; actual diagnostics stop the build.
- GCC 3.3.5 ICE with `-finline-functions` on `monocypher.c`: the original `blake2b_compress` function was moved to a separate translation unit, `cpl/third_party/monocypher/src/monocypher_blake2b.c`. Only that TU is compiled with `fast_flags + -fno-schedule-insns2`; `monocypher.c` keeps the normal `-O2 -finline-functions` flags and second scheduling pass. No other functions lose inlining.

Build output was checked to be ELF32 little-endian SuperH SH, with the same NEEDED libraries, dynamic import set and no TEXTREL as the official upstream binaries. The `libcicplay.so` / `CPPlugin.so` artifacts in the release are the ones from this build. No QNX runtime or emulator test was run during compilation.

## 3. Sport Data build

The vendored tree is `sport-data/`, synced to upstream `9053c7dbff2214cb8393d3161e8ac55fad164925` (v1.1.6, 2026-12-24). Integration changes are XML ID renumbering, official-QNX-GCC3.3.5 build compatibility and the build-size adjustment below; compare against that upstream commit to see every edit.

- `assets/sdata/SDPlugin.xml` and `include/sdata/sd_core_abi.h`: conflicting IDs shifted by +1000 (hmiState 50→1050, 70→1070; components/labels/buttons 60–63→1060–1063, 71→1071, 72→1072, 74→1074, 75→1075; models 560–566→1560–1566). **HINT is 1566**: keeping 566 would break the contiguous `SD_MODEL_OPT_OFF..SD_MODEL_OPT_HINT` range used by `publish_model`. New upstream Background polling UI keeps button 68, action 581 and model 598. `tools/make_install_usb.py` passes with 49 unique IDs; an independent comparison finds no overlap with CarPlay `CPPlugin.xml` (120 IDs) or Android Auto `AAPlugin.xml` (31 IDs).
- `tools/build.py`: accepts the official `ntosh-gcc-3.3.5.exe`/`ntosh-as.exe`/`ntosh-ld.exe`/`ntosh-strip.exe` path layout and its GCC 3.3.5 libgcc directory; drops flags the 2003 compiler does not understand (`-Wextra`, `-Werror`, `-fno-stack-protector`, `--isa=sh4`, `-nostdinc/-nostdinc++`, `--hash-style=sysv`, `-z text`); retries known old-Cygwin transient failures. Upstream v1.1.6's `-ffunction-sections -fdata-sections` and link `--gc-sections` are kept. With GCC 3.3.5 at `-O2`, `libsportdata_core.so` was 139,324 B and failed the unchanged 128 KiB (`131,072` B) self-check; appending `-Os` to `sd_core_cflags` (only the sd_core translation units) yields 117,000 B and passes. No size limit was raised in the verifier.
- `tools/verify_sh4_elf.py` still allows the missing `PT_GNU_STACK` note because the official QNX 6.3.0 SP3 ld (2.12.1) does not emit it; all other ELF export/import/SONAME checks stay strict. `tests/test_tools.py` accepts that documented exception. `tests/test_sd_plugin_host.c` now uses 2048 test-only model-text slots instead of 640, so renumbered IDs up to 1566 are stored and read correctly.
- `python tools/build.py --sh4` with the QNX toolchain path in `QNX_HOST`/`QNX_TARGET` produced `SDPlugin.so` (17,104 B), `libsportdata_core.so` (117,000 B) and `sdata_helper` (3,764 B). v1.1.6 includes `src/plat/qnx_crt1_sh4.S`, so the helper is now built from source instead of reusing the upstream v1.1.1 binary. All six ELF profile checks and the XML validator pass (49 unique IDs).
- Host-side tests were run on Linux/GCC 15 from a copy with `-D_DEFAULT_SOURCE` added to the host compile flags (needed to expose `usleep` under glibc in `-std=c99`; it does not affect the QNX build). Results: all core unit tests pass; four native split-screen simulations pass; MOIP 1.2 / GMTP E2E passes; 40 polling tests pass; `test_tools.py` reports 37 tests OK with 19 skipped in that environment. Details and hashes are in `verification.txt`.

## 4. Installer menu (com/instmenu)

- Official `ntosh-gcc-3.3.5.exe` built the new `INSTMENU/instmenu` (101,228 B, `.text` 0x8dc0):
  - compile: `ntosh-gcc-3.3.5.exe -std=gnu99 -m4 -ml -Os -Wall -D_QNX_SOURCE -DIM_VERSION='"2026.12.24"' -Icom/instmenu/src -Icpl/src/plugin -c com/instmenu/src/instmenu.c -o instmenu.o`
  - link with `tools/instmenu-link-stubs` libraries (below), `-m4 -ml -Os`.
- The CIC's proprietary `libgf` and `libproject_qnxapp_collect_srvlayermanager_client` are not available on a PC. `tools/instmenu-link-stubs/gf_stub.c` and `lmgr_stub.c` are **link-only** stubs created by DotRhAM; they are never installed on the CIC. The resulting binary has NEEDED `libgf.so.1`, `libproject_qnxapp_collect_srvlayermanager_client.so`, `libc.so.2`, `FLAGS_1 NOW`, and the same 83 undefined symbol names as the official installer-menu binary.
- The Chinese/bilingual About page uses `com/instmenu/src/instmenu_cn.h`, generated by `python com/instmenu/tools/gen_cn_glyphs.py <path-to-NotoSansCJKsc-Regular.otf>` (Pillow, 22 px, threshold 80). The font itself is not redistributed; OFL text is in `LICENSES/OFL-NotoSansCJK.txt`.
- Verification output for the binary is in [verification.txt](https://github.com/DotRhAM/bmw-cic-cpl-sd-int/blob/main/verification.txt). The text layout is calculated for 1280×480 and measured to fit within 1260 px. The rebuilt menu was subsequently installed on its target CIC as part of the public `2026.12.24` release and passed (owner report, 2026-12-24).
- For the unreleased 2026-12-25 package only the version string was bumped: compiling the same source with `-DIM_VERSION='"2026.12.25"'` gives the same 101,228-byte binary except one byte (the version digit); it has not been re-tested in a car.

## 5. Assembling a full release payload

The source tree intentionally does not contain MFI, QNX compiler, or H.264 blob content. To reproduce the release payload:

1. Obtain the official upstream `2026.12.19-pr2` full package (with its blobs and installer).
2. Overlay the newly built CPL runtime files from `cpl/tools/build.py` output (`CPL/libcicplay.so`, `CPL/CPPlugin.so`, `CPL/CPPlugin.xml` and any other built files changed by this integration).
3. Add `SDATA/` and `OPTIONAL_HMI_PROFILES/` from the renumbered Sport Data package build, the `CPLSET` configuration listed in the README (including empty `nosvs.on` and `popups.on`), and the combined root `copie_scr.sh` that runs CarPlay then Sport Data in one run.
4. Replace `INSTMENU/instmenu` with the new binary and update notices/OFL/version (`2026.12.25` for the 2026-12-25 unreleased package; the last public release remains `2026.12.24`) using this repository's files.
5. Do **not** include `MFI/` in the public archive or any local package. Verify every zip entry and the SHA-256 values in the manifest before publishing.

The public release is a **no-MFI ZIP**; users with their own lawfully obtained identity add `MFI/certificate.p7b` and `MFI/identity.pk8` themselves.

## 6. Verification summary

- ZIP integrity and per-entry SHA-256 parity with the payload directory.
- ELF class, endianness, machine, flags, NEEDED/SONAME, dynamic imports and `--no-blob` symbol checks for CPL; equivalent checks for Sport Data from its own `verify_sh4_elf.py`.
- `readelf` checks for all five CPL binaries; no new undefined CPL dynamic imports compared with official upstream PR2. New GLIBC-incompatible functions from GCC 13 are not present because this is the official GCC 3.3.5 build.
- Install menu binary: ELF32 little-endian SH4, flags 0x9, NEEDED list and undefined-symbol set as above; all About-page Unicode code points matched against embedded glyphs.
- Real-car functional checks (2026-12-24): the core build was installed on a 2012 F30 320i 1215A and confirmed split-screen + CarPlay + microphone with no music. Afterwards the public `2026.12.24` release package, including the rebuilt branded installer menu and the Chinese/bilingual About page, was installed on the same car and passed. The owner also reports that the previous split-screen display frame/box is gone after this install. The CarPlay and Sport Data runtime files in the ZIP are unchanged from the core build.
- 2026-12-25 unreleased Sport Data v1.1.6 source sync: QNX GCC 3.3.5 SH4 build PASS (all six ELF checks + 49-ID XML validator); host tests PASS after the test-only adaptations above (core, four native split-screen sims, MOIP/GMTP E2E, 40 polling tests, 37-test tools suite). This sync has not been run in a car. The CarPlay runtime is unchanged from 2026.12.24; Sport Data binaries and install scripts changed. See `verification.txt` and `CHANGELOG.md`.
