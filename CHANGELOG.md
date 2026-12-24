# Changelog

This file records changes made by this integration repository. Upstream changes remain documented in upstream READMEs and git history.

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
- Installer logic/controller handling unchanged. Rebuilt with the official toolchain; not yet tested on a car. The 2026-12-24 car test occurred on the core build before this menu rebrand; the runtime files in the public ZIP are unchanged from that build.

### Docs and licensing

- Added English and Simplified Chinese READMEs, `BUILDING.md`, `LICENSE.md` and per-component license copies under `LICENSES/`.
- Added the MITNC-NC-1.0 copy for DotRhAM's standalone original contributions. Upstream GPL-3.0, PolyForm Noncommercial and third-party licenses remain in force for their own files.
- No MFI identity, vehicle logs or FS0 image are included in the repository or public release ZIP.

### Build outputs (public release asset)

- `bmw-cic-cpl-sd-int-2026.12.24.zip` — no-MFI install payload; see `SHA256SUMS.txt` in the release.
- `BMW-CIC-SportData-Uninstall-renumbered.zip` — optional Sport Data-only uninstaller.
