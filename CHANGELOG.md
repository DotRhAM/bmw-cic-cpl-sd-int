# Changelog

This file records changes made by this integration repository. Upstream changes remain documented in upstream READMEs and git history.

## Sport Data 1.1.11 — B1107 Build 11 RU/EN

- Integrated upstream a196d79 and retained the CPL-specific XML ID mapping.
- Added E60 B1107-501-1121A Build 11 split-screen layout and GS19/GSB233 ATF in the right pane.
- Limited the menu to Russian and English, with Russian as the legacy Chinese fallback.
- Set the USB split width to 760. QNX/SH4 ELF checks and offline tests passed. Vehicle testing is pending.

## 2026-12-25 — Sport Data v1.1.6 sync (unreleased, main branch only)

- Synced the vendored `sport-data/` tree from upstream `d82921f2` (v1.1.1) to `9053c7dbff2214cb8393d3161e8ac55fad164925` (v1.1.6, 2026-12-24). Kept this integration's XML ID renumbering and official QNX 6.3.0 SP3 GCC 3.3.5 build compatibility.
- Upstream v1.1.6 includes: Background polling toggle (on by default; settings and polling-loop changes); native split-screen focus handed back to iDrive, restoration on close/reopen, and only the split-screen content menu entry renamed **Sport Data** while the pane heading stays the stock **Trip computer**; further F10/diesel/N62/B1003 and E61 profiles; telemetry stability and pinning fixes. See `sport-data/CHANGELOG.md` and `sport-data/README_ZH.md` for the upstream notes.
- Preserved the integration renumbering (hmiState 1050/1070, component/label/button 1060–1075, models 1560–1566; HINT 566 was renumbered to 1566 to keep the contiguous option-row range used by `publish_model`). Added the new upstream Background polling UI (`<raAction id="581"/>`, `<raDataModel id="598"/>`, `<button id="68" .../>`). Validator passes: 49 unique Sport Data IDs with no overlap against the CarPlay CPPlugin.xml (120 IDs) or AAPlugin.xml (31 IDs). Also enlarged the host test's test-only model text slots from 640 to 2048 so renumbered IDs are stored and `get_model` no longer reads out of bounds.
- Rebuilt `SDPlugin.so` and `libsportdata_core.so` with the official QNX 6.3.0 SP3 GCC 3.3.5; the new upstream `src/plat/qnx_crt1_sh4.S` also lets us build `sdata_helper` from source (no longer reusing the upstream v1.1.1 helper). All six Sport Data ELF profile checks pass.
- Size-gate note: with GCC 3.3.5 at `-O2`, `libsportdata_core.so` measured 139,324 B and exceeded the unchanged upstream verifier's 128 KiB (`131,072` B) `sd_core` budget. Compiling only the `sd_core` translation units with `-Os` brings it to 117,000 B (after the HINT ID correction) and passes the upstream check; no verifier limit was raised for this. The source change is in `sport-data/tools/build.py`.
- Build output (2026-12-25 source build, after the HINT ID correction): `SDPlugin.so` 17,104 B SHA-256 `b3fef2214e0a1db45a4ca750e28a38e98343fea5423f75fab130919fb7ecdf7b`; `libsportdata_core.so` 117,000 B SHA-256 `96d89164bc68f81066ae6ed410a6fe4ba88b36f9411c259137053bfd433902f3`; `sdata_helper` 3,764 B SHA-256 `6b6bb6584f6645f6d520fbe659a830ec0b65027805ed904694e32e4c6573096c`. Sport Data's own install/uninstall zip hashes from this run are recorded in `verification.txt`.
- Validation: QNX GCC 3.3.5 build and all six Sport Data ELF profile checks pass; XML validator passes (49 unique IDs; no overlap with CarPlay's 120 or Android Auto's 31 IDs). Host-side tests pass on Linux after a local glibc `-D_DEFAULT_SOURCE` compile flag (needed for `usleep` with GCC 15): core unit tests, four native split-screen simulations, MOIP 1.2/GMTP E2E, 40 polling tests and the 37-test Python tools suite. We had to enlarge a test-only 640-slot model array to 2048 for the renumbered IDs and adapt the PT_GNU_STACK negative test to the official-QNX ld exception. Details are in `verification.txt`.
- Upstream `RightFocus Test3` passed in a car, but this combined integration is not yet re-tested in a car. This sync was not published as a GitHub Release and has no tag; the latest published Release remains `2026.12.24`.
- READMEs updated for the v1.1.6 features, the split-screen heading behavior, the source status and generic latest-release download wording.
- Local unreleased package: `bmw-cic-cpl-sd-int-2026.12.25-unreleased.zip` (no MFI), with `VERSION` 2026.12.25 and the installer menu rebuilt from the same source with only its version digit changed (101,228 B, SHA-256 `73e4363c7b7a32e59b54dd5f66ffedce35e57fec0280300d407fe235629c81e5`). The archive SHA-256 is recorded in the separate `SHA256SUMS.txt` beside it; no GitHub Release or tag was created.

