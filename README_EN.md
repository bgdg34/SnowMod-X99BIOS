<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/snowmod-logo-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/snowmod-logo-light.png">
    <img alt="SnowMod - X99BIOS" src="assets/brand/snowmod-logo-light.png" width="260">
  </picture>

  <h1>Snow X99 Custom BIOS (SnowMod-X99BIOS)</h1>

  <p>🌐 <strong>Chinese–English Reference & Annotation UI</strong> · ⚡ <strong>Dynamic All-Core Turbo &amp; IA/CLR/SA 3-Rail Undervolt</strong> · 🔓 <strong>Hidden Menus Unlocked</strong> · 🚀 <strong>Native ReBAR Out-of-the-Box</strong> · 🛠️ <strong>One-Click Flash Kits</strong></p>

  <p>
    <strong>Series</strong>: <strong>Snow X99</strong> ｜ <strong>GitHub</strong>: <a href="https://github.com/snow930/SnowMod-X99BIOS">snow930/SnowMod-X99BIOS</a> ｜ <strong>Portal</strong>: <a href="https://snow930.github.io/">snow930.github.io</a> (<a href="https://snow930.github.io/boards/">Boards</a> · <a href="https://snow930.github.io/guides/">Guides</a> · <a href="https://snow930.github.io/changelog/">Changelog</a>) ｜ <strong>QQ Group</strong>: <code>1137521727</code><br>
    Changelog: <a href="CHANGELOG_EN.md">CHANGELOG_EN.md</a> ｜ 中文说明: <a href="README.md">README.md</a>
  </p>

  <p>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases/latest"><img src="https://img.shields.io/github/v/release/snow930/SnowMod-X99BIOS?style=flat-square&label=release" alt="Latest Release"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/releases"><img src="https://img.shields.io/github/downloads/snow930/SnowMod-X99BIOS/total?style=flat-square&label=downloads" alt="Downloads"></a>
    <a href="https://github.com/snow930/SnowMod-X99BIOS/commits/main"><img src="https://img.shields.io/github/last-commit/snow930/SnowMod-X99BIOS?style=flat-square&label=last%20commit" alt="Last Commit"></a>
    <a href="https://snow930.github.io/community/#untested-boards-title"><img src="https://img.shields.io/badge/✅%20Verify%20%26%20Feedback-Check--in%20Wall-2EA043?style=flat-square" alt="Community Check-in"></a>
    <a href="docs/SUPPORT.md"><img src="https://img.shields.io/badge/❤️%20Support-Afdian%20%2B%20WeChat-EA4AAA?style=flat-square" alt="Support Project"></a>
  </p>
</div>

**Snow X99** (`SnowMod-X99BIOS`) is a deeply customized open-source BIOS series for Intel LGA2011-3 (X99) motherboards. Built on top of stock or localized vendor BIOS bases, it **eliminates manual external EFI turbo-unlock patching**, allowing you to tune CPU core/ring voltage offsets and overclocking/memory parameters directly in the BIOS Setup UI with one-click flash kits.

---

### ✨ Key Features

