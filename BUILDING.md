# Building and verification notes

This document describes how the 2026.12.24 integration build was produced. It is a record of the build work, not a one-command SDK distribution. The official QNX compiler and proprietary data are not included in this repository.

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

The vendored tree is `sport-data/` (snapshot from `d82921f2`). The integration's changes are limited to XML ID renumbering and old-toolchain build compatibility; `git diff --no-index <upstream> sport-data` shows the exact edits. Key changes:

- `assets/sdata/SDPlugin.xml` and `include/sdata/sd_core_abi.h`: conflicting IDs shifted by +1000 (hmiState 50→1050, 70→1070; components 60–63→1060–1063, 71→1071, 72→1072, 74→1074, 75→1075; models 560–565→1560–1565). `tools/make_install_usb.py` validates 46 unique IDs with no overlap with the PR2 CarPlay or AAPlugin XML.
- `tools/build.py`: accepts the official `ntosh-gcc-3.3.5.exe`/`ntosh-as.exe`/`ntosh-ld.exe`/`ntosh-strip.exe` path layout and its GCC 3.3.5 libgcc directory; drops flags the 2003 compiler does not understand (`-Wextra`, `-Werror`, `-fno-stack-protector`, `--isa=sh4`, `-nostdinc/-nostdinc++`, `--hash-style=sysv`, `-z text`); retries known old-Cygwin transient failures.
- `tools/verify_sh4_elf.py`: allows the missing `PT_GNU_STACK` note because the official QNX 6.3.0 SP3 ld (2.12.1) does not emit it. Other ELF export/import/SONAME checks stay strict.
- `python tools/build.py --sh4` (with the QNX toolchain path in `QNX_HOST`/`QNX_ROOT`) produced `SDPlugin.so` (16,356 B) and `libsportdata_core.so` (128,976 B). The helper binary was reused from the upstream v1.1.1 release because the repo snapshot did not include `src/plat/qnx_crt1_sh4.S` for its build; the helper source is unchanged.
- Host-side Sport Data unit/E2E tests were not run in the integration environment (no host gcc/clang). Only ELF checks and the packaging validator were run.

## 4. Installer menu (com/instmenu)

- Official `ntosh-gcc-3.3.5.exe` built the new `INSTMENU/instmenu` (101,228 B, `.text` 0x8dc0):
  - compile: `ntosh-gcc-3.3.5.exe -std=gnu99 -m4 -ml -Os -Wall -D_QNX_SOURCE -DIM_VERSION='"2026.12.24"' -Icom/instmenu/src -Icpl/src/plugin -c com/instmenu/src/instmenu.c -o instmenu.o`
  - link with `tools/instmenu-link-stubs` libraries (below), `-m4 -ml -Os`.
- The CIC's proprietary `libgf` and `libproject_qnxapp_collect_srvlayermanager_client` are not available on a PC. `tools/instmenu-link-stubs/gf_stub.c` and `lmgr_stub.c` are **link-only** stubs created by DotRhAM; they are never installed on the CIC. The resulting binary has NEEDED `libgf.so.1`, `libproject_qnxapp_collect_srvlayermanager_client.so`, `libc.so.2`, `FLAGS_1 NOW`, and the same 83 undefined symbol names as the official installer-menu binary.
- The Chinese/bilingual About page uses `com/instmenu/src/instmenu_cn.h`, generated by `python com/instmenu/tools/gen_cn_glyphs.py <path-to-NotoSansCJKsc-Regular.otf>` (Pillow, 22 px, threshold 80). The font itself is not redistributed; OFL text is in `LICENSES/OFL-NotoSansCJK.txt`.
- Verification output for the binary is in [verification.txt](https://github.com/DotRhAM/bmw-cic-cpl-sd-int/blob/main/verification.txt). The text layout is calculated for 1280×480 and measured to fit within 1260 px. The rebuilt menu was subsequently installed on its target CIC as part of the public `2026.12.24` release and passed (owner report, 2026-12-24).

## 5. Assembling a full release payload

The source tree intentionally does not contain MFI, QNX compiler, or H.264 blob content. To reproduce the release payload:

1. Obtain the official upstream `2026.12.19-pr2` full package (with its blobs and installer).
2. Overlay the newly built CPL runtime files from `cpl/tools/build.py` output (`CPL/libcicplay.so`, `CPL/CPPlugin.so`, `CPL/CPPlugin.xml` and any other built files changed by this integration).
3. Add `SDATA/` and `OPTIONAL_HMI_PROFILES/` from the renumbered Sport Data package build, the `CPLSET` configuration listed in the README (including empty `nosvs.on` and `popups.on`), and the combined root `copie_scr.sh` that runs CarPlay then Sport Data in one run.
4. Replace `INSTMENU/instmenu` with the new binary and update notices/OFL/version (`2026.12.24`) using this repository's files.
5. Do **not** include `MFI/` in the public archive. Verify every zip entry and the SHA-256 values in the release manifest before publishing.

The public release is a **no-MFI ZIP**; users with their own lawfully obtained identity add `MFI/certificate.p7b` and `MFI/identity.pk8` themselves.

## 6. Verification summary

- ZIP integrity and per-entry SHA-256 parity with the payload directory.
- ELF class, endianness, machine, flags, NEEDED/SONAME, dynamic imports and `--no-blob` symbol checks for CPL; equivalent checks for Sport Data from its own `verify_sh4_elf.py`.
- `readelf` checks for all five CPL binaries; no new undefined CPL dynamic imports compared with official upstream PR2. New GLIBC-incompatible functions from GCC 13 are not present because this is the official GCC 3.3.5 build.
- Install menu binary: ELF32 little-endian SH4, flags 0x9, NEEDED list and undefined-symbol set as above; all About-page Unicode code points matched against embedded glyphs.
- Real-car functional checks (2026-12-24): the core build was installed on a 2012 F30 320i 1215A and confirmed split-screen + CarPlay + microphone with no music. Afterwards the public `2026.12.24` release package, including the rebuilt branded installer menu and the Chinese/bilingual About page, was installed on the same car and passed. The owner also reports that the previous split-screen display frame/box is gone after this install. The CarPlay and Sport Data runtime files in the ZIP are unchanged from the core build.