## 2026.12.24 — first public snapshot

### CarPlay

- Baseline: `wdijahah/bmw-cic-mmi` milestone `1e3ddab` (includes merged Simplified Chinese UI PR #126 and the upstream language/logging changes present at that commit).
- Added PR #161 split-screen support and the reviewer fixes: reset `view_was` on AirPlay reconnect; perform split-screen object lookup only when `CPLSET/popups.on` exists.
- Manually ported PR #166 page-410 retry to the milestone baseline: 20 attempts, 1 s apart, until `visible > 0` or `focus gained > 0`.
- Combined flow: when selecting Install/Update CarPlay, run CarPlay update first, then run the renumbered Sport Data installer, with segmented progress 0–50 / 50–100 and one reboot.
- Included empty `CPLSET/nosvs.on` to address the `voice: 0x31 refused` microphone failure when no music is playing; 2026-12-24 real-car validation: microphone works with music stopped.
- Added `CPLSET/popups.on`, split-screen button mappings and `split_width=840`; Auto-open left enabled (no `autostart.off`).

### Sport Data

- Vendored snapshot of `wangshihao0726-lang/bmw-cic-sport-data` at `d82921f2` under `sport-data/`.
- Renumbered 16 conflicting XML IDs by +1000 so they do not overlap the PR2 CarPlay plugin or AAPlugin XML; ID validator PASS (46 unique IDs).
- Rebuilt `SDPlugin.so` and `libsportdata_core.so` using official QNX 6.3.0 SP3 GCC 3.3.5 with old-toolchain compatibility adjustments in `sport-data/tools/build.py`; ELF checks passed. Telemetry behavior unchanged.
- Packaging uses the original v1.1.1 `sdata_helper` binary; the source snapshot did not include the platform CRT source needed to rebuild it.

### Installer menu and branding

- Title changed to **BMW CIC CPL + SD INT**.
- Main screen now includes `by DotRhAM`, repository URL and `CarPlay + Sport Data - FREE AND OPEN SOURCE - NON-COMMERCIAL ONLY`.
- New **About this project** page: Chinese-led bilingual credits, repository URL, non-commercial/free notice, component license summary, disclaimer and backup warning. Glyphs are generated from Noto Sans CJK SC Regular 22 px under SIL OFL 1.1; the original 5x7 font still draws all other screens.
- Installer logic/controller handling unchanged. Rebuilt with the official toolchain. After packaging, the public `2026.12.24` release with this menu was installed on the car on 2026-12-24 and passed, including the Chinese/bilingual About page. The owner reports the previous split-screen display frame/box is gone after this install. The runtime files in the public ZIP are unchanged from the earlier core-build test.
- Docs/status note (2026-12-24): the installable ZIP remains SHA-256 `a30ad2fae90581f6e1652d92454de12a5a3c7cee95e768b410654e1c46254ff1`; only repository docs and the separate verification/checksum release assets were refreshed after the second real-car test.

### Docs and licensing

- Added English and Simplified Chinese READMEs, `BUILDING.md`, `LICENSE.md` and per-component license copies under `LICENSES/`.
- Added the MITNC-NC-1.0 copy for DotRhAM's standalone original contributions. Upstream GPL-3.0, PolyForm Noncommercial and third-party licenses remain in force for their own files.
- No MFI identity, vehicle logs or FS0 image are included in the repository or public release ZIP.

### Build outputs (public release asset)

- `bmw-cic-cpl-sd-int-2026.12.24.zip` — no-MFI install payload; see `SHA256SUMS.txt` in the release.
- `BMW-CIC-SportData-Uninstall-renumbered.zip` — optional Sport Data-only uninstaller.