* 🌐 **Player-Focused Chinese–English Reference & Annotation UI**: concise professional Chinese in the left pane; the right pane pins `[Original English Name]` on the first line with `[本固件]` practical notes. Newer and flagship builds (AD3, 2D3, DD31, JGINYUE, KOENAO, etc.) embed a SimSun 16px bitmap font with zero missing glyphs.
* ⚡ **Dynamic Turbo Unlock + 3-Rail IA/CLR/SA Undervolt + S3 Resume Persistence (`v5.1`)**: All **69 boards** (including the 7 previously Classic-primary community-verified boards `X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, and `X99-QD4`, with redundant `*_V5` variants removed) are now unified on **`SnowMod v5.1`** (`A134C001` v5.1 + 32-bit XIP `A134S3Pei` S3 resume restorer in `FV[2]` + unified 3-site `PpmInitialize` patch, except `X99-QD4`, `X99D4M4`, and `X99M-DM3 V3.2` which retain stock `PpmInitialize` for hardware compatibility; dual-socket companions `F8dp12MpAll` / `F8dpMpAll` / `F8dv2MpAll` / `T8d24MpAll` / `Jy8d4MpAll` / `Dd41MpAll` / `Dd31MpAll` / `J8d3MpAll` / `Js8d3MpAll` also mirror Socket-1 PCU CSR `Tau`), enabling direct BIOS-level **IA (Core)**, **CLR (Ring/Cache)**, and **Uncore (SA)** `[-]` negative voltage offsets (`5–110 mV`), IFR PL1/PL2 (default **`Auto`** matching stock behavior, running at CPU factory fused TDP `1.0x / 1.2x` from `MSR 0x614`, with `300W / 350W` clamp when manually set), **PL1 `Tau` time window (`1–56 s`)**, and direct **`SVID Support`** control, with `ACPI Sleep State = S3` enabled out-of-the-box on S3-capable boards. See [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md) for the full 69-board convergence matrix.
* 🔓 **Hidden OC & Memory Menus Unlocked**: Exposes `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`, with PCIe ASPM/L1 and memory stability defaults tuned on supported boards.
* 🚀 **Native ReBAR First**: Most builds keep or transplant the native `PciBus` engine linked to `Above 4G Decoding` (no `ReBarState.exe` needed, survives CMOS clear); legacy bases (`X99-TF V3.0` initial build, `X99-PF7`) use `ReBarDxe + ReBarState.exe`.
* 🛠️ **Microcode Cleanup & One-Click Flash Kits**: Newer builds clean redundant Haswell-EP (`0x306F2`) microcode and update the FIT table (preserving Broadwell-EP V4 microcode). Every board directory bundles both 16MB `.ROM` and 8MB `*_8M.bin` images, FPT tools, `*_BIOS_ONLY.bat` / `*_FULL.bat`, `WIN11_MCUPDATE_TOGGLE.bat`, and a `bak/` folder with the stock/base image.

---

### 📢 Recent Updates

* **2026-12-16 (Batch Added 3 Motherboards: Issues #42 / #55 / #57)**: Added [HUANANZHI X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README_EN.md) (Issue #42, `$FID = HN368206`, `2026-09-11` DDR3, non-C612 `ME 9.1.40.1000` family, `NCT6796D`, **includes both bilingual `T8V70ZH*` and pure-English `T8V70EN*` companion builds**), [JGINYUE X99-8D4/2.5G Dual-Socket V1.41](Jingyue-X99-8D4-2.5G-V1.41/README_EN.md) (Issue #55, `$FID = J9984402`, `2024-09-19` DDR4 8-slot dual-socket, C612 `SPS`, `Jy8d4MpAll` dual-socket sync, cleanly rebuilt from official "mass-production BIOS", stock `Setup` lacks S3), and [JUXIESHI MACHINIST X99-V9S](Juxieshi-X99-V9S/README_EN.md) (Issue #57, `$FID = G796K010`, `2025-09-05` DDR4, non-C612 `ME 9.1.40.1000` family, S3 preserved); all 3 include stock native `PciBus` ReBAR (no `ReBarState.exe`), `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei`, hidden menu unlocks, 4-way default sync, `SimSun 16px` 0-missing-glyph bilingual UI (`T8V70EN*` retains stock pure-English UI & font), and `_DEF` stock-defaults variants, bringing the repository to **11 brands / 69 boards**.
* **2026-12-15 (2 Dual-Socket C612 Motherboards Adapted)**: Added [HUANANZHI X99-F8D PLUS V1.2 Dual-Socket](Huananzhi-X99-F8D-PLUS-V1.2/README_EN.md) (`$FID = X9F8P003`, `2022-12-10` DDR4, C612 `SPS 3.1.3.72`, dual Realtek GbE, `F8dp12MpAll`) and [HUANANZHI X99-T8D V2.4 Dual-Socket](Huananzhi-X99-T8D-V2.4/README_EN.md) (`$FID = X9T8D003`, `2022-07-12` DDR3, C612 `SPS 3.1.3.72`, expanded `Platform` `.rsrc` slack for `Form 0x0081`, S3 enabled on Sweet-Spot, `T8d24MpAll`); both port `X99-F8D V2.0`'s native `PciBus` ReBAR (`Setup=0x7D`, direct single-toggle binding via `Above 4G`, no `ReBarState.exe`), `A134C001 v5.1` + `*MpAll` dual-socket sync + 3-site `PpmInitialize` patch + `A134S3Pei`, `0x306F2` cleanup preserving `FIT`/`MPDT` & WOL, `921`-glyph `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` variants, bringing the repository to **11 brands / 66 boards**.
* **2026-12-15 (4 Additional Native-ReBAR Single-Socket Boards via Ported `PciBus`)**: Added [HSGM X99-S680](HSGM-X99-S680/README_EN.md) (`$FID = FLX99011`, DDR3), [KOENAO ZX-X99D3T V1.01](Koenao-ZX-X99D3T-V1.01/README_EN.md) (`$FID = X993T001`, DDR3, no stock S3), [KOENAO ZX-X99D3 V1.2](Koenao-ZX-X99D3-V1.2/README_EN.md) (`$FID = KLX99109`, 8MB pure BIOS Region, expanded `Platform` `.rsrc` slack for `Form 0x0081`), and [HUANANZHI X99-TF V1.0](Huananzhi-X99-TF-V1.0/README_EN.md) (`$FID = G3X99016`, `tfjix30.bin`, stripped `XFMod` & repaired broken 2021 `FIT`); all 4 feature relocated native ReBAR `PciBus` ported from `X99-TF V3R` (no `ReBarState.exe`), `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei`, dirty NVRAM cleanup (first 3), Koenao `800×600` alignment, hidden OC/memory menu unlocks, `SimSun 16px` 0-missing-glyph Chinese–English UI, and `_DEF` variants, bringing the repository to **11 brands / 64 boards**.
* **2026-12-15 (6 New Native-ReBAR Single-Socket Boards Adapted)**: Added [JGINYUE X99M-PLUS D3 V5.1](Jingyue-X99M-PLUS-D3-V5.1/README_EN.md) (`$FID = X9MP2014`, independent DDR3 package without stock S3), [ANGXUN X99-DS4 V1.6](Angxun-X99-DS4-V1.6/README_EN.md) (`X9DS4006`), [ANGXUN X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README_EN.md) (`X9DS3009`, clean S3 baseline), [JGINYUE X99M-PLUS V1.0](Jingyue-X99M-PLUS-V1.0/README_EN.md) (`X9MPS002`, C612), [MACHINIST X99-K9-D3 V1.0](Juxieshi-X99-K9-D3/README_EN.md) (`X9XK9007`, C612), and [HUANANZHI X99-4MT PLUS V1.0](Huananzhi-X99-4MT-PLUS-V1.0/README_EN.md) (`X94TP001`, C612); all include `0x306F2` microcode cleanup with `MPDT`/`FIT` preserved, `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei` (on the 5 S3-capable boards), stock native `PciBus` ReBAR, hidden OC/memory menu unlocks, 4-store Sweet-Spot & `_DEF` sync, and SimSun 16px Chinese–English UI with 0 missing glyphs, expanding the repository to **11 brands / 60 boards**.
* **2026-12-15 (Community Check-in: HUANANZHI X99-BD3)**: Promoted [HUANANZHI X99-BD3](Huananzhi-X99-BD3/README_EN.md) to `✅ Community-tested` (GitHub user [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) check-in: `2666v3` + DDR3 1600 16GB×4 + GTX 1080, Windows 10 Pro UEFI, Sweet-Spot Default booted, all-core 3.5 GHz, IA/CLR/SA -70/-20/0 mV; GPU-Z Resizable BAR not enabled, GTX 1080 does not support ReBAR); verification status only — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-15 (New Board Support: HUANANZHI X99-AD4 V2.3)**: Added [HUANANZHI X99-AD4 V2.3](Huananzhi-X99-AD4-V2.3/README_EN.md) (`$FID = X9AD4010`, `2023-11-21`, genuine C612 server PCH `SPS 3.1.3.72` / DDR4 / `NCT5532D`, `0x306F2` removed with trailing-locked `MPDT` + `A134C001` v5.1 + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch + stock native `PciBus` ReBAR + zero-shift in-place `PAD` `FV_MAIN` packing + `SimSun 16px` 927-glyph zero-missing localization + `_DEF` companion), expanding the repository to **11 brands / 54 boards**.
* **2026-12-15 (Community Check-in: JGINYUE X99-8D3/2.5G & HUANANZHI X99-TF V6.0 + 7 Detail-Line Status Fixes)**: Promoted [JGINYUE X99-8D3/2.5G](Jingyue-X99-8D3-2.5G/README_EN.md) and [HUANANZHI X99-TF V6.0](Huananzhi-X99-TF-V6.0/README_EN.md) to `✅ Community-tested`; also fixed residual `⚠️ untested on real hardware` text in detail download lines of 7 community-tested boards (no BIOS image changes).
* **2026-12-15 (Community Check-in: KINGBOX X99 Ultra D3 & MACHINIST F-X9D-D4)**: Promoted [KINGBOX X99Ultra-D3](Kingbox-X99-Ultra-D3/README_EN.md) and [MACHINIST F-X9D-D4](Juxieshi-F-X9D-D4/README_EN.md) to `✅ Community-tested`; verification status only — no BIOS image changes, existing users do not need to re-flash.
* **2026-12-15 (`TFZH_V3R` `$SPF` Offset Fix & `X99-TF V1.1` Subproject Retired)**: Fixed the `$SPF` (`FE612B72`) `Setup` (`899407D7`) IFR `+5`-byte offset mismatch on [HUANANZHI X99-TF V3.0 (V3R)](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md) (`TFZH_V3R` / `TFZH_V3R_DEF`), restoring `Advanced → NCT5532D Super IO Configuration → Restore AC Power Loss` and all 313 affected controls (324/324 verified aligned); also retired the separate `Huananzhi-X99-TF-V1.1` subproject after real-hardware verification confirmed `X99-TF V1.1` works normally with `V3R` (repository total adjusted to **11 brands / 53 boards**).
* **2026-12-14 (JINGSHA `X99-D8I+ / X99-D8I` `v5.3` POST `79` Fix & 3-Board `MPDT` Tail Fix)**: Rebuilt [JINGSHA X99-D8I+ / X99-D8I](Jingsha-X99-D8I-PLUS/README_EN.md) (`$FID = X99-D007`) on stock base with **zero-compaction `FV[2]` in-place `PAD (0xF0)` slots**, preserved `MPDT` strictly at microcode FFS tail `0xeaa260`, and synced `AMITSE` `DataDirectory[2].Size`, resolving the legacy POST `79` hang and verifying full native `PciBus` ReBAR + `A134C001 v5.1` on real hardware (promoted to `✅ Community-tested`); also restored `MPDT` tail alignment on the remaining 3 affected untested boards ([ANGXUN X99-P8D3](Angxun-X99-P8D3/README_EN.md), [HUANANZHI X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README_EN.md), [KOENAO X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README_EN.md)), bringing all 54 boards to 0 `MPDT` anomalies.
* **2026-12-14 (Community Check-in & Microcode Toggle Script Title Fixes)**: Promoted [HUANANZHI X99-F8D PLUS V1.3 Dual-Socket](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) (GitHub user [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453) confirmed dual-socket boot, 38x all-core turbo unlock, native ReBAR, and normal thermals; ~30x under full load at default `PL Auto` is normal fused-TDP power-limit behavior) and [KINGBOX X99 Ultra D4](Kingbox-X99-Ultra-D4/README_EN.md) (Bilibili commenter `蓝雨地` confirmed working without issues) to `✅ Community-tested`; also fixed copy-pasted `WIN11_MCUPDATE_TOGGLE.bat` title/banner text on `F8D PLUS V1.3` and 14 other boards (no BIOS binary changes — existing users do not need to re-flash).
* **2026-12-14 (4 New Boards Adapted)**: Added [HUANANZHI X99-TF V1.1](Huananzhi-X99-TF-V1.1/README_EN.md) (`$FID=GHX99014`, `2020-05-25`, ME `9.1.37.1002`, transplanted native ReBAR + S3 resume), [HUANANZHI X99-8M-T V1.3](Huananzhi-X99-8M-T-V1.3/README_EN.md) (`$FID=X98MT005`, `2022-12-01` DDR3, `NCT5532D + ALC897`, transplanted native ReBAR + `Form 0x0081`), [KOENAO ZX-X99D3 V1.5](Koenao-ZX-X99D3-V1.5/README_EN.md) (`$FID=KLX99117`, 8MB pure BIOS Region, stock native ReBAR, 1,606 dirty NVARs cleaned, `800×600` alignment + `Form 0x0081`), and [aigo X99L D3 V1.0](Aigo-X99L-D3/README_EN.md) (`$FID=AGX99111`, DDR3, 494 dirty NVARs cleaned, transplanted native ReBAR + `Form 0x0081`). All 4 ship with `SnowMod v5.1` (`A134C001` v5-C + `A134S3Pei` + 3-site `PpmInitialize` patch), `0x306F2` microcode cleanup, SimSun 16px Chinese–English UI (0 missing glyphs), and `_DEF` variants, bringing the repository to **11 brands / 54 boards**.
* **2026-12-14 (New Board Adapted: YINGJIE ZX-X99D3M V2.1 / Issue #24)**: Added full `SnowMod v5.1` build for [YINGJIE ZX-X99D3M V2.1](Yingjie-ZX-X99D3M-V2.1/README_EN.md) (`$FID=9D3MR202`, `2026-01-29`, 8-series ME `9.1.37.1002` / quad-channel DDR3; wiped 186 dirty NVARs + `0x306F2` removed with `FIT`/`MPDT` preserved + `A134C001` v5-C + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch + stock native `PciBus` ReBAR + `Form 0x0081` & `$SPF` sync + SimSun 16px Chinese–English UI with 0 missing glyphs + `_DEF` variant), expanding the repository to **11 brands / 50 boards**.
* **2026-12-14 (New Board Adapted: HSGM X99-YF3)**: Added full `SnowMod v5.1` build for [HSGM X99-YF3](HSGM-X99-YF3/README_EN.md) (`$FID=G3X99911`, `2021-06-28`, `A134C001` v5.1 + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch + homologous native `PciBus` ReBAR + `Form 0x0081` & `$SPF` sync + SimSun 16px Chinese–English UI with 0 missing glyphs + `_DEF` variant), bringing the repository to **49 boards**.
* **2026-12-14 (3 New Boards Adapted: X99-F8D PLUS V1.3, X99-XD4 V2.0, X99 TITANIUM D4 V1.21)**: Added full `SnowMod v5.1` builds (Chinese–English UI with SimSun 16px, 0 missing glyphs, `A134C001` v5.1 + `A134S3Pei`, 3-site `PpmInitialize` patch, `0x306F2` microcode cleanup with E5 v4 & FIT preserved, stock native ReBAR, hidden menu unlocks, 4-way Sweet-Spot & `_DEF` variants, and one-click flash kits with `FM25W128` support) for [HUANANZHI X99-F8D PLUS V1.3 Dual-Socket](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) (`$FID=X9F8P009`, with `F8dpMpAll` dual-socket companion), [ANGXUN X99-XD4 V2.0](Angxun-X99-XD4/README_EN.md) (`$FID=X9XD4001`), and [JGINYUE X99 TITANIUM D4 ATX V1.21](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md) (`$FID=X99H8816`), bringing the repository to **48 boards**.
* **2026-12-13 (Community Check-ins & `FM25W128` Added to `fparts.txt`)**: Based on community feedback from Bilibili video [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC), promoted 7 boards to `✅ Community-tested`: [JGINYUE X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README_EN.md) (肆肆幺零), [JGINYUE X99M-PLUS D3 V3.1 / V4.0](Jingyue-X99M-PLUS-D3-V4.0/README_EN.md) (Destroy毁海 / 本心依旧在), [HUANANZHI X99-T8 GAMING V6.0](Huananzhi-X99-T8-V6.0/README_EN.md) (z栎樗z), [KOENAO X99-D3M4](Koenao-X99-D3M4/README_EN.md) (米咻丶 / 新时代的废弃物 / 起笔就很愁), [KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README_EN.md) (大西瓜没你甜), [KOENAO X99D4M4](Koenao-X99D4M4/README_EN.md) (激棍浩克), and [KOENAO X99-EV3](Koenao-X99-EV3/README_EN.md) (梅麗阿泰斯); also logged additional successful flash reports for [ANGXUN X99-XD3](Angxun-X99-XD3/README_EN.md) (魔力小鱼人 / 我的一切呢 / 柳橙飞), [JGINYUE X99-TI D3 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md) (评论不存在ljbz), and [HUANANZHI X99-AD3](Huananzhi-X99-AD3/README_EN.md) (修理锅的钢), and synced `FM25W128` (`0xA12818`) and extra 16MB SPI flash chip definitions into all 13 `fparts.txt` files that previously lacked them to resolve FPT Error 103.
* **2026-12-12 (Full 45-Board `v5.1` Release)**: Unified all **45 boards** (including the 7 previously Classic-primary verified boards, removing redundant `*_V5` variants) and `_DEF` builds onto **`SnowMod v5.1`** (`12/12/2026`): changed default `PL1 / PL2` to **`Auto`** matching stock behavior (running at CPU factory fused TDP `1.0x / 1.2x` via `MSR 0x614`, with `300W / 350W` clamp when manually overridden; Socket-1 PCU CSR `Tau` mirrored on dual-socket `X99MpAll`), fixed `PL1 Tau` (`1–56 s`) and direct `SVID` control, injected XIP 32-bit `A134S3Pei` into `FV[2]` for S3 resume persistence (enabling `ACPI Sleep State = S3` on S3-capable sweetspot builds), and added VRM thermal/power safety warnings.
* **2026-12-11 (Convergence & Fixes)**: Rebuilt all **38 `v5` primary images**, `_DEF` variants, and **7 optional `*_V5` builds** with `A134C001` v5-C (`MSR 0x620` Dynamic Uncore fix), unified 3-site `PpmInitialize` patches + PE CheckSum, and active NVRAM sync across all **45 boards** (`v5` users are advised to re-flash the 8MB BIOS region when convenient; the 7 verified Classic builds need no re-flash if stable).
* **2026-12-11 (New Boards & Diagnostics)**: Added [HUANANZHI X99-F8D V2.0 Dual-Socket](Huananzhi-X99-F8D-V2.0/README_EN.md) and [KOENAO ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README_EN.md), added Windows runtime diagnostic script [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat), and published the E5 fused TDP / dynamic uncore deep dive.
* **2026-12-10**: Added [KOENAO ZX-X99D3 V2.0 (`X99D3201`)](Koenao-ZX-X99D3-V2.0-X99D3201/README_EN.md), [KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README_EN.md), and [Angxun X99-A3 V1.2](Angxun-X99-A3-V1.2/README_EN.md).
* **2026-12-09**: Added [KOENAO X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README_EN.md) and marked [HUANANZHI X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README_EN.md) as `✅ Community-tested`.
* **2026-12-07 – 12-08**: Added `_DEF` stock-defaults variants (CSM Enabled for non-GOP legacy GPUs) across all boards, added 13 new boards, and upgraded `X99-TF V3R` and others to `SnowMod v5`.

> 👉 [View Full Changelog (CHANGELOG_EN.md)](CHANGELOG_EN.md) ｜ [Portal Changelog ↗](https://snow930.github.io/changelog/) ｜ [Convergence Audit Matrix](docs/CONVERGENCE_MATRIX.md)

---

### 🚀 Complete 4-Step Setup Workflow

1. **[Step 1 | Flash BIOS & Clear CMOS](#step-1-flash)**: Verify your board revision & `$FID` below (**HUANANZHI X99-TF V1/V2/V3 must NEVER cross-flash with V6.0**), download `*-flash-kit.zip`, and run **`*_BIOS_ONLY.bat` as Administrator** (`[1]` Sweet-Spot for modern UEFI GPUs, or `[2]` `_DEF` for non-GOP/legacy/MBR setups), then clear CMOS or load Optimized Defaults.
2. **[Step 2 | BIOS Undervolt, Power Limits & SVID](#step-2-bios-tuning)**: Enter **`Intel 平台设置`** (`[IntelRCSetup]`) to set IA/CLR/SA negative offsets (**verify Prefix is `[-]`**), and optionally raise `PL1/PL2`, `Long Dur Time Window`, or disable `SVID` per your VRM capability (note: stock `v5.1` disables power spoofing by default, so initial FPU clocks run lower than community S3-mod packs — see details below).
3. **[Step 3 | Windows Microcode Bypass (E5 v3 Required)](#step-3-windows-microcode)**: Run **`WIN11_MCUPDATE_TOGGLE.bat` as Administrator**, press `Y` to enable the Microsoft-signed bypass, and reboot (**NEVER manually delete the DLL**; skip for E5 v4).
4. **[Step 4 | Verify & Stress-Test (Full Load + Idle)](#step-4-stress-test)**: Confirm microcode bypass, all-core turbo, undervolt, and ReBAR via `SNOWMOD_DIAG.bat` / HWiNFO / GPU-Z, then validate stability under **Cinebench / AIDA64 FPU load AND daily idle/transient/S3 sleep switching**.

> ✅ **Player Verification & Feedback**: Flashed successfully or hit an issue? Share your hardware setup, boot status, and test results to help upgrade `⚠️ Untested` boards to `✅ Community-tested`!
> - **No-Login Check-in (Recommended for Beginners)**: Run the bundled [`SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat) in Windows (read-only anonymized hardware/microcode/ReBAR/`*Dig` telemetry, auto-copied to clipboard), then click **Check-in** in the table below to paste into the board's login-free check-in section on the portal, or browse the [Untested Board Check-in Wall](https://snow930.github.io/community/#untested-boards-title)
> - **GitHub Discussions (Upload `.zip` Backups & Logs)**: [Submit a Check-in Post ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E5%AE%9E%E6%B5%8B%E6%89%93%E5%8D%A1-board-check-in&title=%5BX99+Check-in%5D+Motherboard+Brand+%26+Model+%28%24FID%29&body=%23%23+Board+%26+Firmware%0A-+Motherboard%3A%0A-+FID%3A%0A-+Firmware+page%3A+https%3A%2F%2Fsnow930.github.io%2Fboards%2F%0A%0A%23%23+Hardware+Setup%0A-+CPU%3A%0A-+RAM%3A+Brand+%2F+Model+%2F+Capacity+%2F+Speed+%2F+Slots%0A-+GPU%3A%0A-+PSU+%26+Cooling%3A%0A%0A%23%23+Verification+Results%0A-+Flash+method+%26+stock+BIOS+backup+status%3A%0A-+Boot+%2F+POST+result%3A%0A-+All-core+turbo+%2F+undervolt+%2F+ReBAR+verification%3A%0A-+Stability+tests+%26+benchmarks%3A%0A-+Issues+%26+logs%3A+package+BIOS+backup%2C+configs%2C+or+logs+as+.zip+and+drag-and-drop+to+upload)
> - **Request New Board Support (attach stock BIOS)**: [Submit Stock BIOS Request ↗](https://github.com/snow930/SnowMod-X99BIOS/discussions/new?category=%E9%80%82%E9%85%8D%E9%9C%80%E6%B1%82-board-requests&title=%5B%E6%B1%82%E9%80%82%E9%85%8D%5D+%E4%B8%BB%E6%9D%BF%E5%93%81%E7%89%8C%E4%B8%8E%E5%9E%8B%E5%8F%B7+%28%24FID%29&body=%23%23+Board+Information%0A-+Brand+%26+Model%3A%0A-+FID+%28if+known%29%3A%0A-+PCB+revision+%26+markings+%28please+attach+clear+photos%29%3A%0A-+CPU+%2F+RAM+%2F+GPU+setup%3A%0A%0A%23%23+Stock+BIOS%0A-+Stock+BIOS+version+%26+download+URL%3A%0A-+Stock+BIOS+dump+%28package+as+.zip+and+upload%29%3A%0A-+Current+issues+with+stock+BIOS%3A%0A%0A%23%23+Backup+%26+Adaptation+Request%0A-+Full+SPI+programmer+backup+ready%3F%3A%0A-+Backup+archive+%28.zip%2C+always+keep+a+stock+backup+before+flashing%29%3A%0A-+Requested+features%3A%0A-+Additional+notes+%26+logs%3A) ｜ **Bug Reports**: [Open a GitHub Issue ↗](https://github.com/snow930/SnowMod-X99BIOS/issues/new)
> - **Interactive Firmware Hub & Guides**: [Board Catalog](https://snow930.github.io/boards/) · [Flashing Guides](https://snow930.github.io/guides/) · [Changelog](https://snow930.github.io/changelog/)
> - **QQ Group**: <code>1137521727</code> (Snow X99 player chat · flashing help · feedback)

---

### 🏷️ Naming & Conventions

All version labels in this repository (`V3.0` / `V3R` / …) refer to **this repository's modded builds**, not factory vendor revisions:

* **Firmware images**: `<BoardCode>ZH[_Ver].ROM` (full 16MB) and `<BoardCode>ZH[_Ver]_8M.bin` (8MB BIOS region only, recommended), e.g., `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`.
  * **Stock-Defaults Variant (`*_DEF.ROM` / `*_DEF_8M.bin`)**: All 69 boards also ship a companion **`_DEF`** variant — preserving 100% of modded features (Chinese–English reference & annotation UI + SimSun 16px font, `A134C001`/dual-socket undervolt, `0x306F2` microcode cleanup, native ReBAR, hidden menu unlocks) while **restoring all 4 default storages to stock defaults** (CSM Enabled, Above 4G/ReBAR Disabled, etc.) for **legacy GPUs without UEFI GOP** that fail to display when CSM is disabled. Both Windows and DOS flash scripts provide interactive variant selection.
* **Flash kits**: `X99-<Model>-flash-kit.zip` (`*_BIOS_ONLY.bat` flashes the 8MB BIOS region; `*_FULL.bat` / `FLASH_WINDOWS.bat` flashes full 16MB).
* **ReBAR modes**:
  * **Native (no tool)**: Native `PciBus` engine, automatically active when `Above 4G Decoding` is enabled.
  * **ReBarDxe + tool**: External DXE driver; re-run `ReBarState.exe` after clearing CMOS.
* **Stock / Base BIOS (`bak/`)**: Every board directory's `bak/` folder stores the stock/base BIOS used for IFD/ME verification and rollback.

---

### 📋 Supported Motherboards (11 Brands / 69 Models)

#### HUANANZHI (19)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>⭐ <a href="Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md"><strong>X99-TF V3.0</strong> (V3R Native · verified for TF V1.0/V1.1/V2.0/V3.0 · ported V6.0 native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Hardware-verified</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v3-0-rebar-native/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-8M-T-V1.3/README_EN.md"><strong>X99-8M-T V1.3</strong> (<code>X98MT005</code> · 2022-12-01 DDR3 · ported ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8M-T-V1.3/Huananzhi-X99-8M-T-V1.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-8m-t-v1-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V6.0/README_EN.md"><strong>X99-TF V6.0</strong> (<code>HN368001</code> · 2026-04-17 · native ReBAR · HUANANZHI X99-TF V1/V2/V3 and V6.0 differ in hardware design — never cross-flash)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v6-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V6.0/README_EN.md"><strong>X99-T8 GAMING V6.0</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v6-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V2.0/README_EN.md"><strong>X99-T8 GAMING V2.0</strong> (Legacy initial build · <code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3/README_EN.md"><strong>X99-AD3</strong> (10-phase VRM, V1/V2/V4.4 · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD3-V3.0/README_EN.md"><strong>X99-AD3 V3.0</strong> (6-phase VRM · <code>X9AD3010</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad3-v3-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-AD4-V2.3/README_EN.md"><strong>X99-AD4 V2.3</strong> (DDR4 · C612 <code>SPS 3.1.3.72</code> · <code>X9AD4010</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-ad4-v2-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-BD3/README_EN.md"><strong>X99-BD3</strong> (<code>V1.35</code> / <code>X9BD3011</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-bd3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-QD4/README_EN.md"><strong>X99-QD4 V1.0</strong> (<code>H81X9903</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-qd4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8-V5.0/README_EN.md"><strong>X99-F8 V5.0</strong> (<code>G3X99916</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8-v5-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-V2.0/README_EN.md"><strong>X99-F8D V2.0 Dual-Socket</strong> (<code>F8DV27 / X9F8D006</code> · dual-socket sync + ported <code>F8DV311</code> native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md"><strong>X99-F8D PLUS V1.3 Dual-Socket</strong> (<code>X9F8P009</code> · dual-socket sync, never cross-flash F8D V2/V3)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-CD4-GAMING/README_EN.md"><strong>X99-CD4 GAMING V1.0</strong> (<code>X9CD4002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-cd4-gaming/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-4MT-PLUS-V1.0/README_EN.md"><strong>X99-4MT PLUS V1.0</strong> (<code>X94TP001</code> · C612 Server PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X94TP/Huananzhi-X99-4MT-PLUS-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-4mt-plus-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-TF-V1.0/README_EN.md"><strong>X99-TF V1.0</strong> (<code>G3X99016</code> · 2021-10-01 · ported native ReBAR + fixed <code>FIT</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-tf-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-F8D-PLUS-V1.2/README_EN.md"><strong>X99-F8D PLUS V1.2 Dual-Socket</strong> (<code>X9F8P003</code> · DDR4 · <code>F8dp12MpAll</code> + ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/F8DPV12/Huananzhi-X99-F8D-PLUS-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-f8d-plus-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8D-V2.4/README_EN.md"><strong>X99-T8D V2.4 Dual-Socket</strong> (<code>X9T8D003</code> · DDR3 · <code>T8d24MpAll</code> + ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8DV24/Huananzhi-X99-T8D-V2.4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8d-v2-4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Huananzhi-X99-T8-V7.0/README_EN.md"><strong>X99-T8 V7.0</strong> (<code>HN368206</code> · DDR3 · incl. English <code>T8V70EN</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/huananzhi-x99-t8-v7-0/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JGINYUE (13)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V4.1/README_EN.md"><strong>X99M-PLUS D4 V4.1</strong> (<code>X9MP2009</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v4-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D4-V5.X/README_EN.md"><strong>X99M-PLUS D4 V5.X</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d4-v5-x/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.0/README_EN.md"><strong>X99M-PLUS D3 V3.1 / V4.0</strong> (<code>X9MP2004</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V4.1/README_EN.md"><strong>X99M-PLUS D3 V4.1 / V4.2</strong> (<code>X9MP2009</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v4-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D3-2.5G/README_EN.md"><strong>X99-8D3 / 2.5G</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d3-2-5g/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md"><strong>X99-TI D3 PLUS / TI D4 PLUS</strong> (D4 compatible)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-ti-d3-plus-ti-d4-plus/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md"><strong>X99 TITANIUM D4 ATX V1.21</strong> (<code>X99H8816</code> · 2023-12-06 native ReBAR stock base)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-titanium-d4-v1-21/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D3-ARGB/README_EN.md"><strong>X99M GAMING D3/ARGB</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d3-argb/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-GAMING-D4/README_EN.md"><strong>X99M GAMING D4</strong> (<code>X9MPA002</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-gaming-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-H-D3/README_EN.md"><strong>X99M-H D3</strong> (<code>X99H8816</code> · relocated native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-h-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-D3-V5.1/README_EN.md"><strong>X99M-PLUS D3 V5.1</strong> (<code>X9MP2014</code> · DDR3 separate pkg · no S3)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3V5/Jingyue-X99M-PLUS-D3-V5.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-d3-v5-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99M-PLUS-V1.0/README_EN.md"><strong>X99M-PLUS V1.0</strong> (<code>X9MPS002</code> · C612 Server PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPV10/Jingyue-X99M-PLUS-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99m-plus-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingyue-X99-8D4-2.5G-V1.41/README_EN.md"><strong>X99-8D4/2.5G Dual-Socket V1.41</strong> (<code>J9984402</code> · Dual DDR4 · <code>Jy8d4MpAll</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JY8D4/Jingyue-X99-8D4-2.5G-V1.41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingyue-x99-8d4-2-5g-v1-41/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### ANGXUN (11)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Angxun-X99-XD3/README_EN.md"><strong>X99-XD3</strong></a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-XD4/README_EN.md"><strong>X99-XD4 V2.0</strong> (<code>X9XD4001</code> · native ReBAR stock base)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD4-V2.0/X99-XD4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-xd4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-2D3-V1.02/README_EN.md"><strong>X99-2D3 V1.02</strong></a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-2d3-v1-02/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD31-V1.1/README_EN.md"><strong>X99-DD31 V1.1</strong> (Dual-Socket)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd31-v1-1/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DD41-V1.0/README_EN.md"><strong>X99-DD41 V1.0</strong> (Dual-Socket / <code>X9D41005</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Not hardware-validated</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-dd41-v1-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P8D3/README_EN.md"><strong>X99-P8D3</strong> (<code>V2.2</code> / <code>XP8D3005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p8d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-P3/README_EN.md"><strong>X99-P3</strong> (<code>V5.23</code> / <code>X99P3005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-p3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99M-DM3-V3.2/README_EN.md"><strong>X99M-DM3 V3.2</strong> (<code>X9DM3008</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99m-dm3-v3-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-A3-V1.2/README_EN.md"><strong>X99-A3 V1.2</strong> (<code>X99A3004</code> · 2024-03-14 · native ReBAR + dual-gate <code>0x03F0</code> ungrey)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-a3-v1-2/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS4-V1.6/README_EN.md"><strong>X99-DS4 V1.6</strong> (<code>X9DS4006</code> · DDR4)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS4/Angxun-X99-DS4-V1.6-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds4-v1-6/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Angxun-X99-DS3-V4.0/README_EN.md"><strong>X99-DS3 V4.0</strong> (<code>X9DS3009</code> · 2026-06-30 · DDR3)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/AXDS3/Angxun-X99-DS3-V4.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/angxun-x99-ds3-v4-0/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### KOENAO (10)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Koenao-X99D4M4/README_EN.md"><strong>X99D4M4</strong> (<code>ZX-X99D4M4 V1.13</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99d4m4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V1.23/README_EN.md"><strong>X99-EV3 V1.23</strong> (<code>ZX-99EV3 V1.23</code> · cross-flashed <code>X99-TF / GHX99014</code> base · ReBarDxe)</a></td>
      <td>ReBarDxe + tool</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v1-23/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3/README_EN.md"><strong>X99-EV3</strong> (<code>ZX-99EV3 V1.51</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-EV3-V2.0/README_EN.md"><strong>X99-EV3 V2.0</strong> (<code>ZX-99EV3 V2.0 / 99EV3408</code> · stock native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-ev3-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-X99-D3M4/README_EN.md"><strong>X99-D3M4</strong> (<code>X99M4005</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-x99-d3m4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0/README_EN.md"><strong>ZX-X99D3 V2.0</strong> (<code>JX9D3205</code> · 2026-09-17 stock · native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V2.0-X99D3201/README_EN.md"><strong>ZX-X99D3 V2.0 (X99D3201)</strong> (2025-10-13 stock · native ReBAR + <code>0x0081</code> memory menu)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v2-0-x99d3201/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.5/README_EN.md"><strong>ZX-X99D3 V1.5</strong> (<code>KLX99117</code> · 8MB BIOS only · stock native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V1.5/Koenao-ZX-X99D3-V1.5-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-5/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3T-V1.01/README_EN.md"><strong>ZX-X99D3T V1.01</strong> (<code>X993T001</code> · DDR3 · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3T101/Koenao-ZX-X99D3T-V1.01-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3t-v1-01/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Koenao-ZX-X99D3-V1.2/README_EN.md"><strong>ZX-X99D3 V1.2</strong> (<code>KLX99109</code> · 8MB BIOS only · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3V12/Koenao-ZX-X99D3-V1.2-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/koenao-zx-x99d3-v1-2/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### JINGSHA (3)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Jingsha-X99-8D3/README_EN.md"><strong>X99-8D3</strong> (Dual-Socket / <code>KLX99017</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-8d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-D8I-PLUS/README_EN.md"><strong>X99-D8I+ / X99-D8I</strong> (<code>X99-D007</code> · shared base · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-d8i-plus/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Jingsha-X99-V1.0/README_EN.md"><strong>X99 V1.0</strong> (<code>KLX99018</code> · same-source ReBAR + <code>Js8d3MpAll</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/jingsha-x99-v1-0/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### HSGM (3)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="HSGM-X99-PF7/README_EN.md"><strong>X99-PF7</strong> (NATIVE build, same-source ReBAR)</a></td>
      <td>Native (no tool) / ReBarDxe</td>
      <td>✅ Community-tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-pf7/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-YF3/README_EN.md"><strong>X99-YF3</strong> (<code>G3X99911</code> · same-source ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-yf3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="HSGM-X99-S680/README_EN.md"><strong>X99-S680</strong> (<code>FLX99011</code> · DDR3 · ported native ReBAR)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSS680/HSGM-X99-S680-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/hsgm-x99-s680/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### KINGBOX (2)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D4/README_EN.md"><strong>X99 Ultra D4</strong> (<code>X9UD4001</code> · 8MB BIOS Region only)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-ultra-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Kingbox-X99-Ultra-D3/README_EN.md"><strong>X99Ultra-D3</strong> (<code>X9UD3001</code> · 8MB BIOS Region only, compatible with <code>X99Ultra-V2.0-D3</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/kingbox-x99-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### SOYO (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Soyo-X99E-D3/README_EN.md"><strong>SY-X99E-D3</strong> (<code>X9P31003</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/soyo-x99e-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### MACHINIST (4)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Juxieshi-X99-K9/README_EN.md"><strong>X99-K9 D4</strong> (<code>X9XK9008</code> / <code>V5.2</code> · FIT pointer fix)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-F-X9D-D4/README_EN.md"><strong>F-X9D-D4</strong> (<code>FX9D1001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>✅ Community Tested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-f-x9d-d4/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-K9-D3/README_EN.md"><strong>X99-K9-D3 V1.0</strong> (<code>X9XK9007</code> · DDR3 · C612 Server PCH)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXK9D3/Juxieshi-X99-K9-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-k9-d3/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Juxieshi-X99-V9S/README_EN.md"><strong>X99-V9S</strong> (<code>G796K010</code> · DDR4 · <code>2025-09-05</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXV9S/Juxieshi-X99-V9S-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/juxieshi-x99-v9s/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### aigo (2)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Aigo-X99-D3MAX/README_EN.md"><strong>X99-D3MAX</strong> (<code>X9MD3001</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99-d3max/#checkin">Check-in</a></td>
    </tr>
    <tr>
      <td><a href="Aigo-X99L-D3/README_EN.md"><strong>X99L D3 V1.0</strong> (<code>AGX99111</code> · DDR3 · ported native ReBAR + <code>0x0081</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99L-D3/Aigo-X99L-D3-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/aigo-x99l-d3/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

#### YINGJIE (1)

<table>
  <thead>
    <tr>
      <th align="left" width="370">Motherboard &amp; Notes (click for details)</th>
      <th align="left" width="132">ReBAR</th>
      <th align="left" width="186">Status</th>
      <th align="left" width="96">Download</th>
      <th align="left" width="96">Feedback</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="Yingjie-ZX-X99D3M-V2.1/README_EN.md"><strong>ZX-X99D3M V2.1</strong> (<code>9D3MR202</code> · 2026-01-29 · native ReBAR · never cross-flash with Koenao <code>X99D3201</code>)</a></td>
      <td>Native (no tool)</td>
      <td>⚠️ Untested</td>
      <td><a href="https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip">Flash Kit</a></td>
      <td><a href="https://snow930.github.io/boards/yingjie-zx-x99d3m-v2-1/#checkin">Check-in</a></td>
    </tr>
  </tbody>
</table>

> **Test status legend**: `Hardware-verified` = flashed and validated by the author on real hardware; `Community-tested` = confirmed by Bilibili / community members on real hardware; `Untested` = no hardware feedback yet.  
> 📢 **Community Check-in Welcome**: If you flashed any `⚠️ Untested` (or other) build on real hardware, please report your CPU/RAM/GPU setup and results (boot, turbo, undervolt, ReBAR) on the **[Check-in Wall](https://snow930.github.io/community/#untested-boards-title)** or **[GitHub Discussions](https://github.com/snow930/SnowMod-X99BIOS/discussions)** so we can mark it as `✅ Community-tested`!

<details>
<summary>🔍 Expand: Detailed base images, microcode, direct image links, and tuning notes</summary>

**⭐ Huananzhi-X99-TF-V3.0-ReBAR-Native** (`V3R`) — [`Huananzhi-X99-TF-V3.0-ReBAR-Native/`](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md), images `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin`
- Board: HUANANZHI X99-TF V3.0 Motherboard (also verified on TF V1.0 / V1.1 / V2.0; never flash V6.0)
- Download: [8MB image][V3R-8M] · [16MB image][V3R-16M] · [Flash Kit][V3R-KIT]
- Base: `TFV30JX.bin` + `PciBus` transplanted from stock `TFV60`; E5 v4 microcode kept at `0x0B000038`
- ReBAR: native engine, active at boot; dedicated toggle under `Advanced → PCI Subsystem Settings`, no `ReBarState.exe`
- Highlights: keeps V3.0's UNDI LAN / NVMe / NCT5532D fan-and-temperature stack, upgraded to **SnowMod v5** (`A134C001` v5 IA/CLR/SA 3-domain `5–110 mV` undervolt with `[-]` default prefix, IFR PL1/PL2 + PCU CSR `0x0A0040E8/EC` sync, `PpmInitialize` 3-site bypass, `Form 0x3C0`/`CPU C State` unlocked; hardware-verified `TFV3RA134Dg = 0x000013BE`), and syncs V6.0's PCIe L1/ASPM and memory stability defaults

**Huananzhi-X99-TF-V6.0** — [`Huananzhi-X99-TF-V6.0/`](Huananzhi-X99-TF-V6.0/README_EN.md), images `TFZH_V60.ROM` / `TFZH_V60_8M.bin`
- Board: HUANANZHI X99-TF V6.0 (`$FID = HN368001`, 2026-04-17, Intel C612, 16 MB SPI Flash; **hardware design differs from X99-TF V1/V2/V3 — never cross-flash**)
- Download: [8MB image][TF60-8M] · [16MB image][TF60-16M] · [Flash Kit][TF60-KIT] (✅ community-tested)
- Base: stock `TFV60.bin` (2026-04-17); `0x306F2` removed with `FIT` updated (`MPDT` preserved), E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (`Setup[0x42]` / `Setup[0x43]`, no tool); the sweet-spot build also sets `Storage / Video / Other PCI OpROM = UEFI`, while `_DEF` restores `CSM Enabled` / `Legacy OpROM` / `Above 4G+ReBAR Disabled`
- Highlights: `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + `MSR 0x610`/PCU CSR `0x0A0040E8/EC` sync, stock `PpmInitialize` kept as on `T8-V6.0`, ⚠️ RAPL override protection pending hardware validation) + hidden OC/Memory menus unlocked + `SnowMod-X99BIOS` branding (`SnowModBrandDxe` `SnowMod-TF-V60` + `AMITSE` banners, stock `DAF4BF89` byte-for-byte) + SimSun 16px bilingual UI (0 missing glyphs)

**Huananzhi-X99-T8-V6.0** — [`Huananzhi-X99-T8-V6.0/`](Huananzhi-X99-T8-V6.0/README_EN.md), images `T8ZH_V60.ROM` / `T8ZH_V60_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V6.0 Motherboard
- Download: [8MB image][T8-8M] · [16MB image][T8-16M] · [Flash Kit][T8-KIT] (✅ community-tested)
- Base: stock `T8V60.bin` (2026-04-17); E5 v4 microcode kept at `0x0B00002E`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: X99-T8 V6.0 specific kit, ships the updated `fparts.txt`, keeps stock `X99-T8` DMI, `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched), hidden OC/Memory menus unhidden

**Huananzhi-X99-AD3** — [`Huananzhi-X99-AD3/`](Huananzhi-X99-AD3/README_EN.md), images `AD3ZH.ROM` / `AD3ZH_8M.bin`
- Board: HUANANZHI X99-AD3 (10-phase VRM, V1/V2/V4.4) Motherboard
- Download: [8MB image][AD3-8M] · [16MB image][AD3-16M] · [Flash Kit][AD3-KIT] (✅ community-tested: OC/turbo, native ReBAR & memory timing override verified)
- Base: stock `AD3V44.bin` (2023-03-01, `$FID = X9AD3008`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `AD3V44.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CB`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `AD3ZH_V5.ROM` / `AD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Angxun-X99-XD3** — [`Angxun-X99-XD3/`](Angxun-X99-XD3/README_EN.md), images `XD3ZH.ROM` / `XD3ZH_8M.bin`
- Board: ANGXUN X99-XD3 Motherboard
- Download: [8MB image][XD3-8M] · [16MB image][XD3-16M] · [Flash Kit][XD3-KIT]
- Base: localized `X9XD3003_ZH_16M.bin` (V2.11); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17EC`, IA/CLR undervolt) + native ReBAR + hidden OC/Memory menus unhidden; optional `XD3ZH_V5.ROM` / `XD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Angxun-X99-2D3-V1.02** — [`Angxun-X99-2D3-V1.02/`](Angxun-X99-2D3-V1.02/README_EN.md), images `2D3ZH.ROM` / `2D3ZH_8M.bin`
- Board: ANGXUN X99-2D3 V1.02 Motherboard
- Download: [8MB image][2D3-8M] · [16MB image][2D3-16M] · [Flash Kit][2D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X92D3006.bin` (V1.02 TPM, 2026-07-08); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory menus unhidden

**Angxun-X99-DD31-V1.1** — [`Angxun-X99-DD31-V1.1/`](Angxun-X99-DD31-V1.1/README_EN.md), images `DD31ZH.ROM` / `DD31ZH_8M.bin`
- Board: ANGXUN X99-DD31 V1.1 Dual-Socket Motherboard
- Download: [8MB image][DD31-8M] · [16MB image][DD31-16M] · [Flash Kit][DD31-KIT]
- Base: stock `X9D31005.bin` (V1.1, 2026-01-23); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + primary image keeps community-tested classic `A134C001` & `Dd31MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; community dual E5-2696 v3 with 3 cores disabled & -70 mV verified at all-core ~3.6 GHz on both sockets in Proxmox VE) + hidden OC/Memory menus unhidden; optional `DD31ZH_V5.ROM` / `DD31ZH_V5_8M.bin` (`A134C001` v5 + `Dd31MpAll_v5` 3-rail IA/CLR/SA undervolt & dual-socket PCU CSR, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**Angxun-X99-DD41-V1.0** — [`Angxun-X99-DD41-V1.0/`](Angxun-X99-DD41-V1.0/README_EN.md), images `DD41ZH.ROM` / `DD41ZH_8M.bin`
- Board: ANGXUN X99-DD41 V1.0 Dual-Socket Motherboard (`$FID = X9D41005`)
- Download: [8MB image][DD41-8M] · [16MB image][DD41-16M] · [Flash Kit][DD41-KIT] (⚠️ not yet hardware-validated)
- Base: stock `X9D41005.bin` (V1.0, 2024-06-02); `0x306F2 rev 0x3D` removed with forward-compaction and `FIT` update (`MPDT` preserved); E5 v4 microcode kept at `0x0B000038`
- ReBAR: same-source port of the ANGXUN X99-DD31 native `PciBus` (`GetPolicy` relocated for `Setup` `0x7E→0x7D` plus 33 field offsets shifted by `-1`; ReBAR bound to `Above 4G Decoding` — no separate ReBAR item in the menu is by design, no `ReBarState.exe` needed)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 & `Dd41MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17EC`; IA/CLR/SA three-rail `[-]` offsets 5–110 mV + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC/Memory menus unhidden + four-way default sync

**HSGM-X99-PF7** — [`HSGM-X99-PF7/`](HSGM-X99-PF7/README_EN.md), images `PF7ZH.ROM` / `PF7ZH_8M.bin` (`ReBarDxe`) & `PF7ZH_NATIVE.ROM` / `PF7ZH_NATIVE_8M.bin` (native `PciBus`)
- Board: HSGM X99-PF7 Motherboard
- Download: [8MB image][PF7-8M] · [16MB image][PF7-16M] · [Flash Kit][PF7-KIT]
- Base: localized `火神革命X99_PF7_ZH_16M.rom` (2021-06-28); E5 v4 microcode kept at `0x0B000038`
- ReBAR: `PF7ZH_NATIVE` transplants same-source native `PciBus` bound to `Above 4G` (no `ReBarState.exe`, ⚠️ untested on real hardware); `PF7ZH` retains `ReBarDxe` + `ReBarState.exe` (re-run after clearing CMOS)
- Highlights: TF V3.0 / V3R-style mod set (primary images keep community-tested classic `A134C001` `IntelSetup=0x17CB` with IA/CLR undervolt + dual ReBAR options); optional `PF7ZH_V5*` / `PF7ZH_NATIVE_V5*` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched, ⚠️ untested on real hardware) included

**HSGM-X99-YF3** — [`HSGM-X99-YF3/`](HSGM-X99-YF3/README_EN.md), images `YF3ZH.ROM` / `YF3ZH_8M.bin`
- Board: HSGM X99-YF3 Motherboard (`$FID = G3X99911`)
- Download: [8MB image][YF3-8M] · [16MB image][YF3-16M] · [Flash Kit][YF3-KIT] (⚠️ untested on real hardware)
- Base: stock English 16MB `X99YF3.bin` (2021-06-28, SMBIOS `HSGM / X99`); cleaned live-dumped dirty NVRAM, removed `0x306F2` with `FIT`/`MPDT` preserved, E5 v4 kept at `0x0B000038`
- ReBAR: same-source native `PciBus` ported from `G3X99911` (`HSGM-X99-PF7 NATIVE`) bound to `Above 4G Decoding` (`Setup+0x1E`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (900 glyphs) + `A134C001` v5.1 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches + `A134S3Pei` S3 resume) + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + `Form 0x0081` inserted with 2,112 `$SPF` offsets shifted + 4-way default sync (incl. `_DEF` variant) + SnowMod banners & SMBIOS branding

**Jingyue-X99M-PLUS-D4-V5.X** — [`Jingyue-X99M-PLUS-D4-V5.X/`](Jingyue-X99M-PLUS-D4-V5.X/README_EN.md), images `X99MZH.ROM` / `X99MZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V5.X Motherboard
- Download: [8MB image][X99M-8M] · [16MB image][X99M-16M] · [Flash Kit][X99M-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-06-14 package (`$FID = X9MP2014`, microcode/FIT cleanup synced from `JX_BIOS.bin`); E5 v4 microcode kept at `0x0B000038`
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed -30 mV driver + hidden OC/Memory menus unhidden + ASPM/L1 disabled by default

**Jingyue-X99M-PLUS-D3-V4.0** — [`Jingyue-X99M-PLUS-D3-V4.0/`](Jingyue-X99M-PLUS-D3-V4.0/README_EN.md), images `X99MD3ZH_V40.ROM` / `X99MD3ZH_V40_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V3.1 / V4.0 Motherboard (`$FID = X9MP2004`)
- Download: [8MB image][X99MD3-V40-8M] · [16MB image][X99MD3-V40-16M] · [Flash Kit][X99MD3-V40-KIT] (✅ community-tested)
- Base: stock `X9D33104.bin` (2022-02-23, `$FID = X9MP2004`, SMBIOS `V3.1`); fixed stale `FIT[3..4]` pointers while preserving `MPDT` and E5 v4 `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (918 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, replacing `XFModE5-30Dxe`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + unlocked hidden OC & `0x0081` memory timings (`$SPF` `+15` shifted) + 4-store defaults synced

**Jingyue-X99M-PLUS-D3-V4.1** — [`Jingyue-X99M-PLUS-D3-V4.1/`](Jingyue-X99M-PLUS-D3-V4.1/README_EN.md), images `X99MD3ZH.ROM` / `X99MD3ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D3 V4.1/V4.2 Motherboard
- Download: [8MB image][X99MD3-8M] · [16MB image][X99MD3-16M] · [Flash Kit][X99MD3-KIT] (✅ community-tested: V4.2 verified out-of-the-box native ReBAR)
- Base: stock `JGINYUE_X99M.bin` from the official 2024-07-03 package (`$FID = X9MP2009`, SMBIOS `V4.2`); `0x306F2 rev 0x3D` microcode removed with `0x406F0`/`0x406F1` compacted and `FIT` updated (preserving `MPDT`), E5 v4 microcode kept at `0x0B000038`
- ReBAR: native `PciBus` transplanted from `X9MP2014` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `JGINYUE_X99M.bin` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CB`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `X99MD3ZH_V5.ROM` / `X99MD3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Jingyue-X99-8D3-2.5G** — [`Jingyue-X99-8D3-2.5G/`](Jingyue-X99-8D3-2.5G/README_EN.md), images `8D3ZH.ROM` / `8D3ZH_8M.bin`
- Board: JGINYUE X99-8D3/2.5G Dual-Socket Motherboard
- Download: [8MB image][8D3-8M] · [16MB image][8D3-16M] · [Flash Kit][8D3-KIT] (✅ community-tested)
- Base: stock `J9984301.bin` (2024-09-20); `0x306F2` microcode removed with FIT updated, E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: stock native `PciBus` (no tool)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 & `J8d3MpAll` v5 dual-socket dynamic turbo/undervolt (`IntelSetup=0x17C5`, 3-rail IA/CLR/SA `[-]` undervolt + dual-socket PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory menus unhidden

**Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS** — [`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/`](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md), images `TID3ZH.ROM` / `TID3ZH_8M.bin`
- Board: JGINYUE X99-TI D3 PLUS Motherboard (compatible with X99-TI D4 PLUS: the D4 PLUS can flash this D3 PLUS build and run normally)
- Download: [8MB image][TID3-8M] · [16MB image][TID3-16M] · [Flash Kit][TID3-KIT] (✅ community-tested: verified on TI D3 PLUS; community also reports TI D4 PLUS boots normally with this build)
- Base: stock `J99TI302.bin` (2025-08-14, with Secure Boot); `0x306F2 rev 0x43` microcode & `FIT[5]` cleaned, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + primary image keeps community-tested classic `A134C001` (`IntelSetup=0x17CA`, IA/CLR undervolt) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override` + 4-store defaults synced; optional `TID3ZH_V5.ROM` / `TID3ZH_V5_8M.bin` (v5 3-rail IA/CLR/SA undervolt + PCU CSR `0x0A0040E8/EC`, ⚠️ untested on real hardware) included

**Jingyue-X99M-GAMING-D3-ARGB** — [`Jingyue-X99M-GAMING-D3-ARGB/`](Jingyue-X99M-GAMING-D3-ARGB/README_EN.md), images `MGD3ZH.ROM` / `MGD3ZH_8M.bin`
- Board: JGINYUE X99M GAMING D3/ARGB Motherboard (`X9MPS007` / `V3.1`)
- Download: [8MB image][MGD3-8M] · [16MB image][MGD3-16M] · [Flash Kit][MGD3-KIT] (✅ community-tested)
- Base: stock `X9MPS007.bin` (2026-03-18, `V3.1`); `0x306F2 rev 0x3D` microcode removed with `FIT` updated (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarDxe` or `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) replacing fixed `Ser8989_DXETurboHack` + unlocked `OverClocking Feature`/`XE Ratio Limit` + 4-store defaults synced

**Koenao-X99D4M4** — [`Koenao-X99D4M4/`](Koenao-X99D4M4/README_EN.md), images `D4M4ZH.ROM` / `D4M4ZH_8M.bin`
- Board: KOENAO X99D4M4 (`ZX-X99D4M4 V1.13` / `X99M4004`) Motherboard
- Download: [8MB image][D4M4-8M] · [16MB image][D4M4-16M] · [Flash Kit][D4M4-KIT] (✅ community-tested)
- Base: stock `X99D4M4.ROM` (2023-10-30); `0x306F2 rev 0x43` microcode removed, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Koenao-X99-EV3-V1.23** — [`Koenao-X99-EV3-V1.23/`](Koenao-X99-EV3-V1.23/README_EN.md), images `EV3V123ZH.ROM` / `EV3V123ZH_8M.bin` (`SnowMod-EV3-V123-v5.3`)
- Board: KOENAO / PlexHD X99-EV3 (`ZX-99EV3 V1.23` / `GHX99014`) Motherboard
- Download: [8MB image][EV3V123-8M] · [16MB image][EV3V123-16M] · [Flash Kit][EV3V123-KIT] (⚠️ untested on real hardware)
- Base: real-machine backup `ZX-99EV3_V1.23.bin` (actually `HUANANZHI X99-TF` / `$FID: GHX99014`, `2019-10-28`, ME `9.1.37.1002` — not an official KOENAO factory ROM); `0x306F2 rev 0x3D` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B00002E` preserved
- ReBAR: `v5.3` continues the `v5.2` compatibility scheme, keeping the stock `PciBus` (fixing the POST `02` hang from cross-generational transplant) and injecting `ReBarDxe`; Sweet-Spot enables `Above 4G` and disables `CSM` by default — run `ReBarState.exe` as Admin (enter `32`) in Windows to activate Resizable BAR
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (901 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` (`v5.2` fixes missing `IntelRCSetup` tab; `0x0081` memory timings already open in stock) + `v5.3` unlocks `XE Ratio Limit` 1–24 cores, `CPU - Advanced Power Management Tuning` (`PP0_CURT_CFG_CTRL_MSR`), `CPU C/T State Control`, `CPU Thermal Management`, `Uncore (SA Voltage)`, `SVID/FIVR`, `TJ-Max offset`, and defaults `Power Technology = Custom` + 4-store defaults synced (with `EV3V123ZH_DEF*` stock-default companion)

**Koenao-X99-EV3** — [`Koenao-X99-EV3/`](Koenao-X99-EV3/README_EN.md), images `EV3ZH.ROM` / `EV3ZH_8M.bin`
- Board: KOENAO / PlexHD X99-EV3 (`ZX-99EV3 V1.51` / `A9EV3403`) Motherboard
- Download: [8MB image][EV3-8M] · [16MB image][EV3-16M] · [Flash Kit][EV3-KIT] (✅ community-tested)
- Base: stock `ZX-99EV3_V1.51.rom` (2023-03-31); `0x306F2 rev 0x43` microcode removed (preserving `MPDT`), E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: native `PciBus` transplanted from `TF_V3R` and bound directly to `Above 4G Decoding` (there is intentionally no separate `Re-Size BAR` menu item below `Above 4G Decoding` because stock `ZX-99EV3_V1.51.rom` has no menu slot for it; `Above 4G` is Enabled and `CSM` is Disabled by default, so ReBAR works out-of-the-box and can be verified in GPU-Z without `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + unlocked `OverClocking Feature`/`Page Policy`/`Memory Training`/`XE Ratio Limit` & `Memory Timings & Voltage Override`

**Huananzhi-X99-BD3** — [`Huananzhi-X99-BD3/`](Huananzhi-X99-BD3/README_EN.md), images `BD3ZH.ROM` / `BD3ZH_8M.bin`
- Board: HUANANZHI X99-BD3 (`V1.35` / `X9BD3011`) Motherboard
- Download: [8MB image][BD3-8M] · [16MB image][BD3-16M] · [Flash Kit][BD3-KIT] (✅ community-tested)
- Base: stock `X9BD3011.bin` (2023-11-18); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (915 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked & 4-store defaults synced

**Huananzhi-X99-QD4** — [`Huananzhi-X99-QD4/`](Huananzhi-X99-QD4/README_EN.md), images `QD4ZH.ROM` / `QD4ZH_8M.bin` (`SnowMod-QD4-12`, ✅ Community Tested)
- Board: HUANANZHI X99-QD4 V1.0 (`H81X9903`) Motherboard
- Download: [8MB image][QD4-8M] · [16MB image][QD4-16M] · [Flash Kit][QD4-KIT] (✅ community-verified on `E5-2660 v3` with full turbo & native ReBAR)
- Base: stock `QD4V10.bin` from vendor `X99-QD4V1.022-10-10.rar` (2022-10-10); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: same-source native `PciBus` transplanted from `TF V3R` (the stock `PciBus` is byte-identical to `TF V3.0`/`PF7` and lacks PCIe ExtCap `0x15`, so path B was used); ReBAR policy is bound to `Above 4G Decoding` (`0x1E`) — no separate ReBAR switch in Setup is expected, default enabled with CSM disabled, verify via GPU-Z, no `ReBarState.exe`
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (918 glyphs) + classic `A134C001` dynamic turbo & IA/CLR `[-]` undervolt + unmodified stock `PpmInitialize` (avoids 1.2 GHz lock) + hidden OC menus unlocked (`0x0081` already open, `$SPF` untouched) & 4-store defaults synced

**Angxun-X99-P8D3** — [`Angxun-X99-P8D3/`](Angxun-X99-P8D3/README_EN.md), images `P8D3ZH.ROM` / `P8D3ZH_8M.bin`
- Board: ANGXUN X99-P8D3 (`V2.2` / `XP8D3005`) Motherboard
- Download: [8MB image][P8D3-8M] · [16MB image][P8D3-16M] · [Flash Kit][P8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `XP8D3005.bin` (2025-12-30); `0x306F2` microcode removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (919 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + hidden OC menus unlocked (stock memory timings already accessible)

**Koenao-X99-D3M4** — [`Koenao-X99-D3M4/`](Koenao-X99-D3M4/README_EN.md), images `D3M4ZH.ROM` / `D3M4ZH_8M.bin`
- Board: KOENAO X99-D3M4 (`X99M4005`) Motherboard
- Download: [8MB image][D3M4-8M] · [16MB image][D3M4-16M] · [Flash Kit][D3M4-KIT] (✅ community-tested)
- Base: stock `X99D3M4_dump.bin` (2024-03-06); trailing `0x306F2` microcode removed with `FIT`/`MPDT` updated, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (888 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,187 pointers shifted `+15`)

**Jingsha-X99-8D3** — [`Jingsha-X99-8D3/`](Jingsha-X99-8D3/README_EN.md), images `JS8D3ZH.ROM` / `JS8D3ZH_8M.bin`
- Board: JINGSHA X99-8D3 Dual-Socket (`KLX99017`) Motherboard
- Download: [8MB image][JS8D3-8M] · [16MB image][JS8D3-16M] · [Flash Kit][JS8D3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99-8D3.rom` (2019-09-10); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (909 glyphs) + `A134C001` v5 + `Js8d3MpAll` dual-socket companion driver (AP MSR + BSP dual-socket PCU CSR `0x0A0040E8/EC` sync + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,110 pointers shifted `+15`)

**Jingsha-X99-D8I-PLUS** — [`Jingsha-X99-D8I-PLUS/`](Jingsha-X99-D8I-PLUS/README_EN.md), images `D8IZH.ROM` / `D8IZH_8M.bin`
- Board: JINGSHA X99-D8I+ / X99-D8I (`X99-D007`, `Ver: X99-D8I 007` / `2020-10-17` — shared stock base with identical IFD/ME/drivers; no separate X99-D8I request needed)
- Download: [8MB image][D8I-8M] · [16MB image][D8I-16M] · [Flash Kit][D8I-KIT] (🧪 v5.4 pending feedback; v5.3 community-tested)
- Base: stock `Jingsha_X99-D8I-PLUS_orig.rom` (2020-10-17); two `0x306F2` microcodes removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000021` preserved
- ReBAR: native `PciBus` transplanted from `Koenao-X99D4M4` and bound directly to `Above 4G Decoding` (Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17A4`, PCU CSR + 3 `PpmInitialize` patches) + `0x0081` memory timings unlocked (`$SPF` 2,028 pointers shifted `+15`)

**Huananzhi-X99-F8-V5.0** — [`Huananzhi-X99-F8-V5.0/`](Huananzhi-X99-F8-V5.0/README_EN.md), images `F8ZH_V50.ROM` / `F8ZH_V50_8M.bin`
- Board: HUANANZHI X99-F8 V5.0 (`G3X99916`) Motherboard
- Download: [8MB image][F8V50-8M] · [16MB image][F8V50-16M] · [Flash Kit][F8V50-KIT] (⚠️ untested on real hardware)
- Base: stock `99F8V50.bin` (`G3X99916`, SMBIOS `HUANANZHI / X99-F8 GAMING`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: native `PciBus` transplanted from `TF V3R` and relocated to `Setup[0x1E]` (`Above 4G Decoding`, Enabled by default with CSM Disabled; no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR `0x0A0040E8/EC` + 3 `PpmInitialize` patches) + 3-layer SnowMod branding + hidden OC menus unlocked & 4-store defaults synced

**Kingbox-X99-Ultra-D4** — [`Kingbox-X99-Ultra-D4/`](Kingbox-X99-Ultra-D4/README_EN.md), image `KBUD4ZH_8M.bin`
- Board: KINGBOX X99 Ultra D4 (`X9UD4001`, 8MB BIOS Region only)
- Download: [8MB image][KBUD4-8M] · [Flash Kit][KBUD4-KIT] (✅ community-tested by Bilibili user 蓝雨地)
- Base: stock 8MB BIOS-region dump `X9UD4001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D4`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (917 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Kingbox-X99-Ultra-D3** — [`Kingbox-X99-Ultra-D3/`](Kingbox-X99-Ultra-D3/README_EN.md), image `KBD3ZH_8M.bin`
- Board: KINGBOX X99Ultra-D3 (`X9UD3001`, 8MB BIOS Region only, compatible with `X99Ultra-V2.0-D3`)
- Download: [8MB image][KBD3-8M] · [Flash Kit][KBD3-KIT] (✅ community-tested)
- Base: stock 8MB BIOS-region image `X9UD3001_8M.rom` (SMBIOS `KINGBOX / X99Ultra-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (913 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `OverClocking` SuppressIf/GrayOutIf unlocked + reverse `Overclocking Lock = 1` + 3-layer SnowMod branding (`1920×1080 24bpp` re-rendered logo)

**Soyo-X99E-D3** — [`Soyo-X99E-D3/`](Soyo-X99E-D3/README_EN.md), images `X99ED3ZH.ROM` / `X99ED3ZH_8M.bin`
- Board: SOYO SY-X99E-D3 (`X9P31003`)
- Download: [8MB image][X99ED3-8M] · [16MB image][X99ED3-16M] · [Flash Kit][X99ED3-KIT] (⚠️ untested on real hardware)
- Base: stock `x9p31003-soyo.bin` (2025-03-26, SMBIOS `SOYO / X99E-D3`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` both enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (907 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + hidden OC/Memory/RAPL menus unlocked + reverse `Overclocking Lock = 1` + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`1920×1080 8bpp` grayscale logo)

**Huananzhi-X99-CD4-GAMING** — [`Huananzhi-X99-CD4-GAMING/`](Huananzhi-X99-CD4-GAMING/README_EN.md), images `CD4ZH.ROM` / `CD4ZH_8M.bin`
- Board: HUANANZHI X99-CD4 GAMING V1.0 (`X9CD4002`, 2025-02-12)
- Download: [8MB image][CD4-8M] · [16MB image][CD4-16M] · [Flash Kit][CD4-KIT] (⚠️ untested on real hardware)
- Base: stock production `X9CD4002.bin` (SMBIOS `HUANANZHI / X99-CD4 GAMING / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (906 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-AD3-V3.0** — [`Huananzhi-X99-AD3-V3.0/`](Huananzhi-X99-AD3-V3.0/README_EN.md), images `AD3V3ZH.ROM` / `AD3V3ZH_8M.bin` (`SnowMod-AD3V3-V10`, ✅ Community-tested)
- Board: HUANANZHI X99-AD3 V3.0 (6-phase VRM, `X9AD3010`, 2023-11-21)
- Download: [8MB image][AD3V3-8M] · [16MB image][AD3V3-16M] · [Flash Kit][AD3V3-KIT] (✅ community-verified in [Issue #7](https://github.com/snow930/SnowMod-X99BIOS/issues/7): `E5-2696 v3` + AMD R9700 32GB + Ubuntu, native 32G ReBAR out-of-the-box)
- Base: official `X99AD3-V4.52023-11-21.rar` (`X9AD3010.bin`, SMBIOS `HUANANZHI / X99-AD3 / V4.5`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (907 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-AD4-V2.3** — [`Huananzhi-X99-AD4-V2.3/`](Huananzhi-X99-AD4-V2.3/README_EN.md), images `AD4V23ZH.ROM` / `AD4V23ZH_8M.bin` (`SnowMod-AD4V23-v5.1`)
- Board: HUANANZHI X99-AD4 V2.3 (DDR4, genuine C612 server PCH `SPS 3.1.3.72`, `X9AD4010`, 2023-11-21, `NCT5532D`)
- Download: [8MB image][AD4V23-8M] · [16MB image][AD4V23-16M] · [Flash Kit][AD4V23-KIT] (⚠️ untested on real hardware)
- Base: official `X99_AD4V2.32023-11-20.rar` (`X9AD4010.bin`, SMBIOS `HUANANZHI / X99-AD4 / V2.3`); `0x306F2` removed with `FIT` & trailing-locked `MPDT` preserved, zero-shift in-place `PAD` `FV_MAIN` packing
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (927 glyphs) + `A134C001` v5.1 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`) + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch + hidden OC/Memory/XE Ratio menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-PLUS-D4-V4.1** — [`Jingyue-X99M-PLUS-D4-V4.1/`](Jingyue-X99M-PLUS-D4-V4.1/README_EN.md), images `MD4V41ZH.ROM` / `MD4V41ZH_8M.bin`
- Board: JGINYUE X99M-PLUS D4 V4.1 (`X9MP2009`, 2022-06-15)
- Download: [8MB image][MD4V41-8M] · [16MB image][MD4V41-16M] · [Flash Kit][MD4V41-KIT] (⚠️ untested on real hardware)
- Base: stock `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `X9MP2009` native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + `Platform` IFR OC menu injection & `$SPF` offset shift (+15B, 2,110 entries) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99-P3** — [`Angxun-X99-P3/`](Angxun-X99-P3/README_EN.md), images `AXP3ZH.ROM` / `AXP3ZH_8M.bin`
- Board: ANGXUN X99-P3 V5.23 (DDR3, `X99P3005`, 2025-11-05)
- Download: [8MB image][AXP3-8M] · [16MB image][AXP3-16M] · [Flash Kit][AXP3-KIT] (⚠️ untested on real hardware)
- Base: official `X99-P3V5.23_X99_005_2025-11-5.rar` (`X99P3005.bin`, SMBIOS `INTEL / X99-P3 / V5.23`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99M-DM3-V3.2** — [`Angxun-X99M-DM3-V3.2/`](Angxun-X99M-DM3-V3.2/README_EN.md), images `AXDM3ZH.ROM` / `AXDM3ZH_8M.bin`
- Board: ANGXUN X99M-DM3 V3.2 (DDR3, `X9DM3008`, 2024-07-19)
- Download: [8MB image][AXDM3-8M] · [16MB image][AXDM3-16M] · [Flash Kit][AXDM3-KIT] (⚠️ untested on real hardware)
- Base: official `X99M_DM3V3.2_008_2024-7-19.rar` (`X9DM3008.bin`, SMBIOS `INTEL / X99-DM3 / V3.2`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (912 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-X99-K9** — [`Juxieshi-X99-K9/`](Juxieshi-X99-K9/README_EN.md), images `K9D4ZH.ROM` / `K9D4ZH_8M.bin`
- Board: MACHINIST X99-K9 D4 (`X9XK9008`, `V5.2`, 2025-05-05)
- Download: [8MB image][K9D4-8M] · [16MB image][K9D4-16M] · [Flash Kit][K9D4-KIT] (⚠️ untested on real hardware)
- Base: stock `X99K9D450.bin` (SMBIOS `MACHINST / X99-K9 / V5.2`); fixed stock `FIT` Type 0x01 `-0x110` pointer offset while preserving `MPDT`
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (911 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Juxieshi-F-X9D-D4** — [`Juxieshi-F-X9D-D4/`](Juxieshi-F-X9D-D4/README_EN.md), images `FX9D4ZH.ROM` / `FX9D4ZH_8M.bin`
- Board: MACHINIST F-X9D-D4 (`FX9D1001`, `V1.0`, 2026-06-02)
- Download: [8MB image][FX9D4-8M] · [16MB image][FX9D4-16M] · [Flash Kit][FX9D4-KIT] (✅ community-tested)
- Base: stock `YBIOS.rom` (SMBIOS `MACHINIST / F-X9D / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Aigo-X99-D3MAX** — [`Aigo-X99-D3MAX/`](Aigo-X99-D3MAX/README_EN.md), images `D3MAXZH.ROM` / `D3MAXZH_8M.bin`
- Board: aigo X99-D3MAX (DDR3, `X9MD3001`, 2024-11-05)
- Download: [8MB image][D3MAX-8M] · [16MB image][D3MAX-16M] · [Flash Kit][D3MAX-KIT] (⚠️ untested on real hardware)
- Base: stock `fullbackup_020826_115501.bin` (SMBIOS `aigo / X99M D3 MAX / V1.1`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (910 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-T8-V2.0** — [`Huananzhi-X99-T8-V2.0/`](Huananzhi-X99-T8-V2.0/README_EN.md), images `T8V20ZH.ROM` / `T8V20ZH_8M.bin`
- Board: HUANANZHI X99-T8 GAMING V2.0 (Legacy initial DDR3 revision, `G3X99916`, 2022-10-29)
- Download: [8MB image][T8V20-8M] · [16MB image][T8V20-16M] · [Flash Kit][T8V20-KIT] (⚠️ untested on real hardware)
- Base: official `X99-T8V2.022-10-29.rar` (`99T8V20.bin`, SMBIOS `HUANANZHI / X99-T8 GAMING / V2.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `G3X99916` (`X99-F8 V5.0`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (921 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-GAMING-D4** — [`Jingyue-X99M-GAMING-D4/`](Jingyue-X99M-GAMING-D4/README_EN.md), images `MGD4ZH.ROM` / `MGD4ZH_8M.bin`
- Board: JGINYUE X99M GAMING D4 (DDR4, `X9MPA002`, 2024-10-09)
- Download: [8MB image][MGD4-8M] · [16MB image][MGD4-16M] · [Flash Kit][MGD4-KIT] (⚠️ untested on real hardware)
- Base: official `JGINYUE_X99M.bin` (SMBIOS `JGINYUE / X99M GAMING D4 / V1.0`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: stock native `PciBus` (`Above 4G` + `Re-Size BAR` enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (911 glyphs) + `A134C001` v5 (`IntelSetup=0x17EC`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingyue-X99M-H-D3** — [`Jingyue-X99M-H-D3/`](Jingyue-X99M-H-D3/README_EN.md), images `MHD3ZH.ROM` / `MHD3ZH_8M.bin`
- Board: JGINYUE X99M-H D3 (DDR3, `X99H8816`, 2023-07-21)
- Download: [8MB image][MHD3-8M] · [16MB image][MHD3-16M] · [Flash Kit][MHD3-KIT] (⚠️ untested on real hardware)
- Base: stock `X99MHD3HY.rom` (SMBIOS `JGINYUE / X99M-H D3`); `0x306F2` removed with `FIT`/`MPDT` preserved
- ReBAR: `capstone`-relocated native `PciBus` (`+0x16` offset shift across all 33 `Setup[0x6C]` policy reads, bound to `Above 4G = Setup[0x34]`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (903 glyphs) + `A134C001` v5 (`IntelSetup=0x17A4`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + hidden OC menus unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Jingsha-X99-V1.0** — [`Jingsha-X99-V1.0/`](Jingsha-X99-V1.0/README_EN.md), images `JSV10ZH.ROM` / `JSV10ZH_8M.bin`
- Board: JINGSHA X99 V1.0 (DDR3/ECC, `KLX99018` 2023 rev, 2023-04-21)
- Download: [8MB image][JSV10-8M] · [16MB image][JSV10-16M] · [Flash Kit][JSV10-KIT] (⚠️ untested on real hardware)
- Base: stock `jingsha_x99_orig.bin` (SMBIOS `X99-D3 / 1.0`); all 3 `0x306F2` microcodes removed with `FIT`/`MPDT` preserved
- ReBAR: same-source `KLX99017` (`Jingsha-X99-8D3`) native `PciBus` ported and bound to `Above 4G Decoding` (enabled out-of-the-box, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (914 glyphs) + `A134C001` v5 + `Js8d3MpAll` (1S/2S safe, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR `0x0A0040E8/EC`, stock `PpmInitialize` untouched) + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Angxun-X99-A3-V1.2** — [`Angxun-X99-A3-V1.2/`](Angxun-X99-A3-V1.2/README_EN.md), images `A3V12ZH.ROM` / `A3V12ZH_8M.bin`
- Board: ANGXUN X99-A3 V1.2 (`$FID = X99A3004`, 2024-03-14, SIO `NCT5532D`)
- Download: [8MB image][A3V12-8M] · [16MB image][A3V12-16M] · [Flash Kit][A3V12-KIT] (⚠️ untested on real hardware)
- Base: stock `X99A3004.bin` (SMBIOS `INTEL / X99-A3 / V1.2`); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000038` preserved
- ReBAR: stock native `PciBus` (`Setup[0x47]` / `Setup[0x48]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (920 glyphs) + `A134C001` v5 (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `0x03F0` SuppressIf & `GrayOutIf(0x13D5==1)` unlocked alongside `0x007D`/`0x007E`/`0x0381` + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`568×151 4bpp` logo)

**Koenao-ZX-X99D3-V2.0** — [`Koenao-ZX-X99D3-V2.0/`](Koenao-ZX-X99D3-V2.0/README_EN.md), images `ZXD3V2ZH.ROM` / `ZXD3V2ZH_8M.bin`
- Board: KOENAO ZX-X99D3 V2.0 (`$FID = JX9D3205`, 2026-09-17 stock release, SIO `NCT6796D`)
- Download: [8MB image][ZXD3V2-8M] · [16MB image][ZXD3V2-16M] · [Flash Kit][ZXD3V2-KIT] (✅ community-tested)
- Base: stock `JX9D3205.bin`; `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (912 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding (`568×151 4bpp` logo)

**Koenao-ZX-X99D3-V2.0-X99D3201** — [`Koenao-ZX-X99D3-V2.0-X99D3201/`](Koenao-ZX-X99D3-V2.0-X99D3201/README_EN.md), images `XD3201ZH.ROM` / `XD3201ZH_8M.bin`
- Board: KOENAO ZX-X99D3 V2.0 (`$FID = X99D3201`, 2025-10-13 stock release, C612 / quad-channel DDR3 / SIO `NCT6796D`)
- Download: [8MB image][XD3201-8M] · [16MB image][XD3201-16M] · [Flash Kit][XD3201-KIT] (⚠️ untested on real hardware)
- Base: user-supplied stock dump `ZX99D3.rom` from [Issue #10](https://github.com/snow930/SnowMod-X99BIOS/issues/10); `0x306F2` removed with `FIT`/`MPDT` preserved, E5 v4 `0x406F1 rev 0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (904 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + dual NVRAM & 4-store defaults synced (incl. `_DEF` variant) + SnowMod branding (`AMITSE` bars + `SnowModBrandDxe`)

**Koenao-X99-EV3-V2.0** — [`Koenao-X99-EV3-V2.0/`](Koenao-X99-EV3-V2.0/README_EN.md), images `EV3V2ZH.ROM` / `EV3V2ZH_8M.bin`
- Board: KOENAO ZX-99EV3 V2.0 (`$FID = 99EV3408`, 2024-08-29 stock release, SIO `NCT5532D`)
- Download: [8MB image][EV3V2-8M] · [16MB image][EV3V2-16M] · [Flash Kit][EV3V2-KIT] (⚠️ untested on real hardware)
- Base: stock `ZX-99EV3_V2.0.rom`; `FV_BB` & E5 v4 `0x0B000036` microcode preserved untouched (already free of `0x306F2`)
- ReBAR: stock native `PciBus` (`Setup[0x1D]` / `Setup[0x1E]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (915 glyphs) + `A134C001` v5 (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `Form 0x0081` entry inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + dual NVRAM & 4-store defaults synced (incl. `_DEF` variant) + 3-layer SnowMod branding

**Huananzhi-X99-F8D-V2.0** — [`Huananzhi-X99-F8D-V2.0/`](Huananzhi-X99-F8D-V2.0/README_EN.md), images `F8DV2ZH.ROM` / `F8DV2ZH_8M.bin`
- Board: HUANANZHI X99-F8D V2.0 Dual-Socket (`$FID = X9F8D006`, 2023-03-22 stock `F8DV27.bin`)
- Download: [8MB image][F8DV2-8M] · [16MB image][F8DV2-16M] · [Flash Kit][F8DV2-KIT] (⚠️ untested on real hardware)
- Base: stock `F8DV27.bin` (SMBIOS `HUANANZHI / X99-F8D / V2.7`, preserving stock `GenericSio` / `SioDxeInit` / `RTLG+RTLA` DSDT); `0x306F2` removed with `FIT`/`MPDT` updated, `0x406F1 rev 0x0B000038` preserved
- ReBAR: native `PciBus` ported from same-vendor `F8DV311` (`Setup` `0x7E → 0x7D`, 33 `[rsi+off]` reads relocated & bound to `Setup[0x48] Above 4G Decoding`, no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (916 glyphs) + `A134C001` v5 & `F8dv2MpAll` dual-socket dynamic turbo/undervolt (`IntelSetup=0x17CB`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` patches) + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + `Form 0x0081` inserted with 2,114 `$SPF` offsets shifted + 4-store defaults synced (preserving `Setup[0x73] Lan Wake up Control = Enabled`, disabling DMI ASPM/RP L1 Substates/C3/C6, incl. `_DEF` variant) + 3-layer SnowMod branding

**Yingjie-ZX-X99D3M-V2.1** — [`Yingjie-ZX-X99D3M-V2.1/`](Yingjie-ZX-X99D3M-V2.1/README_EN.md), images `YJD3MZH.ROM` / `YJD3MZH_8M.bin`
- Board: YINGJIE ZX-X99D3M V2.1 (`$FID = 9D3MR202`, 2026-01-29, 8-series ME `9.1.37.1002`, quad-channel DDR3)
- Download: [8MB image][YJD3M-8M] · [16MB image][YJD3M-16M] · [Flash Kit][YJD3M-KIT] (⚠️ untested on real hardware)
- Base: user-submitted stock 16 MB dump `yijieX99D3MBIOS.rom` from [Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24); wiped 186 dirty NVARs, removed `0x306F2 rev 0x43` with `FIT`/`MPDT` preserved, E5 v4 `0x0B000036` preserved
- ReBAR: stock native `PciBus` (`Setup[0x36]` / `Setup[0x37]`) enabled out-of-the-box (no `ReBarState.exe`)
- Highlights: full Chinese–English reference & annotation UI + SimSun 16px bitmap font (901 glyphs) + `A134C001` v5-C (`IntelSetup=0x17CA`, 3-rail IA/CLR/SA `[-]` undervolt + PCU CSR + 3 `PpmInitialize` `sigB` patches + `A134S3Pei`) + `800×600` Mode 0 video fix + `Form 0x0081` inserted with 2,111 `$SPF` pointers shifted + `0x03F0`/`0x007D`/`0x007E`/`0x0381` unlocked + 4-store defaults synced (incl. `_DEF` variant) + SnowMod branding

</details>

<!-- Release download links -->
[V3R-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R_8M.bin
[V3R-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/TFZH_V3R.ROM
[V3R-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V3R-ReBAR-Native/X99-TF-V3R-flash-kit.zip
[T8-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60_8M.bin
[T8-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/T8ZH_V60.ROM
[T8-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V6.0/X99-T8-V60-flash-kit.zip
[TF60-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60_8M.bin
[TF60-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/TFZH_V60.ROM
[TF60-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V6.0/X99-TF-V60-flash-kit.zip
[AD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH_8M.bin
[AD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/AD3ZH.ROM
[AD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V4.4/X99-AD3-flash-kit.zip
[XD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH_8M.bin
[XD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/XD3ZH.ROM
[XD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-XD3-V2.11/X99-XD3-flash-kit.zip
[2D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH_8M.bin
[2D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/2D3ZH.ROM
[2D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-2D3-V1.02/X99-2D3-flash-kit.zip
[DD31-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH_8M.bin
[DD31-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/DD31ZH.ROM
[DD31-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD31-V1.1/X99-DD31-flash-kit.zip
[DD41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH_8M.bin
[DD41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/DD41ZH.ROM
[DD41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-DD41-V1.0/X99-DD41-flash-kit.zip
[PF7-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH_8M.bin
[PF7-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/PF7ZH.ROM
[PF7-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-PF7-2021.06/X99-PF7-flash-kit.zip
[YF3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH_8M.bin
[YF3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/YF3ZH.ROM
[YF3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip
[X99M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH_8M.bin
[X99M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99MZH.ROM
[X99M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V5.X/X99M-PLUS-D4-flash-kit.zip
[X99MD3-V40-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40_8M.bin
[X99MD3-V40-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99MD3ZH_V40.ROM
[X99MD3-V40-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.0/X99M-PLUS-D3-V4.0-flash-kit.zip
[X99MD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH_8M.bin
[X99MD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99MD3ZH.ROM
[X99MD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D3-V4.1/X99M-PLUS-D3-flash-kit.zip
[8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH_8M.bin
[8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/8D3ZH.ROM
[8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8D3-2.5G/X99-8D3-2.5G-flash-kit.zip
[TID3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH_8M.bin
[TID3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/TID3ZH.ROM
[TID3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TI-D3-PLUS/X99-TI-D3-PLUS-flash-kit.zip
[MGD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH_8M.bin
[MGD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/MGD3ZH.ROM
[MGD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D3-ARGB/X99M-GAMING-D3-ARGB-flash-kit.zip
[D4M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH_8M.bin
[D4M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/D4M4ZH.ROM
[D4M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D4M4-V1.13/X99-D4M4-flash-kit.zip
[EV3V123-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH_8M.bin
[EV3V123-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/EV3V123ZH.ROM
[EV3V123-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip
[EV3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH_8M.bin
[EV3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/EV3ZH.ROM
[EV3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.51/X99-EV3-flash-kit.zip
[BD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH_8M.bin
[BD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/BD3ZH.ROM
[BD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-BD3/X99-BD3-flash-kit.zip
[QD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH_8M.bin
[QD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/QD4ZH.ROM
[QD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-QD4-V1.0/X99-QD4-flash-kit.zip
[P8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH_8M.bin
[P8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/P8D3ZH.ROM
[P8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P8D3/X99-P8D3-flash-kit.zip
[D3M4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH_8M.bin
[D3M4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/D3M4ZH.ROM
[D3M4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D3M4/X99-D3M4-flash-kit.zip
[JS8D3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH_8M.bin
[JS8D3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/JS8D3ZH.ROM
[JS8D3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-8D3/Jingsha-X99-8D3-flash-kit.zip
[D8I-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH_8M.bin
[D8I-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/D8IZH.ROM
[D8I-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-D8I-PLUS/X99-D8I-PLUS-flash-kit.zip
[F8V50-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50_8M.bin
[F8V50-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/F8ZH_V50.ROM
[F8V50-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8-V5.0/X99-F8-V5.0-flash-kit.zip
[KBUD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/KBUD4ZH_8M.bin
[KBUD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D4/Kingbox-X99-Ultra-D4-flash-kit.zip
[KBD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/KBD3ZH_8M.bin
[KBD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Kingbox-X99-Ultra-D3/Kingbox-X99-Ultra-D3-flash-kit.zip
[X99ED3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH_8M.bin
[X99ED3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/X99ED3ZH.ROM
[X99ED3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Soyo-X99E-D3/Soyo-X99E-D3-flash-kit.zip
[CD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH_8M.bin
[CD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/CD4ZH.ROM
[CD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-CD4-GAMING/X99-CD4-GAMING-flash-kit.zip
[AD3V3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH_8M.bin
[AD3V3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/AD3V3ZH.ROM
[AD3V3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD3-V3.0/X99-AD3-V3.0-flash-kit.zip
[AD4V23-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH_8M.bin
[AD4V23-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/AD4V23ZH.ROM
[AD4V23-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip
[MD4V41-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH_8M.bin
[MD4V41-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/MD4V41ZH.ROM
[MD4V41-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-PLUS-D4-V4.1/X99M-PLUS-D4-V4.1-flash-kit.zip
[AXP3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH_8M.bin
[AXP3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/AXP3ZH.ROM
[AXP3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-P3-V5.23/X99-P3-V5.23-flash-kit.zip
[AXDM3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH_8M.bin
[AXDM3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/AXDM3ZH.ROM
[AXDM3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-DM3-V3.2/X99M-DM3-V3.2-flash-kit.zip
[K9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH_8M.bin
[K9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/K9D4ZH.ROM
[K9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-X99-K9/Juxieshi-X99-K9-flash-kit.zip
[FX9D4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH_8M.bin
[FX9D4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/FX9D4ZH.ROM
[FX9D4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Juxieshi-F-X9D-D4/Juxieshi-F-X9D-D4-flash-kit.zip
[D3MAX-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH_8M.bin
[D3MAX-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/D3MAXZH.ROM
[D3MAX-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99-D3MAX/Aigo-X99-D3MAX-flash-kit.zip
[T8V20-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH_8M.bin
[T8V20-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/T8V20ZH.ROM
[T8V20-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-T8-V2.0/X99-T8-V2.0-flash-kit.zip
[MGD4-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH_8M.bin
[MGD4-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/MGD4ZH.ROM
[MGD4-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-GAMING-D4/X99M-GAMING-D4-flash-kit.zip
[MHD3-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH_8M.bin
[MHD3-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/MHD3ZH.ROM
[MHD3-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99M-H-D3/X99M-H-D3-flash-kit.zip
[JSV10-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH_8M.bin
[JSV10-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/JSV10ZH.ROM
[JSV10-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Jingsha-X99-V1.0/Jingsha-X99-V1.0-flash-kit.zip
[A3V12-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH_8M.bin
[A3V12-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/A3V12ZH.ROM
[A3V12-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Angxun-X99-A3-V1.2/Angxun-X99-A3-V1.2-flash-kit.zip
[ZXD3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH_8M.bin
[ZXD3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/ZXD3V2ZH.ROM
[ZXD3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0/Koenao-ZX-X99D3-V2.0-flash-kit.zip
[XD3201-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH_8M.bin
[XD3201-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/XD3201ZH.ROM
[XD3201-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V2.0-X99D3201/Koenao-ZX-X99D3-V2.0-X99D3201-flash-kit.zip
[EV3V2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH_8M.bin
[EV3V2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/EV3V2ZH.ROM
[EV3V2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-X99-EV3-V2.0/Koenao-X99-EV3-V2.0-flash-kit.zip
[F8DV2-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH_8M.bin
[F8DV2-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/F8DV2ZH.ROM
[F8DV2-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Huananzhi-X99-F8D-V2.0/Huananzhi-X99-F8D-V2.0-flash-kit.zip
[YJD3M-8M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH_8M.bin
[YJD3M-16M]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/YJD3MZH.ROM
[YJD3M-KIT]: https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip

---

## 🧭 Complete Setup & Tuning Workflow (Flash BIOS → Undervolt/OC → Microcode Bypass → Stability Test)

<a id="step-1-flash"></a>

### Step 1 | Verify Board, Flash BIOS & Clear CMOS

1. **Verify hardware & revision**: Click your motherboard model in the table above to confirm **PCB silk-screen revision, memory type (DDR3/DDR4), single/dual-socket layout, and `$FID`**. Never cross-flash blindly by listing name.
2. **Pick the right variant**:
   - **`[1]` Sweet-Spot Primary Build** (default for most users): Ships with pure UEFI (CSM disabled), native ReBAR, and C2 stability defaults — ideal for modern UEFI-GOP GPUs with GPT UEFI OS installs.
   - **`[2]` Stock-Defaults Companion Build (`*_DEF`)**: Retains 100% of modded features (dynamic turbo, 3-domain undervolt, native ReBAR engine) while keeping factory BIOS defaults (CSM enabled, Above 4G/ReBAR disabled) for **non-GOP legacy/mining GPUs or Legacy MBR OS drives**.
3. **Flash as Administrator**: Extract `*-flash-kit.zip` to a **short ASCII path** (e.g. `D:\X99_BIOS\`), **right-click `*_BIOS_ONLY.bat` → Run as Administrator** (flashes only the 8 MB BIOS region with auto-backup and SHA-256 read-back verification, preserving stock IFD/ME/MAC; use `*_FULL.bat` only when a full 16 MB flash is required).
4. **Clear CMOS / Load Defaults**: After flashing, power off and clear CMOS (battery removal or jumper), or boot into BIOS and execute **`Load Optimized Defaults`** → Save & Exit to purge stale NVRAM entries.

<a id="step-2-bios-tuning"></a>

### Step 2 | BIOS Undervolting, Power Limits, Time Window & SVID

> [!IMPORTANT]
> **Why does stock SnowMod v5.1 clock lower in FPU stress tests than community "S3 Mod / S3TurboTool" BIOSes?**
> - **Community "S3 Mod / One-Click" packs enable power spoofing by default**: Those packs hardcode fixed undervolts (e.g. `-50/-70 mV`) AND enable **SVID/FIVR power spoofing (`PowerCut`)** out of the box, blinding the CPU's PCU to real current draw so FPU loads bypass factory fused TDP immediately (at the cost of bogus software wattage readings, zero protection for weak/aging VRMs, and unrecoverable boot/OS crashes on tight-silicon CPUs).
> - **SnowMod v5.1 ships with zero-risk safe defaults**: **`0 mV` offset + `PL1/PL2 = 0` (Auto, factory fused TDP `1.0x / 1.2x`) + `PL1 Tau = 1s` + `SVID = Enabled` (no power spoofing)** so all 69 heterogeneous X99 boards POST safely with accurate HWiNFO wattage readings. Hitting the fused TDP wall in FPU right after flashing is expected safe behavior, not a broken turbo unlock.
> - **How to match or exceed S3-mod sustained clocks**: Choose your tier below — **(1) Daily Sweet-Spot**: Undervolt only (lower real temps & higher real clocks with accurate telemetry); **(2) Soft-Limit Unlock**: Undervolt + manual `PL1/PL2` + `Long Dur Time Window = 56s`; **(3) Enthusiast Fused-Wall Bypass** (strong VRM & airflow only): Set `SVID Support` to **`禁用` (Disabled)** to issue the exact same `PowerCut` via `A134C001` — toggleable anytime and cleared by CMOS reset.
> - **Note on `A134S3Pei`**: SnowMod's built-in `A134S3Pei` is a 32-bit PEI **S3 Sleep Resume restorer** (restoring clocks, undervolt, and power limits on wake), NOT `S3TurboTool`.

All SnowMod firmware standardizes the top-level `IntelRCSetup` tab as **`Intel 平台设置`** with **`[Original English Name]`** pinned on the first line of the right-hand Help pane. **Inside `Intel 平台设置`, the overclocking submenu entry itself is labeled `超频功能总开关` (`[OverClocking Feature]`), which opens `超频设置` whose first toggle is also `超频功能总开关`.** Tune in this order: **"Undervolt first → Raise power limits & Tau per VRM capability → Decide on SVID last"**:

| Exact Menu Path (`Intel 平台设置 → ...`) | Default | Recommended Start / Range | Purpose & Safety Notes |
| :--- | :--- | :--- | :--- |
| `超频功能总开关（超频设置） → 超频功能总开关`<br>`[OverClocking Feature]` | **`启用` (Enabled)** | Keep `启用` | Master gate for dynamic all-core turbo & 3-domain undervolt; set `禁用` to revert to stock scheduling for troubleshooting |
| `超频设置 → 处理器核心 (Core) → 核心最大超频倍频`<br>`[Core Max OC Ratio]` | `0` (Auto Max) | `0` or manual cap (e.g. `36`) | `0` unlocks full all-core turbo; enter a lower multiplier anytime for quieter/cooler operation |
| `超频设置 → 处理器核心 (Core) → 核心电压偏移 / 偏移符号`<br>`[Core Voltage Offset]` | `0` (Prefix defaults to **`[+]`** on some boards — **must check!**) | Start **`50` – `65`** / **`[-]`**<br>(`5–110 mV`, `5 mV` steps recommended) | **Highest priority.** Directly cuts real power and heat; **Prefix MUST be `[-]`** (`[+]` is safely skipped by `A134C001`) |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线最大倍频`<br>`[CLR Max OC Ratio]` | `0` (Auto Max) | `0` or `28` / `29` | Stepping down 1–2 bins improves stability with large quad-channel RAM (or `27–28` if bandwidth drops after microcode bypass) |
| `超频设置 → 环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号`<br>`[CLR Voltage Offset]` | `0` (Prefix defaults to **`[+]`** on some boards — **must check!**) | Start **`35` – `45`** / **`[-]`**<br>(`5–110 mV`, `5 mV` steps recommended) | Cache/ring controller tolerates less undervolt than cores; keep `10–20 mV` more conservative than Core |
| `超频设置 → 非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移`<br>`[Uncore Voltage Offset]` | `0` (Prefix defaults to **`[+]`** on some boards — **must check!**) | `0` or **`20` – `30`** / **`[-]`** | Optional; safely skipped if retail stepping locks SA domain; reset to `0` first if high-speed/quad-channel RAM is unstable |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗限制 (PL1) / 短期功耗限制 (PL2)`<br>`[SOCKET RAPL Config]` | **`0`** (Auto, fused TDP `1.0x / 1.2x`) | Keep `0` or set target watts<br>(clamped at **`300W / 350W`**) | Verify **`长期功耗限制手动指定`** (`[Long Pwr Limit Ovrd]`) & **`短期功耗限制启用`** (`[Short Dur Pwr Limit En]`) stay **`启用`** (already default across all 69 boards), then replace `0` with target watts (`160–200W` for modest air cooling) |
| `高级电源管理配置 → CPU 封装 RAPL 配置 → 长期功耗时间窗口`<br>`[Long Dur Time Window]` | **`1`** (`1s`) | **`1–56`** seconds<br>(`56` for sustained full load) | **Raising PL1/PL2 without raising Tau still throttles quickly** (requires `Long Pwr Limit Ovrd = Enabled`); `56s` boosts FPU/AVX2 clocks sharply and heats up fast |
| `超频设置 → SVID / FIVR 供电 → SVID 调压通信支持`<br>`[SVID Support]` | **`启用` (Enabled)** | Daily **`启用`**<br>Bypass fused wall: **`禁用`** | Setting **`禁用`** makes `A134C001` issue PowerCut (`0x8000079A`), masking SVID IMON telemetry to bypass E5 v3 fused TDP (software power readings become inaccurate) |
| `高级电源管理配置 → CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告`<br>`[CPU C State Control]` | `C2` (or `C0/C1`) / `Disabled` / `Disabled` | Keep sweet-spot defaults | Prevents voltage-droop freezes during sudden heavy-to-idle load transitions under deep undervolt |

> [!NOTE]
> **Vendor / Base Firmware Differences Across Boards**
> - **Power Management & RAPL Location**: On most HUANANZHI, JGINYUE, KOENAO, and JINGSHA boards, `高级电源管理配置` sits directly under **`Intel 平台设置`**; a few early bases (e.g., early ANGXUN `X99-XD3`) nest it under `处理器配置` (`[Processor Configuration]`) or name it `电源管理配置`. Use **`[Advanced Power Management Configuration]` / `[SOCKET RAPL Config]`** in the Help pane to locate it.
> - **ReBAR Toggle Variants (`高级 → PCI 子系统设置`)**:
>   - **Dual-switch native bases** (HUANANZHI TF V3R / TF V6.0 / T8 V6.0 / AD3 V3.0, JGINYUE TI D3 PLUS / X99M-PLUS D4 V5.X, ANGXUN XD3 / P3 / A3 V1.2, KOENAO ZX-X99D3 V2.0 / EV3 V2.0, etc.): Expose both `大于 4G 地址解码` (`[Above 4G Decoding]`) and `显存智取支持 (ReBAR)` (`[Re-Size BAR Support]`).
>   - **Single-switch bound native bases** (HUANANZHI AD3 10-phase / QD4 / F8 V5.0 / T8 V2.0, JGINYUE X99M-PLUS D3 V4.0 & V4.1 / D4 V4.1, ANGXUN DD41, KOENAO EV3 V1.51, JINGSHA 8D3 / D8I+, etc.): No separate ReBAR item exists; native ReBAR is bound directly to **`大于 4G 地址解码`**.
>   - **External `ReBarDxe` exceptions**: Only **`KOENAO X99-EV3 V1.23`** and **`HSGM X99-PF7` (non-NATIVE build)** use `ReBarDxe + ReBarState.exe` (re-run the tool in OS after clearing CMOS; `PF7ZH_NATIVE` uses single-switch native ReBAR).
> - **C-States & S3 Resume Defaults**: Most sweet-spot builds default `Package C State limit = C2` (with C3/C6 reports disabled), while a few bases like ANGXUN `X99-XD3` retain stock `C0/C1`. S3-capable boards default `ACPI 睡眠状态` (`高级 → ACPI 电源设置` / `[ACPI Settings]` → `[ACPI Sleep State]`) to `S3 (挂起到内存)`, with `A134S3Pei` restoring turbo, undervolt, and power limits on wake.
> - **Dual-Socket Sync Scope**: Dual-socket boards (HUANANZHI F8D series / T8D V2.4, JGINYUE 8D3, ANGXUN DD31 / DD41, JINGSHA 8D3 / X99 V1.0) share the same BIOS menu — **configure once in BIOS** and `*MpAll` syncs **all-core turbo, Dynamic Uncore, IA/CLR/SA undervolts, and PL1/PL2/Tau** to both sockets. **Disabling SVID is not recommended on dual-socket boards** (`*MpAll` does not mirror SVID PowerCut, and `A134S3Pei` executes on Socket 0 only).
> - **Boards Retaining Stock `PpmInitialize`**: HUANANZHI `X99-QD4`, KOENAO `X99D4M4`, and ANGXUN `X99M-DM3 V3.2` retain stock `PpmInitialize` to avoid `1.2 GHz` clock-lock bugs on those bases; verify effective power behavior in HWiNFO inside Windows.

> [!CAUTION]
> **VRM Safety & Zero-Risk Recovery Rules**
> - **Never max out weak VRMs**: On boards with modest VRM phase counts, no direct VRM airflow, or aging MOSFETs, **keep `Long Dur Time Window = 1` and `SVID = Enabled`** (or manually cap `PL1 / PL2` wattage). Never combine `56s` Tau + `SVID = Disabled` for sustained stress loads — doing so risks burning out motherboard VRMs.
> - **Instant recovery from aggressive settings**: All undervolt, ratio, power, and SVID settings are read from NVRAM at boot; if aggressive values fail to POST, **power off and clear CMOS (battery or jumper) to recover immediately** without reflashing or using a programmer.

<a id="step-3-windows-microcode"></a>

### Step 3 | Windows Microcode Bypass (Required for E5 v3)

> [!WARNING]
> Even after removing `0x306F2` from BIOS, Windows dynamically loads newer Haswell-EP microcode on boot via `System32\mcupdate_GenuineIntel.dll`, disabling E5 v3 all-core turbo and OC Mailbox undervolting inside the OS. **E5 v4 (Broadwell-EP) users should skip this step.**

1. In Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** in your board folder → **Run as Administrator**.
2. Press **`Y`** when prompted. The script safely overlays `mcupdate_GenuineIntel.dll` in-place with Microsoft WHQL-signed `mcupdate_AuthenticAMD.dll`, creates dual backups, and preserves `TrustedInstaller` ownership (press **`R`** anytime to restore losslessly).
3. **Reboot Windows** for the bypass to take effect. **NEVER manually delete or rename `mcupdate_GenuineIntel.dll`** — doing so triggers a BSOD boot-repair loop on Win11 24H2 / 25H2.

<a id="step-4-stress-test"></a>

### Step 4 | Verification & Full-Load / Idle Stability Testing

1. **Verify all 4 baseline checks in Windows**:
   - Run [`SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat) as Administrator (or inspect via CPU-Z / HWiNFO64 / GPU-Z) to confirm:
     1. **Microcode bypass active**: `mcupdate` bypass enabled and CPU microcode revision remains `0x0` (not overwritten by OS);
     2. **All-core turbo active**: HWiNFO / CPU-Z reports expected multi-core turbo multipliers under load;
     3. **Undervolt applied**: `*A134D` / `*Dig` diagnostic flags look clean and HWiNFO shows `IA / Ring / SA Voltage Offset`;
     4. **ReBAR status**: GPU-Z shows `Resizable BAR: Enabled` (expected `Disabled` on `_DEF` builds or non-ReBAR GPUs).
2. **Full-load stress testing (thermals, VRM & sustained clocks)**:
   - Run **Cinebench R23 Multi-Core** (10 min), followed by **AIDA64 Stress FPU** (15–30 min).
   - Monitor **CPU package temps, motherboard VRM heatsink temperature/airflow, and sustained all-core frequencies**; if VRMs run too hot or throttle, lower `PL1/PL2`, shorten `Long Dur Time Window`, or re-enable `SVID Support`.
3. **Idle / transient / S3 sleep testing (most common X99 undervolt failure point)**:
   - **X99 undervolts often pass FPU stress tests yet freeze or reboot during idle, browser launches, or sudden load drops.** Use the PC normally for several hours across idle, light browsing, heavy switching, and S3 sleep/wake cycles (on S3-enabled boards), verifying **`Windows Hardware Errors (WHEA)` stays `0`** in HWiNFO.
   - If you hit a freeze, BSOD, or WHEA error, return to BIOS and **back off Core / CLR undervolt by `5–10 mV`** (e.g. `-65 mV → -55 mV`) and re-test.
4. **Submit a check-in**: Once verified stable, copy the anonymized summary from `SNOWMOD_DIAG.bat` and click **Check-in** in the table above to share your results.

---

### ⚠️ Notes & Warnings

> [!CAUTION]
> **1. Board Revision, PCB Markings & `$FID` Compatibility (Applies to All X99 Boards)**
> Chinese X99 motherboards with the same model name often change VRM PWMs, Super-I/O chips, LAN controllers, chipsets (C612 / X99 / B85 / H81 / Q87), or memory types (DDR3 / DDR4) across production revisions. **Before flashing, always verify your exact PCB silk-screen model & revision, memory type (DDR3 vs. DDR4), single vs. dual-socket layout, and stock `$FID` / BIOS date** — never cross-flash blindly by listing name:
> - **Incompatible hardware revisions under the same name**: e.g., HUANANZHI `X99-TF` (`V1/V2/V3` are generally compatible within the same generation, but must NEVER cross-flash with `V6.0`), `X99-T8` (`V2.0` vs. `V6.0`), and `X99-AD3` (10-phase `V1/V2` vs. 6-phase `V3.0`); KOENAO `X99-EV3` (`V1.23` / `V1.51` / `V2.0` use distinct bases) and `ZX-X99D3 V2.0` (distinguish `X99D3201` batches); JGINYUE `X99M-PLUS` (strictly separate `D3` vs. `D4` and `V3.1-V4.0` / `V4.1-V4.2` / `V5.X`).
> - **Different models sharing the same `$FID`**: Some same-vendor boards share an identical `$FID` (e.g., `G3X99916` on `F8 V5.0 / T8 V2.0 / TF V3.0`; `HN368001` on `T8 V6.0 / TF V6.0`; `X9MP2009` on JGINYUE `X99M-PLUS D3 V4.1 / D4 V4.1`). Always verify against the physical PCB silk-screen and each board directory's README.
>
> **2. Flashing & Backup Best Practices**
> - Flashing custom BIOS firmware carries inherent risk. **Always back up your original SPI flash first**; for `⚠️ Untested` boards, having an external SPI programmer (e.g., CH341A) on hand is strongly recommended.
> - **Across all models, prefer `*_BIOS_ONLY.bat` in the matching board directory** (flashes only the 8 MB BIOS region while preserving IFD / Intel ME / MAC, with read-only environment pre-check, 8 MB partition guard, and SHA-256 read-back verification). Clear CMOS or load Optimized Defaults in BIOS after cross-version upgrades.
>
> **3. ⚡ v5.1 Power Limit Defaults & VRM Safety Warning (Mandatory Read)**
> - `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher all-core clocks during single FPU / AVX2 stress tests, you must manually raise BOTH the power limits (PL1 / PL2 wattage, up to `300W / 350W`) AND the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS.** However, on X99 motherboards with weak VRM cooling, no direct VRM airflow, or aging MOSFETs, NEVER blindly raise wattage/Tau or disable SVID for prolonged stress testing — doing so risks overheating or burning out the motherboard VRM! Air-cooled or older/budget boards should keep the default `Auto` / `1 s` Tau window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### 🖥️ GPU Resizable BAR & Pure UEFI (CSM Disabled) Compatibility

> **Which Build Should You Flash?**:
> - **GPU confirmed to support UEFI GOP (with GPT pure-UEFI OS boot)**: Flash the **default primary build** directly (ships ready with pure UEFI, native ReBAR, and tuned defaults).
> - **GPU lacks UEFI GOP (legacy/mining cards), OS uses Legacy MBR, or you are unsure about your GPU/boot setup**: **Prefer the "Stock Defaults Preserved" `_DEF` companion build** (`*_DEF.ROM` / `*_DEF_8M.bin`, keeping stock CSM and factory defaults) to guarantee safe POST first, then adjust settings manually in BIOS as needed.

If you encounter **no display / black screen at boot** or **GPU-Z reports Resizable BAR disabled**, check the two tables below before assuming a motherboard BIOS issue:

#### 1. Which GPUs Do NOT Support Resizable BAR?

> **Hard Prerequisites**: Resizable BAR requires **`CSM = Disabled`** + **`Above 4G Decoding = Enabled`** + **GPT pure-UEFI boot** + **GPU hardware & VBIOS support**. **If you manually enable CSM in BIOS, GPU-Z will always report `Resizable BAR: Disabled`** (click the `Resizable BAR` value in GPU-Z to inspect which requirement shows `No`).

| Vendor | Typical Models & Notes | Status |
| :--- | :--- | :--- |
| **NVIDIA** | **RTX 20 series and all older GPUs** (Turing `RTX 20xx / GTX 16xx`, Pascal `GTX 10xx`, Maxwell `GTX 9xx`, etc.); **mining / compute cards** (such as **CMP 30HX / 40HX / 50HX**, `P106 / P104 / P102`, `Tesla P40 / M40`, etc.) — their VBIOS lacks ReBAR capability, so GPU-Z reports a BIOS/VBIOS limitation | ❌ Unsupported |
| **NVIDIA** | **Early launch RTX 30 series cards** (certain early RTX 3060 Ti / 3070 / 3080 / 3090 units) require an official vendor VBIOS update; **RTX 3060 / 40 / 50 series** support ReBAR out of the box | ⚠️ VBIOS Update Needed |
| **AMD** | **RX 6000 / 7000 / 9000 series (RDNA 2+)** have full native support; **RX 5000 series (RDNA 1)** requires recent drivers and VBIOS | ✅ Native Support |
| **AMD** | **RX 400 / 500 series (Polaris, e.g. RX 580) & Vega** depend on vendor VBIOS (some retail cards work; many mining VBIOS mods do not); **R9 300 / HD 7000 and older** are unsupported | ⚠️ Card-Dependent / Unsupported |
| **Intel** | **Arc A / B series** natively support ReBAR and rely heavily on it for performance | ✅ Strongly Recommended |

#### 2. Which GPUs / Setups Often Boot to a Black Screen with CSM Disabled?

| Scenario | Typical Examples | Cause | Recommended Action |
| :--- | :--- | :--- | :--- |
| **Legacy GPUs without UEFI GOP** | GTX 600 / early GTX 700 (e.g. GTX 650/660/760), early HD 7000 / R7 / R9 | Legacy-only VBIOS has no UEFI GOP output when CSM is disabled | Flash the **`_DEF` companion build** (stock defaults preserved), or enable `CSM Support` in the primary build (and disable `Above 4G Decoding` if needed), or flash a GOP-enabled VBIOS |
| **Mining / Modded-VBIOS GPUs** | **CMP 30HX / 40HX / 50HX**, `P106 / P104`, RX 470/570/580/590 with mining/modded VBIOS | Missing, stripped, or broken UEFI GOP module (many compute/mining cards have no display outputs) | Flash the **`_DEF` companion build**, or enable `CSM Support` to POST, or pair with a UEFI GOP display card; note that enabling CSM automatically disables ReBAR |
| **Mixed Dual-GPU (Display GPU + Compute Card)** | **AMD display GPU + CMP 40HX / P104 compute card** | If the compute card is in the primary PCIe x16 slot (initialized first), pure UEFI with CSM disabled may fail to find GOP output and boot to a black screen; once booted, GPU-Z showing **ReBAR `Enabled` on the AMD display GPU while the 40HX reports disabled due to BIOS** is normal | **Place the UEFI-GOP display GPU in the primary PCIe x16 slot and the 40HX/compute card in a secondary slot**; the 40HX warning is caused by the 40HX VBIOS itself lacking ReBAR, not a motherboard BIOS bug |
| **Older NVIDIA DP Firmware** | GTX 700 / 900 / 10 series (Maxwell / Pascal) and a few early 20-series cards over **DisplayPort 1.3/1.4** | Black screen over DP with CSM disabled (no BIOS logo), while **HDMI works** | Boot via **HDMI / DVI**, run NVIDIA's official [DisplayPort Firmware Update Tool](https://www.nvidia.com/en-us/drivers/nv-uefi-update-x64/), then switch back to DP; see the [portal troubleshooting guide](https://snow930.github.io/guides/04-troubleshooting-recovery/) for full steps |
| **Legacy MBR OS Drive** | Windows installation migrated from Legacy BIOS + MBR | No UEFI boot entry exists when CSM is disabled | Flash the **`_DEF` companion build** to keep stock boot compatibility; or boot with CSM enabled, convert the disk losslessly using Windows `mbr2gpt`, then disable CSM |

> **Tip**: In short, **flash the default primary build if your GPU supports UEFI; if your GPU lacks UEFI support or you are unsure of your hardware/boot setup, flash the "Stock Defaults Preserved" `_DEF` companion build (`*_DEF.ROM` / `*_DEF_8M.bin`) first and adjust settings manually in BIOS**. If you already flashed the primary build and get a black screen, try **switching to HDMI** (or moving the GOP display GPU to the primary slot in dual-GPU setups), or enable `CSM Support` in BIOS.

> [!WARNING]
> **Prevent Garbled Chinese BIOS Text (Read if using `_DEF` or enabling CSM)**: **Never enable `Above 4G Decoding` while `Video = Legacy`**! Enabling `CSM + Video = Legacy + Above 4G` together maps modern GPUs' 64-bit VRAM BAR above 4 GB, causing Legacy VBE initialization to fail and fall back to 80×25 plain text mode (turning the localized Chinese BIOS UI into full-screen garbled characters). If your modern UEFI-GOP GPU needs 4G/ReBAR, flash the Sweet-Spot primary build and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep `Above 4G Decoding` disabled under `_DEF`. If garbled text has already occurred, power off and clear CMOS to recover.

---

## ❤️ Support This Project

If this project has been useful to you, you may optionally support its continued development. Contributions help with firmware research, hardware testing, compatibility verification, bilingual documentation, and maintenance.

<p align="center"><a href="https://afdian.com/a/snow930"><img src="https://img.shields.io/badge/Afdian-Support-946CE6?style=for-the-badge" alt="Afdian"/></a></p>

### WeChat Pay

<p align="center"><img src="assets/support/wechat.png" width="260" alt="WeChat Pay donation QR code"/></p>
<p align="center"><sub>Scan to support voluntarily</sub></p>

**All BIOS files and project resources remain freely accessible. Donations are entirely voluntary and do not grant additional downloads, support guarantees, or special privileges.**

Details: [docs/SUPPORT.md](docs/SUPPORT.md).
