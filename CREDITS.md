# Credits and contributions / 署名与贡献

**Author of this integration build: DotRhAM.** Do not confuse the integration's authorship with the upstream authors' copyrights; all upstream notices are retained.

DotRhAM's work in this repository:

- Simplified Chinese UI for the CarPlay plugin (upstream PR #126, merged); initial translation basis from NiuB66's draft in issue #86 and reviewed against the milestone strings.
- Page-410 retry after display-on (upstream PR #166); manually ported onto the milestone baseline for this integration.
- Integrated as4's split-screen work (upstream PR #161), including the reviewer-suggested `view_was` reset and `popups.on` lookup guard.
- Sport Data compatibility for the PR2 CarPlay plugin: renumbered the 16 conflicting XML IDs by +1000 and rebuilt both SH-4 libraries with the official GCC 3.3.5 toolchain workarounds; synced upstream Sport Data v1.1.6 and preserved the renumbering for its new Background polling UI.
- One-pass combined installer launcher (CarPlay then Sport Data), built the reproducible release bundle, added `nosvs.on` to address the `0x31 refused` microphone failure, and documented real-car validation.
- Rebranded installer menu: title/byline/repo/free-noncommercial footer, Chinese/bilingual About page, Noto Sans CJK bitmap glyphs, and its OFL notice.
- Repository packaging, license map and build/verification documentation.

Upstream work without which this would not exist:

- [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) and its contributors — CarPlay plugin, installer, build scripts and upstream fixes; baseline milestone `1e3ddab` and official `2026.12.19-pr2` package.
- [as4](https://github.com/as4/bmw-cic-mmi) — PR #161 split-screen implementation and car photo/demo; review feedback incorporated.
- [wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) and BMW CIC Sport Data Contributors — Sport Data plugin/core, HMI profiles, telemetry and documentation (snapshot `9053c7db`, v1.1.6).
- [josemalm32](https://github.com/josemalm32), jmalm and scrypt_tokens — install menu code and AAPlugin foundations; see `com/instmenu/NOTICE.md`.
- All third-party library authors and maintainers listed in [NOTICE](NOTICE).

None of the upstream authors endorse this integration build. Bugs in the integration should be reported to this repository, not to upstream, unless the same issue is reproducible with their unmodified release.

---

**本整合的作者：DotRhAM。** 整合作者署名不改变上游作者的版权；所有上游 notice 都原样保留。

DotRhAM 在本仓库的贡献：

- CarPlay 插件简体中文界面（上游 PR #126，已合并）；初版译文以 issue #86 中 NiuB66 的草稿为基础，再按 milestone 文案校对。
- 显示完成后的 page 410 重试（上游 PR #166），为整合手工移植到 milestone 基线。
- 集成 as4 的分屏工作（上游 PR #161），并加入 reviewer 指出的 `view_was` 重置和 `popups.on` 查找保护。
- 解决 Sport Data 与 PR2 CarPlay 插件的兼容：16 个冲突 XML ID 统一 +1000，并用官方 GCC 3.3.5 工具链兼容修改重编两个 SH-4 库；同步上游 Sport Data v1.1.6，并为新增的 Background polling 界面保留重编号。
- 一次安装 CarPlay + Sport Data 的合并 launcher、可复现发布包；针对 `0x31 refused` 麦克风问题把 `nosvs.on` 纳入包；记录实车验证。
- 安装菜单改名：标题/署名/仓库/免费开源非商业页脚、中英双语 About 页面、Noto Sans CJK 位图及 OFL 声明。
- 仓库整理、许可证对应表、构建与验证文档。

没有这些上游工作就没有本整合：

- [wdijahah/bmw-cic-mmi](https://github.com/wdijahah/bmw-cic-mmi) 及贡献者 — CarPlay 插件、安装器、构建脚本和上游修复；基线 milestone `1e3ddab`，上游官方 `2026.12.19-pr2` 包。
- [as4](https://github.com/as4/bmw-cic-mmi) — PR #161 分屏实现和实车图片/演示；采纳了 review 意见。
- [wangshihao0726-lang/bmw-cic-sport-data](https://github.com/wangshihao0726-lang/bmw-cic-sport-data) 与 BMW CIC Sport Data Contributors — Sport Data 插件与 core、HMI profile、遥测和文档（快照 `9053c7db`，v1.1.6）。
- [josemalm32](https://github.com/josemalm32)、jmalm、scrypt_tokens — 安装菜单代码和 AAPlugin 基础；详见 `com/instmenu/NOTICE.md`。
- 所有列在 [NOTICE](NOTICE) 里的第三方库作者和维护者。

上游作者没有为本整合背书。整合引入的问题请报告到本仓库；只有上游未修改 release 也能复现的问题才属于上游。
