# Changelog

> 中文更新记录: [CHANGELOG.md](CHANGELOG.md) ｜ Portal: [Release Changelog ↗](https://snow930.github.io/changelog/) ｜ Convergence Matrix: [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)

Because each motherboard's one-click flash kit (`*-flash-kit.zip`) is updated in-place under its Release tag, this file tracks **new board additions**, **core firmware fixes & improvements**, **verification status updates**, and **whether existing users need to re-flash** in reverse chronological order.

---

## 2026-12-16

### 🆕 Batch Added 3 Motherboards (Issues #42 / #55 / #57, 69 Boards Total)

* **New boards (all built on `SnowMod v5.1`, `A134C001 v5.1`, 3-site `PpmInitialize` patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden menu unlocks, 4-way default sync, `SimSun 16px` 0-missing-glyph bilingual UI while `T8V70EN*` keeps stock pure-English UI & font, and `_DEF` stock-defaults variants)**:
  * **[HUANANZHI X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README_EN.md)** (Issue #42, `$FID = HN368206`, `2026-09-11` DDR3, non-C612 `ME 9.1.40.1000` family, `NCT6796D`, `FV[0]`/`FV[1]` dirty NVAR cleanup, S3 + `Other PCI devices = UEFI` enabled on Sweet-Spot, **plus bundled pure-English companion images `T8V70EN*` with interactive `[1/2/3/4]` flasher menu**);
  * **[JGINYUE X99-8D4/2.5G Dual-Socket V1.41](Jingyue-X99-8D4-2.5G-V1.41/README_EN.md)** (Issue #55, `$FID = J9984402`, `2024-09-19` DDR4 8-slot dual-socket, genuine C612 `SPS`, `NCT5532D`, cleanly rebuilt on official "mass-production BIOS", `0x306F2` cleanup preserving `FIT`/`MPDT`, `Jy8d4MpAll` dual-socket sync, stock `Setup` lacks S3);
  * **[JUXIESHI MACHINIST X99-V9S](Juxieshi-X99-V9S/README_EN.md)** (Issue #57, `$FID = G796K010`, `2025-09-05` DDR4, non-C612 `ME 9.1.40.1000` family, `FV[0]`/`FV[1]` dirty NVAR cleanup, `0x306F2` cleanup preserving `FIT`/`MPDT`, S3 resume preserved).

## 2026-12-15

### 🐛 JINGSHA `Jingsha-X99-D8I-PLUS` `v5.4`: Complete FV1 NVRAM default tail sync

* **JINGSHA `Jingsha-X99-D8I-PLUS` `v5.4`** ([README](Jingsha-X99-D8I-PLUS/README_EN.md)): Fixes the v5.3 NVRAM default sync gap — the `FV[1]` `Setup` (5 B) / `IntelSetup` (25 B) tails were still stock values (`CSM=Enabled`, `Above4G=Disabled`, `Video=Legacy`) while `FV[0]` and both `StdDefaults` were sweet-spot values, causing boot options to reappear after Restore Defaults but vanish after saving a setting. `v5.4` syncs both FV1 tails to their respective `StdDefaults` (`_DEF` = stock defaults) and bumps the version string to `SnowMod-JSD8I-v5.4` / date `12/15/2026`; all 4 images (16MB+8MB) rebuilt. **v5.3 users should re-flash v5.4 and clear CMOS.** (pending feedback)

### 🆕 Batch Added 2 Dual-Socket C612 Motherboards (66 Boards Total)

* **New boards (both built on `SnowMod v5.1`, `A134C001 v5.1` + `*MpAll` dual-socket sync, 3-site `PpmInitialize` patch, `A134S3Pei`, ported `X99-F8D V2.0` native `PciBus` ReBAR, `0x306F2` microcode cleanup with `FIT`/`MPDT` preserved, `Form 0x0081` & `$SPF` sync, WOL preserved, `SimSun 16px` 921-glyph 0-missing bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[HUANANZHI X99-F8D PLUS V1.2 Dual-Socket](Huananzhi-X99-F8D-PLUS-V1.2/README_EN.md)** (`$FID = X9F8P003`, `2022-12-10` DDR4, C612 `SPS 3.1.3.72`, dual Realtek GbE, `F8dp12MpAll`, stock S3 preserved);
  * **[HUANANZHI X99-T8D V2.4 Dual-Socket](Huananzhi-X99-T8D-V2.4/README_EN.md)** (`$FID = X9T8D003`, `2022-07-12` DDR3, C612 `SPS 3.1.3.72`, expanded `Platform` `.rsrc` slack for `Form 0x0081`, S3 enabled on Sweet-Spot, `T8d24MpAll`).

### 🆕 Batch Added 4 Single-Socket Motherboards with Ported Native ReBAR (64 Boards Total)

* **New boards (all built on `SnowMod v5.1` with `capstone`-relocated native `PciBus` ReBAR ported from `X99-TF V3R`, `0x306F2` microcode cleanup & `MPDT`/`FIT` maintenance, 3-site `PpmInitialize` patch, `A134S3Pei`, `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[HSGM X99-S680](HSGM-X99-S680/README_EN.md)** (`$FID = FLX99011`, `2022-05-07` DDR3, ME `9.1.37.1002`, dirty NVAR cleanup, `Setup=0x72` native ReBAR + S3 resume);
  * **[KOENAO ZX-X99D3T V1.01](Koenao-ZX-X99D3T-V1.01/README_EN.md)** (`$FID = X993T001`, `2020-07-02` DDR3, ME `9.1.37.1002`, dirty NVAR cleanup, `640×480 → 800×600` Mode 0 fix, `Form 0x0081` added, lacks stock S3);
  * **[KOENAO ZX-X99D3 V1.2](Koenao-ZX-X99D3-V1.2/README_EN.md)** (`$FID = KLX99109`, `2020-12-23` DDR3, **8MB pure BIOS Region `-bios` flash ONLY**, dirty NVAR cleanup, `800×600` fix, expanded `Platform` `.rsrc` slack for `Form 0x0081`, lacks stock S3);
  * **[HUANANZHI X99-TF V1.0](Huananzhi-X99-TF-V1.0/README_EN.md)** (`$FID = G3X99016`, `2021-10-01`, QQ-group `tfjix30.bin`, stripped `XFMod` & repaired broken 2021 `FIT[3]`/`FIT[4]`, `Form 0x0081` added, S3 resume).

### 🆕 Batch Added 6 Native-ReBAR Single-Socket Motherboards (60 Boards Total)

* **New boards (all built on `SnowMod v5.1` with stock native `PciBus` ReBAR, `0x306F2` microcode cleanup + `MPDT`/`FIT` preservation, 3-site `PpmInitialize` patch, zero-shift `FV_MAIN` `PAD` packing, `SimSun 16px` 0-missing-glyph bilingual UI, and `_DEF` stock-defaults variants)**:
  * **[JGINYUE X99M-PLUS D3 V5.1](Jingyue-X99M-PLUS-D3-V5.1/README_EN.md)** (`$FID = X9MP2014`, `2024-01-17` DDR3, ME `9.1.30.1008`; shares `$FID` with DDR4 `D4-V5.X` — separate directory preserving D3 SMBIOS and cross-flash warning; lacks stock S3 modules);
  * **[ANGXUN X99-DS4 V1.6](Angxun-X99-DS4-V1.6/README_EN.md)** (`$FID = X9DS4006`, `2025-11-17` DDR4, ME `9.1.30.1008` + `A134S3Pei`);
  * **[ANGXUN X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README_EN.md)** (`$FID = X9DS3009`, `2026-06-30` DDR3, ME `9.1.30.1008` + `A134S3Pei`);
  * **[JGINYUE X99M-PLUS V1.0](Jingyue-X99M-PLUS-V1.0/README_EN.md)** (`$FID = X9MPS002`, `2023-11-27`, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`);
  * **[MACHINIST X99-K9-D3 V1.0](Juxieshi-X99-K9-D3/README_EN.md)** (`$FID = X9XK9007`, `2023-12-25` DDR3, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`);
  * **[HUANANZHI X99-4MT PLUS V1.0](Huananzhi-X99-4MT-PLUS-V1.0/README_EN.md)** (`$FID = X94TP001`, `2024-12-26` DDR3, genuine C612 `SPS 3.1.3.72` + `A134S3Pei`).

### ✅ Community Check-in: HUANANZHI `Huananzhi-X99-BD3` Promoted to `✅ Community-tested`

* **HUANANZHI `Huananzhi-X99-BD3` promoted to `✅ Community-tested`** ([README](Huananzhi-X99-BD3/README_EN.md)): GitHub user [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) check-in (`2666v3` + DDR3 1600 16GB×4 + GTX 1080, Windows 10 Pro UEFI, Sweet-Spot Default): booted normally, all-core 3.5 GHz, IA -70 mV / CLR -20 mV / SA 0 mV; GPU-Z Resizable BAR not enabled (GTX 1080 does not support ReBAR).
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### 🐛 KOENAO `Koenao-X99-EV3-V1.23` `v5.3` Full Hidden Power-Management Menu Unlock & Sweet-Spot Default `Power Technology = Custom` (Issue #2 Follow-up)

* **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)):
  * **9 In-Place `Platform` IFR Unlocks (Zero IFR Length Change, `$SPF` Pointers Remain Valid)**: Unlocked all 1–24 core `XE Ratio Limit` ratios, 6 `CPU - Advanced Power Management Tuning` submenus (including `Program PowerCTL_MSR` and `Program PP0_CURT_CFG_CTRL_MSR`; entering `2048` as the MSR `0x601` current limit removes the ICC limit), `CPU C State Control` / `CPU T State Control`, `CPU C State` switch & `Enhanced Halt State (C1E)`, `CPU Thermal Management`, `CPU PM Tuning`, `Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim`, `Uncore (SA Voltage)`, and `SVID/FIVR`;
  * **Sweet-Spot 4-Store Default Sync for `Power Technology = Custom (2)`**: Updated `IntelSetup[0x135A]` to `2` across `Platform` IFR (`OneOfOption Value=2 Default`), `FV[0]/FV[1] StdDefaults` plus the active `FV[1] IntelSetup` tail node, `9221315B`, and `AMITSE $SPF` (`DefaultId=0`, keeping `MfgDefault=1`); `EV3V123ZH_DEF` keeps the stock default `1` (`Energy Efficient`);
  * **Bumped to `SnowMod-EV3-V123-v5.3`** (`12/15/2026`): Recomputed `Platform` / `SnowModBrandDxe` PE CheckSum and repacked `Platform`, `9221315B`, and `$SPF` LZMA sections (explicit uncompressed size + `Attributes & 0x01`, preserving `Platform` outer `0x13 DXE_DEPEX` and `$SPF` inner `0x18 + 0x15` wrappers); the grown `$SPF` uses `FV[2]` zero-shift in-place `PAD (0xF0)` + tail append with zero untouched stock FFS moved; synced all 4 image hashes and bilingual docs;
  * **Existing `v5.2` users should re-flash and clear CMOS** (`EV3V123ZH_DEF*` also receives the menu unlocks and `v5.3` brand version).

### 🆕 New Board Support: HUANANZHI `Huananzhi-X99-AD4-V2.3` (`$FID = X9AD4010`)

* **HUANANZHI `Huananzhi-X99-AD4-V2.3`** ([README](Huananzhi-X99-AD4-V2.3/README_EN.md)):
  * Built from official `X99_AD4V2.32023-11-20.rar` (`X9AD4010.bin`, `2023-11-21`, genuine Intel C612 server PCH `SPS 3.1.3.72` / `PCHSTRP0 = 0x41209783` / DDR4 / `NCT5532D`, 16MB SPI Flash);
  * Removed Haswell-EP `0x306F2` microcode while preserving E5 v4 `0x0406F1 rev 0x0B000038`, strictly locking `MPDT` at stock `ffs_end - 0x10` and syncing `FIT`;
  * Integrated `SnowMod v5.1`: `A134C001` v5.1 (`IntelSetup = 0x17EC`, `Sm17ECA134D`) + 32-bit XIP `A134S3Pei` in `FV[2]` for S3 resume persistence + 3-site `PpmInitialize` (`sigA`) anti-overwrite patch;
  * Retained stock native `PciBus` ReBAR (disassembly-verified on `Setup[0x48]` / `Setup[0x49]`), unlocked hidden OC/Memory/XE Ratio menus (`Form 0x0081` natively exposed), synced all 4 default stores, and shipped the `_DEF` stock-defaults companion;
  * Packed with strict zero-shift in-place `PAD (0xF0)` in `FV_MAIN`, full bilingual Chinese–English UI + `SimSun 16px` 927-glyph zero-missing font + `SnowModBrandDxe` (`SnowMod-AD4V23-v5.1`), passing `x99_rom_inspect`, `x99_bios_localize`, `audit_dxe_driver`, and `UEFIExtract` (0 warnings); repository expanded to **11 brands / 54 boards**.

### ✅ Community Check-in: JGINYUE `Jingyue-X99-8D3-2.5G` & HUANANZHI `Huananzhi-X99-TF-V6.0` Promoted to `✅ Community-tested` (+ 7 Detail-Line Status Fixes)

* **JGINYUE `Jingyue-X99-8D3-2.5G` promoted to `✅ Community-tested`** ([README](Jingyue-X99-8D3-2.5G/README_EN.md)): Bilibili user `拖延派再快点` reports a successful flash (3060m cannot enable ReBAR; 580 works).
* **HUANANZHI `Huananzhi-X99-TF-V6.0` promoted to `✅ Community-tested`** ([README](Huananzhi-X99-TF-V6.0/README_EN.md)): Bilibili user `義束红杏涩过墙` reports the V6 board works fine.
* Fixed residual `⚠️ untested on real hardware` text in the detail download lines of 7 already-`✅ Community-tested` boards: Jingyue X99M PLUS D3, Koenao X99-D3M4, Jingyue X99M GAMING D3/ARGB, Koenao X99-D4M4, Koenao ZX-X99D3 V2.0, Huananzhi X99-T8 GAMING V6.0, Koenao X99-EV3.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

### ✅ Community Check-in: KINGBOX `Kingbox-X99-Ultra-D3` & MACHINIST `Juxieshi-F-X9D-D4` Promoted to `✅ Community-tested`

* **KINGBOX `Kingbox-X99-Ultra-D3` promoted to `✅ Community-tested`** ([README](Kingbox-X99-Ultra-D3/README_EN.md)): confirmed on real hardware by community users.
* **MACHINIST `Juxieshi-F-X9D-D4` promoted to `✅ Community-tested`** ([README](Juxieshi-F-X9D-D4/README_EN.md)): confirmed on real hardware by community users.
* Verification status only — **no BIOS image changes**; existing users do not need to re-flash.

## 2026-12-14

### 🐛 JINGSHA `Jingsha-X99-D8I-PLUS` `v5.3` POST `79` Fix (Promoted to Verified) & Repo-Wide 3-Board `MPDT` Tail Fix

* **JINGSHA `Jingsha-X99-D8I-PLUS` (`X99-D8I+ / X99-D8I`)** ([README](Jingsha-X99-D8I-PLUS/README_EN.md)):
  * **Fixed POST `79` Boot Hang**: Orthogonal A/B hardware testing against stock base isolated the POST `79` hang to legacy `FV[2]` compaction (shifting 150+ untouched stock modules) and the microcode `MPDT` tail marker drifting off the FFS end (`0xeaa260 → 0xe9ba60`);
  * **Zero-Compaction Rebuild & Real-Hardware Verification**: Rebuilt directly on `bak/Jingsha_X99-D8I-PLUS_orig.rom` using **in-place `PAD (0xF0)` slots (zero untouched `FV[2]` modules moved)**, strictly preserved `MPDT` at `0xeaa260` (`end - 0x10`), and aligned `AMITSE` `DataDirectory[2].Size` (`0x2258 → 0xA609`); full native `PciBus` ReBAR (`Above 4G @ Setup+0x1E`) + `A134C001 v5.1` + `A134S3Pei` + 3-site `PpmInitialize` patch + `SimSun 16px` Chinese–English UI booted cleanly on real hardware, promoting the board to **`✅ Community-tested`**;
  * **Bumped to `SnowMod-JSD8I-v5.3`**: Rebuilt both `D8IZH` and `D8IZH_DEF` (16MB/8MB, 4 images) and fixed the README `Above 4G` offset typo (`0x1D → 0x1E`); **users stuck on POST `79` with older builds should flash the new 16 MB `.ROM` via SPI programmer and clear CMOS**.
* **Repo-Wide 54-Board Microcode `MPDT` Audit & 3-Board Fixes**:
  * **ANGXUN `Angxun-X99-P8D3`** ([README](Angxun-X99-P8D3/README_EN.md)), **HUANANZHI `Huananzhi-X99-F8-V5.0`** ([README](Huananzhi-X99-F8-V5.0/README_EN.md)), & **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md)): Restored shifted `MPDT` markers in microcode FFS `17088572` back to exact stock tail `ffs_end - 0x10` (`0xea6930 → 0xeaed30` / `0xe93700 → 0xe9bb00` / `0xe97210 → 0xe9f610`), updated all 12 images (Sweet-Spot + `_DEF`, 16MB/8MB) and README hashes, bringing the entire 54-board repository to 0 `MPDT` anomalies (`x99_rom_inspect.py verify` + `UEFIExtract` 0 warnings).

### 🐛 HUANANZHI `X99-TF V1.1` Switched to V3R-Compat Architecture & Repo-Wide 5-Board `PciBus` Relocation Fixes

* **HUANANZHI `Huananzhi-X99-TF-V1.1`** ([README](Huananzhi-X99-TF-V1.1/README_EN.md)):
  * Resolved the POST `A6` hang caused by an un-relocated `0x0e778` (`Link Training Timeout` shrunk to `1 uS`) in the transplanted `PciBus` on the legacy 2020-05 (`GHX99014`) base;
  * Switched to a **"Stock V1.1 first 8 MB IFD/ME (`9.1.37.1002` / `PCHSTRP0=0x0020D403`) + hardware-verified `X99-TF V3R (v5.1)` rear 8 MB BIOS"** hybrid architecture (4 images: Sweet-Spot & `_DEF`, 16MB/8MB), bringing 2021 Realtek UEFI UNDI, newer 14.3 KB `Nvme` + `NvmeDynamicSetup`, proven native ReBAR, and `A134C001 v5.1` (`PL1/PL2/Tau` + `SVID=Disabled` 145W fuse-wall bypass); updated `DangerVersionRegex` in the Windows flash script so V1.1 boards already on `V3R/G3X99916` can upgrade cleanly.
* **Repo-Wide 54-Board Transplanted `PciBus` Audit & 5-Board Bug Fixes**:
  * **aigo `Aigo-X99L-D3`** ([README](Aigo-X99L-D3/README_EN.md)) & **HUANANZHI `Huananzhi-X99-8M-T-V1.3`** ([README](Huananzhi-X99-8M-T-V1.3/README_EN.md)): Relocated the missed 16-bit `Link Training Timeout (uS)` read at `0x0e778` (`0x2e → 0x26` / `0x57`) and corrected `SR-IOV` (`0x18` / `0x48`) and `BME DMA` (`0x49`) offsets;
  * **JINGSHA `Jingsha-X99-8D3`** ([README](Jingsha-X99-8D3/README_EN.md)), **JINGSHA `Jingsha-X99-V1.0`** ([README](Jingsha-X99-V1.0/README_EN.md)), & **JINGYUE `Jingyue-X99M-H-D3`** ([README](Jingyue-X99M-H-D3/README_EN.md)): Fixed un-relocated `GetVariable("Setup")` buffer sizes (`0x56 → 0x70` / `0x53 → 0x6c`) that previously caused `EFI_BUFFER_TOO_SMALL` and fell back to hardcoded defaults;
  * All 6 boards (Sweet-Spot + `_DEF`, 16MB + 8MB) passed the 54-board `PciBus` relocation scan (0 issues), `x99_rom_inspect.py verify`, and `UEFIExtract` (0 warnings); **existing users on these boards should re-flash and clear CMOS**.

### 🐛 KOENAO `Koenao-X99-EV3-V1.23` `v5.2` Fix (POST `02` Hang & Missing `IntelRCSetup` Tab · Issue #2)

* **KOENAO `Koenao-X99-EV3-V1.23`** ([README](Koenao-X99-EV3-V1.23/README_EN.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)):
  * **Fixed POST `02` Boot Hang**: Based on `lemp1e`'s real-hardware confirmation on `EV3V123ZH_DIAG_ORIGPCIBUS_DEF.ROM`, restored the stock `PciBus` (`3C1DE39F`, PE32 MD5 `d5d6c8a76e292b80cf8b9d304e527dd0`) instead of the `X99-TF-V6.0` transplant, injected `ReBarDxe` (`A8EE1777`), and bundled `ReBarState.exe` (plus synced `fparts.txt` with `FM25W128`);
  * **Fixed Missing `IntelRCSetup` Tab & Overclocking Menus**: Repaired the 6-byte `0xFF` corruption at `Platform` (`ABBCE13D`) FormPkg `0x163..0x168` (which broke HII FormSet parsing at `OverClocking Feature`) and fixed expression stacks on `Page Policy (0x007D)` / `XE Ratio Limit (0x0381)`, aligned `AMITSE` `DataDirectory[2].Size`, and verified the full FormSet with `ifrextractor`;
  * **Bumped to `SnowMod-EV3-V123-v5.2`**: Rebuilt both `EV3V123ZH` and `EV3V123ZH_DEF` (16MB/8MB, 4 images); **existing `EV3-V1.23` users should re-flash and clear CMOS**.

### ✅ Community Verification & Microcode Toggle Script Title Fixes

* **HUANANZHI `Huananzhi-X99-F8D-PLUS-V1.3` Promoted to `✅ Community-tested`** ([README](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) · [Issue #34](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453)):
  * Verified on real hardware by GitHub user `GaleFu`: dual-socket boot ✅, 38x all-core turbo unlock ✅, native ReBAR variant ✅, normal thermals ✅ (~30x under full load with default `PL = Auto` is normal factory fused-TDP power-limit behavior).
* **KINGBOX `Kingbox-X99-Ultra-D4` Promoted to `✅ Community-tested`** ([README](Kingbox-X99-Ultra-D4/README_EN.md)):
  * Verified on real hardware by Bilibili commenter `蓝雨地` (confirmed working without issues).
* **Fixed `WIN10_11_MCUPDATE_TOGGLE.bat` Window Titles & Banners**:
  * Fixed `Huananzhi-X99-F8D-PLUS-V1.3` showing `X99-F8 V5.0 (G3X99916)` (corrected to `HUANANZHI X99-F8D PLUS V1.3 (X9F8P009)`), and audited/corrected copy-pasted titles and banners in `WIN10_11_MCUPDATE_TOGGLE.bat` across 14 additional boards (`F8D-V2.0`, `Angxun-X99-XD4`, `Jingyue-X99-TITANIUM-D4-V1.21`, `Aigo-X99L-D3`, `Angxun-X99-A3-V1.2`, `Huananzhi-X99-8M-T-V1.3`, `Huananzhi-X99-TF-V1.1`, `Huananzhi-X99-TF-V6.0`, `Jingsha-X99-V1.0`, `Koenao-X99-EV3-V2.0`, `Koenao-ZX-X99D3-V1.5`, `Koenao-ZX-X99D3-V2.0`, `Koenao-ZX-X99D3-V2.0-X99D3201`, and `Yingjie-ZX-X99D3M-V2.1`). **BIOS image binaries are untouched; existing users do not need to re-flash.**

### ✨ 4 New Boards Adapted (Total: 50 → 54 Boards)

* **HUANANZHI `Huananzhi-X99-TF-V1.1`** ([README](Huananzhi-X99-TF-V1.1/README_EN.md)):
  * Built on early `X99-TF V1.1` stock 16 MB `bak/HNX99TF_200525_original_E5C88C6F.bin` (`$FID = GHX99014`, `2020-05-25`, 8-series ME `9.1.37.1002`, `PCHSTRP0 = 0x0020D403`; ⚠️ **NEVER cross-flash with `X99-TF V3.0 (G3X99916)`, `X99-TF V6.0 (HN368001)`, or shared-FID Koenao `EV3 V1.23`**).
  * Removed `0x306F2 rev 0x3D` (keeping E5 v4 `0x0406F1 rev 0x0B00002E` & `FIT`/`MPDT`), integrated `SnowMod v5.1` (`A134C001` v5-C `0x17CB` + `A134S3Pei` S3 resume + 3-site `sigB` `PpmInitialize` patch), transplanted native `PciBus` ReBAR (`SetupSize=0x72`, bound to `Setup[0x3A]`), unlocked `0x03F0`/`0x0381`, synced 4-way defaults (`TF_V11ZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`894` glyphs, 0 missing).
* **HUANANZHI `Huananzhi-X99-8M-T-V1.3`** ([README](Huananzhi-X99-8M-T-V1.3/README_EN.md)):
  * Built on official `X99-8M-T V1.3 22-12-1` stock 16 MB `bak/8MTV13.bin` (`$FID = X98MT005`, `12/01/2022`, ME `9.1.30.1008`, DDR3, `NCT5532D + ALC897`).
  * Removed `0x306F2 rev 0x3D` (keeping E5 v4 `0x0406F1 rev 0x0B000038` & `FIT`/`MPDT`), integrated `SnowMod v5.1` (`A134C001` v5-C `0x17CB` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), transplanted native `PciBus` ReBAR (`SetupSize=0x7D`, bound to `Setup[0x47]`), unlocked dual-gate `0x03F0` and inserted `Form 0x0081` (`$SPF` synced), synced 4-way defaults (`8MTZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`907` glyphs, 0 missing).
* **KOENAO `Koenao-ZX-X99D3-V1.5`** ([README](Koenao-ZX-X99D3-V1.5/README_EN.md)):
  * Built on `ZX-X99D3 V1.5` **8 MB pure BIOS Region** `bak/afuwin.rom` (`$FID = KLX99117`, DDR3; 8M images & `-bios` flash scripts only; ⚠️ **NEVER cross-flash with `ZX-X99D3 V2.0` or YINGJIE `ZX-X99D3M V2.1`**).
  * Rebuilt 1,606 dirty NVARs into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]`, aligned `GraphicsConsole`/`CsmVideo` Mode 0 from `640×480` to `800×600`, removed `0x306F2 rev 0x43` (keeping `0x0406F1 rev 0x0B000036`), integrated `SnowMod v5.1` (`0x17CA`), preserved stock native `PciBus` ReBAR, inserted `Form 0x0081` (`.rsrc` expanded + `$SPF` synced), synced 4-way defaults (`ZXD3V15ZH_8M` + `_DEF`), and built SimSun 16px Chinese–English UI (`887` glyphs, 0 missing).
* **aigo `Aigo-X99L-D3`** ([README](Aigo-X99L-D3/README_EN.md)):
  * Built on `aigo X99L D3 V1.0` stock 16 MB `bak/AGX99111_stock.rom` (`$FID = AGX99111`, 8-series ME `9.1.37.1002`, DDR3; ⚠️ **NEVER cross-flash with C612 `X99-D3MAX`**).
  * Rebuilt 494 dirty NVARs into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]`, removed `0x306F2 rev 0x43` (keeping `0x0406F1 rev 0x0B000036`), integrated `SnowMod v5.1` (`0x17CA`), transplanted native `PciBus` ReBAR (`SetupSize=0x4F`, bound to `Setup[0x17]`), inserted `Form 0x0081` (`.rsrc` expanded + `$SPF` synced), synced 4-way defaults (`X99LD3ZH` + `_DEF`), and built SimSun 16px Chinese–English UI (`887` glyphs, 0 missing).

### ✨ New Board Adapted: `Yingjie-ZX-X99D3M-V2.1` (Total: 49 → 50 Boards, Brands: 10 → 11)

* **YINGJIE `Yingjie-ZX-X99D3M-V2.1`** ([README](Yingjie-ZX-X99D3M-V2.1/README_EN.md) · Issue #24):
  * Built on user-submitted stock 16 MB hardware dump `bak/yijieX99D3MBIOS.rom` (`$FID = 9D3MR202`, `2026-01-29`, 8-series ME `9.1.37.1002`, `PCHSTRP0 = 0x0020D783`, quad-channel DDR3; ⚠️ **NEVER cross-flash with Koenao `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)`**).
  * Rebuilt 186 dirty NVARs in live-dumped `FV[0]` into a clean single-`StdDefaults` active volume and erased `FV[1]`; removed `0x306F2 rev 0x43` microcode with `FIT`/`MPDT` updated (preserving E5 v4 `0x0406F1 rev 0x0B000036`).
  * Integrates `SnowMod v5.1` (`A134C001` v5-C `IntelSetup=0x17CA` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), stock native `PciBus` ReBAR (no `ReBarState.exe`), `GraphicsConsole`/`CsmVideo` Mode 0 `800×600`, hidden menu unlocks (`0x03F0`/`0x007D`/`0x007E`/`0x0381`) + `Form 0x0081` inserted (`2,111` `$SPF` offsets shifted), 4-way default sync (Sweet-Spot `YJD3MZH` + Stock-Defaults `_DEF`), SimSun 16px UI (`901` glyphs, 0 missing), SnowMod banners/SMBIOS branding, and Windows/DOS one-click flash kits with `FM25W128` support.

### ✨ New Board Adapted: `HSGM-X99-YF3` (Total: 48 → 49 Boards)

* **HSGM `HSGM-X99-YF3`** ([README](HSGM-X99-YF3/README_EN.md)):
  * Built on stock English 16 MB `X99YF3.bin` (`$FID = G3X99911`, `2021-06-28`, SMBIOS `HSGM / X99`; ⚠️ **Strictly for HSGM X99-YF3, NEVER cross-flash onto other brands or non-G3X99911 revisions**).
  * Rebuilt live-dumped dirty NVRAM into clean `StdDefaults`-only `FV[0]`, removed `0x306F2` microcode with `FIT`/`MPDT` preserved (keeping E5 v4 `0x0406F1 rev 0x0B000038`).
  * Integrates `SnowMod v5.1` (`A134C001` v5-C `IntelSetup=0x17CB` + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch), homologous transplanted native `PciBus` ReBAR (bound to `Setup+0x1E`, no `ReBarState.exe`), hidden menu unlocks (`0x03F0`/`0x007D`/`0x007E`/`0x0381`) + `Form 0x0081` inserted (`2,112` `$SPF` offsets shifted), 4-way default sync (Sweet-Spot `YF3ZH` + Stock-Defaults `_DEF`), SimSun 16px UI (`900` glyphs, 0 missing), SnowMod banners/SMBIOS branding, and one-click Windows/DOS flash kits with `FM25W128` support.

### ✨ 3 New Boards Adapted (Total: 45 → 48 Boards)

* **HUANANZHI `Huananzhi-X99-F8D-PLUS-V1.3`** ([README](Huananzhi-X99-F8D-PLUS-V1.3/README_EN.md) · Issue #34):
  * Built on stock `F8DPV13.bin` (`$FID = X9F8P009`, `2023-12-12`, C612 SPS `3.72.0.0`, dual RTL8125BG 2.5GbE; ⚠️ **NEVER cross-flash onto X99-F8D V2.0 or V3.x**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 + dual-socket `F8dpMpAll` + `A134S3Pei` S3 resume + 3-site `PpmInitialize` patch), stock native ReBAR (`69,312 B` `PciBus`), `0x306F2` microcode cleanup (preserving E5 v4 & `FIT`/`MPDT`), full hidden menu unlocks, Sweet-Spot `F8DPZH` + Stock-Defaults `_DEF`, and SimSun 16px Chinese–English UI (`913` glyphs, 0 missing).
* **ANGXUN `Angxun-X99-XD4`** ([README](Angxun-X99-XD4/README_EN.md) · Issue #40):
  * Built on stock `X9XD4001.bin` (`$FID = X9XD4001`, `2025-01-04`, C612 SPS `3.72.0.0`, single-socket DDR4; ⚠️ **NEVER cross-flash onto XD3 or DD41**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 + `A134S3Pei` + 3-site `PpmInitialize` patch), stock native ReBAR (`69,376 B` `PciBus`), `0x306F2` microcode cleanup, full hidden menu unlocks, Sweet-Spot `XD4ZH` + Stock-Defaults `_DEF`, and SimSun 16px UI (`912` glyphs, 0 missing).
* **JGINYUE `Jingyue-X99-TITANIUM-D4-V1.21`** ([README](Jingyue-X99-TITANIUM-D4-V1.21/README_EN.md) · Issue #45):
  * Built on JGINYUE's 2024-05-08 ATX V1.21 `JGINYUE_X99M.bin` (`$FID = X99H8816`, `2023-12-06` 8-series desktop ME native ReBAR base; ⚠️ **NEVER cross-flash onto DDR3 or other shared-FID boards**).
  * Integrates `SnowMod v5.1` (`A134C001` v5.1 with `IntelSetup 0x17A4` + `A134S3Pei` + 3-site `sigB` `PpmInitialize` patch), stock native ReBAR (`69,440 B` `PciBus`), `0x306F2` microcode cleanup (preserving E5 v4 `0x0406F1` `0xB00002E`), full hidden menu unlocks, Sweet-Spot `TID4ZH` + Stock-Defaults `_DEF`, and SimSun 16px UI (`889` glyphs, 0 missing).
* All 3 boards bundle `fparts.txt` with `FM25W128` definitions, Windows/DOS flash kits, `WIN10_11_MCUPDATE_TOGGLE.bat`, and CI Release workflow entries.

> **Recommendation for existing users**: These 3 boards are newly added (`⚠️ Untested on real hardware`). Back up the stock BIOS first and prefer `*_BIOS_ONLY.bat` (8 MB BIOS region only).

---

## 2026-12-13

### 🔧 Restore `Memory Timings & Voltage Override` (`Form 0x0081`) in `$SPF` Cache Across 16 Boards & Bump to `-v5.2`

- **Scope (16 boards / 34 firmware images)**:
  - **Huananzhi**: `Huananzhi-X99-AD3`, `Huananzhi-X99-F8D-V2.0`
  - **Jingyue**: `Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`, `Jingyue-X99M-PLUS-D3-V4.0`, `Jingyue-X99M-PLUS-D3-V4.1`, `Jingyue-X99M-PLUS-D4-V4.1`
  - **Jingsha**: `Jingsha-X99-8D3`, `Jingsha-X99-D8I-PLUS`, `Jingsha-X99-V1.0`
  - **Koenao**: `Koenao-X99-D3M4`, `Koenao-X99-EV3`, `Koenao-X99-EV3-V2.0`, `Koenao-X99D4M4`, `Koenao-ZX-X99D3-V2.0`, `Koenao-ZX-X99D3-V2.0-X99D3201`
  - **`HSGM-X99-PF7`**: `PF7ZH` / `PF7ZH_DEF` / `PF7ZH_NATIVE` / `PF7ZH_NATIVE_DEF`
- **Root Cause & Binary Fixes**:
  - When `$SPF` (`FE612B72`) `IfrInfo` matches the live `Platform` (`ABBCE13D`) FormSet length, `AMITSE` (`B1DA0ADF`) uses the static cache fast path instead of re-parsing IFR. Fifteen boards already had the `Form 0x0081` `EFI_IFR_REF` and updated `IfrInfo` length, but lacked its `CONTROL_INFO` inside `$SPF` `Page Form 0x0004` (`Memory Configuration`) and had `Page Form 0x0081`'s `PageParentID` still pointing to `Page Form 0x0001` (accounting for earlier reports of missing memory timing menus on `ZX-X99D3 V2.0`, `X99D4M4`, and `TI D3/D4 PLUS`).
  - **15 `$SPF`-affected boards**: Inserted the `Form 0x0081` `CONTROL_INFO` (`0x40 B`) into `$SPF` `Page Form 0x0004` in IFR order and updated `Page Form 0x0081`'s `PageParentID` to `Page Form 0x0004`. Also deduplicated colliding `QuestionId` (`0x0C7B -> 0x2852`) on `Jingsha-X99-8D3` and `Jingsha-X99-V1.0`, fixed the stale `Form 0x1C` `ControlPtr` (`0x32833 -> 0x32842`) on `Jingsha-X99-8D3`, and synced `$SPF` for the existing `0x2163D` `REF` (`QID=0x2FFF`) on `Koenao-X99-D3M4`.
  - **`HSGM-X99-PF7`**: Inserted the 15-byte `Form 0x0081` `EFI_IFR_REF` into `Platform` IFR (`ABBCE13D`, preserving the outer `DXE_DEPEX`), shifted subsequent `$SPF` `ControlPtr` offsets, updated `IfrInfo` (`207024 -> 207039`), and populated `$SPF` `CONTROL_INFO` + `PageParentID`.
  - **Branding & Verification Gates**: Bumped `SnowModBrandDxe` (`5A90D301`) to **`-v5.2` (`12/13/2026`)** across all 16 boards (34 images + `F8D-V2.0` / `EV3-V2.0` `src/SnowModBrandDxe.efi`), and tightened `$SPF` `Form 0x0081`, parent ID, QID uniqueness, and `ControlPtr` checks in `audit_convergence.py`, `converge_roms.py`, and `x99_rom_inspect.py`.
- **Advice for existing users**: Existing users on these boards who missed the timing/voltage submenu only need to re-flash the 8 MB BIOS region (`*_BIOS_ONLY.bat`). After opening **`内存配置` (`Memory Configuration`) → `内存时序与电压手动调节` (`Memory Timings & Voltage Override`)**, change **`DIMM 配置文件` (`DIMM profile`)** from `禁用` (`Disabled`) to `MANUAL` to reveal timing and voltage controls. Confirm the updated build via `CPU-Z` showing `12/13/2026` / `-v5.2`.

### 🛠️ Board-Specific Fixes: JGINYUE X99M-H D3 No-POST & MACHINIST X99-K9 Revision Guard
- **[JGINYUE X99M-H D3](Jingyue-X99M-H-D3/README_EN.md) (no POST after flashing)**: Padded the misaligned 2nd inner section (`0x10f44..0x10f56`, +2 bytes) inside the decompressed `PciBus` (`3C1DE39F`) stream to 4-byte alignment and re-wrapped the LZMA FFS; restored stock bytes at `0xFFD000..0xFFD00F` and normalized the empty `FIT[4]` entry to `0xFF`. `UEFIExtract` now reports 0 `parseSections` warnings. Re-exported all 4 images (Sweet-Spot / `_DEF` × 16MB / 8MB) and refreshed checksums; fixed the leftover `HUANANZHI X99-QD4` model text in the flash script. Bricked boards should be recovered by writing the full 16MB `.ROM` with an SPI programmer, then clearing CMOS.
- **[MACHINIST X99-K9](Juxieshi-X99-K9/README_EN.md) (black screen / no response)**: This firmware only targets **V5.2 (C612 PCH / SPS 3.1.3.72 / `X9XK9008` / 2025-05-05 / 16MB SPI)**. Same-name B85/H81/Q87 desktop-PCH or V1/V2 revisions must NOT be cross-flashed. Added this to README and both flash scripts (`$NoticeLines` + `PcbCheckNote`), removed leftover `HUANANZHI X99-QD4` text, and clarified that SPI programmers must write the full 16MB `.ROM` (never the `_8M.bin`).
- **Repo-wide flash-script template cleanup**: 10 more boards (`Aigo-X99-D3MAX`, `Angxun-X99-P3`, `Angxun-X99M-DM3-V3.2`, `Huananzhi-X99-AD3-V3.0`, `Huananzhi-X99-CD4-GAMING`, `Huananzhi-X99-T8-V2.0`, `Jingsha-X99-V1.0`, `Jingyue-X99M-GAMING-D4`, `Jingyue-X99M-PLUS-D4-V4.1`, `Juxieshi-F-X9D-D4`) still had `Built for HUANANZHI X99-QD4 V1.0 (H81X9903)` in their `FLASH_WINDOWS_*_BIOS_ONLY.bat` English notice; replaced with each board's real model and `$FID`.

### ✅ Community Check-ins (7 Newly Verified Boards from Bilibili BV1mQCqz5ExC) & `FM25W128` Added to `fparts.txt`
- **Promoted 7 boards to `✅ Community-tested` (from Bilibili video [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) comments)**:
  - **[JGINYUE X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README_EN.md)** ([肆肆幺零](https://space.bilibili.com/393610056): disabled Core Isolation + added `FM25W128` to resolve Error 103, stable at `3.5 GHz` all-core on `E5-2696 v3` with `IA -70 / CLR -50` under AIDA64);
  - **[JGINYUE X99M-PLUS D3 V3.1 / V4.0](Jingyue-X99M-PLUS-D3-V4.0/README_EN.md)** (Destroy毁海: V3.1/V4.0 `X9MP2004` 6-phase quad-channel DDR3 memory OC working; 本心依旧在: V3.1 flashed & running FPU);
  - **[HUANANZHI X99-T8 GAMING V6.0](Huananzhi-X99-T8-V6.0/README_EN.md)** (z栎樗z: kit flashed cleanly; all features working except onboard debug POST LED stays off);
  - **[KOENAO X99-D3M4](Koenao-X99-D3M4/README_EN.md)** (3 users: 米咻丶, 新时代的废弃物 with ReBAR enabled, 起笔就很愁);
  - **[KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README_EN.md)** (大西瓜没你甜: 8M Sweet-Spot `JX9D3205` working normally; isolated reports noted missing memory timing menu or garbled BIOS UI on other revisions);
  - **[KOENAO X99D4M4](Koenao-X99D4M4/README_EN.md)** (激棍浩克: Windows flash running normally; isolated reports noted black screen/missing timings/logo mismatch—use `_DEF` for non-GOP GPUs);
  - **[KOENAO X99-EV3](Koenao-X99-EV3/README_EN.md)** (梅麗阿泰斯: earlier `ZX-99EV3 V1.31` runs `X99-EV3 V1.51` normally).
- **Additional check-ins on already-verified boards**:
  - **[ANGXUN X99-XD3](Angxun-X99-XD3/README_EN.md)** (3 users: 魔力小鱼人, 我的一切呢, 柳橙飞 on `E5-2698B v3` at `IA -60 / Ring -30`);
  - **[JGINYUE X99-TI D3 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README_EN.md)** (评论不存在ljbz: memory OC/timings and v5 SA undervolt working);
  - **[HUANANZHI X99-AD3](Huananzhi-X99-AD3/README_EN.md)** (修理锅的钢: 10-phase booted into Win11, GPU-limited ReBAR) & [X99-TF V3.0](Huananzhi-X99-TF-V3.0-ReBAR-Native/README_EN.md) (DPP8425: all features normal except 40HX mining card without ReBAR).
- **Synced `FM25W128` and extra 16MB SPI flash entries across 13 `fparts.txt` files**: Updated the 13 board directories that previously omitted `FM25W128, 0xA12818, 0x8000000, 0x1000, 0x20, 64, 0` (including `Jingyue-X99M-GAMING-D3-ARGB`, `Koenao-X99-D3M4`, `Huananzhi-X99-TF-V3.0`, `Huananzhi-X99-AD3`, etc.) to prevent FPT `Error 103`.

### 🔧 `Angxun-X99M-DM3-V3.2` (H81 Chipset): Restore Stock `PpmInitialize`, Add Single-Variable `diag/` Build & Fix Flash Notice
- **Restored unmodified stock `PpmInitialize (3FFCAE95)` (aligned with `X99-QD4` H81 / `Koenao-X99D4M4`)**: Following a reboot black-screen report on this H81 board, added [`Angxun-X99M-DM3-V3.2`](Angxun-X99M-DM3-V3.2/README_EN.md) to `ORIG_PPM_BOARDS`, reverting `PpmInitialize` to the byte-identical stock `bak/X9DM3008.bin` module while retaining `A134C001` v5.1, `A134S3Pei`, native ReBAR, unlocked OC menus, and bilingual SimSun bitmap localization. Bumped `SnowModBrandDxe` to **`SnowMod-AXDM311-v5.1`** (`12/13/2026`).
- **Added single-variable no-`A134S3Pei` comparison images (`diag/`)**: Generated [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](Angxun-X99M-DM3-V3.2/diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) / `_8M.bin` directly from `AXDM3ZH_DEF` (removing ONLY `A134S3Pei` from `FV[2]`, byte-identical everywhere else) for **SPI programmer** A/B isolation if needed.
- **Fixed flash script notice & synced docs**: Fixed the leftover `HUANANZHI X99-QD4` string on line 45 of `FLASH_WINDOWS_AXDM3_BIOS_ONLY.bat`, and synced `common/boards.json`, `docs/CONVERGENCE_MATRIX.md`, and GitHub Release `X99M-DM3-V3.2`.
- **Update advice**: Users with a working system do not need to re-flash; for black-screen / no-POST recovery, use an **SPI programmer** to write the full 16MB `AXDM3ZH_DEF.ROM` (or `AXDM3ZH.ROM` for UEFI GOP GPUs) and clear CMOS, then test `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM` if still black-screen.

---

## 2026-12-12

### ⚡ Full 45-Board `v5.1` Upgrade: S3 Resume Persistence, PL1 `Tau` / `SVID` Control, Unified `v5.1` & `PL1/PL2 = Auto`
- **Restored stock-matching `Auto` for `PL1 / PL2` (CPU factory fused TDP)**: [`common/src/A134C001.c`](common/src/A134C001.c) and [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) no longer override `Auto` (`0`) with `205W / 230W`; instead, they read `MSR 0x614[14:0]` and run at the CPU's factory fused TDP (`1.0x / 1.2x`), only applying and clamping (`≤300W / ≤350W`, `PL2 >= PL1`) when manually specified in BIOS. Updated `Platform` IFR help strings across boards and `tools/SNOWMOD_DIAG.bat` bitmask decoding (`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`).
- **Unified all 45 boards onto `v5.1` (removed Classic / `*_V5` split)**: The 7 previously Classic-primary community-verified boards (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) are now unified directly onto **`v5.1`** with redundant `*_V5` variants and flash-script menu entries removed (`X99-QD4` and `Koenao-X99D4M4` retain stock `PpmInitialize` for hardware compatibility).
- **Dual-socket `X99MpAll.c` `Tau` mirroring**: Updated [`common/src/X99MpAll.c`](common/src/X99MpAll.c) so Socket-1 `PCU CSR 0x0A0040E8` mirrors `MSR 0x610[23:17]` (`Tau`) alongside the low-16-bit PL1 wattage.
- **Repo-wide S3 sleep/wake state restoration ([`common/src/A134S3Pei.c`](common/src/A134S3Pei.c))**: Injected XIP 32-bit PEIM `A134S3Pei` (`A134C001-0002-...`) into `FV[2]` (splitting the `PAD` right before `VTF` with zero movement to `17088572` microcode, `FIT`, or `VTF`) across all **45 boards** (including `_DEF` variants). On `BOOT_ON_S3_RESUME (0x11)`, it restores `MSR 0x1AD/1AE/1AF`, `MSR 0x620`, `MSR 0x150` (IA/CLR/SA + SVID), and `MSR 0x610` / PCU CSR `0xE8/0xEC` before `S3Resume2Pei` / SMM lock `OC_LOCK`. Enabled `ACPI Sleep State = S3` across all 4 default stores on S3-capable sweetspot builds, while leaving boards without an S3 IFR option untouched.
- **Restored `PL1 Tau` (`1–56 s`) & direct `SVID Support` OC Mailbox control**: Covers all 5 verified `IntelSetup` offset profiles (`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`); hardware-validated on `X99-TF V3.0 + E5-2696 v3` for S3 resume persistence and `56 s` Tau window.
- **Unified `-v5.1` (`12/12/2026`) branding**: Rebuilt `SnowModBrandDxe` across all 45 boards and synced `common/boards.json`, `docs/CONVERGENCE_MATRIX.md`, and all board README MD5/SHA-256 tables.

> [!CAUTION]
> **VRM & Power Delivery Safety Warning**: With `v5.1` fixing the `PL1 Time Window (Tau)`, manually raising PL1/PL2 or extending PL1 Tau (e.g., to `56 s`) significantly increases FPU/AVX2 clocks and power draw (e.g., ~237W on E5-2696 v3 with rapid heating). **On X99 boards with weak VRM cooling, no airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for long stress tests — risk of VRM burnout!** Keep the default `Auto` / `1 s` window (or manually cap wattage lower) on air-cooled/older boards.

---

## 2026-12-11

### 🔧 Core Firmware Convergence & Fixes
- **Fixed `MSR 0x620` Dynamic Uncore bitfield order in `A134C001` v5**: All **38 `v5` primary images**, companion `_DEF` variants, and **7 optional `*_V5` images** were rebuilt with the C-compiled `v5-C` driver fixing `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` (including `Soyo-X99E-D3` with dedicated `SoyoA134Dig` diagnostics and 6 earlier `v5-early` upgrades).
- **Unified `PpmInitialize` power-limit unlock patches & PE CheckSum**: Applied the 3-site overwrite-bypass patch and recomputed PE OptionalHeader `CheckSum` across all 38 `v5` primary images and 7 optional `*_V5` images; the 7 community-verified Classic primary builds intentionally retain stock `PpmInitialize` and classic `A134C001`.
- **Synced active NVRAM across all 45 boards**: Verified and converged active `FV0/FV1` `StdDefaults` and `Setup`/`IntelSetup` tail nodes across all 45 motherboards so defaults apply on first flash without relying on a CMOS clear; see [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md).

### 🆕 New Boards, Tools & Docs
- Added **[HUANANZHI X99-F8D V2.0 Dual-Socket](Huananzhi-X99-F8D-V2.0/README.md)** (`F8dv2MpAll` dual-socket sync + native ReBAR ported from `F8DV311`, ref [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)).
- Added **[KOENAO ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)** (`$FID = 99EV3408`, native ReBAR + full `SimSun 16px` font, ref [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)).
- Added Windows runtime diagnostic script [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat) (no UEFI Shell required), plus diagnostics/ReBAR documentation updates for `Koenao X99-EV3 V1.23` and `Angxun X99-XD3` (refs [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2), [#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)).
- Added deep-dive technical comparison on E5 fused TDP limits, dynamic uncore, and turbo unlock mechanisms in [README.md](README.md#power-limit-deep-dive).

> [!IMPORTANT]
> **Do existing users need to re-flash?**
> - **Users on `v5` primary builds (38 boards, including `X99-TF V3R`, `AD3 V3.0`, and all untested boards) or optional `*_V5` builds**: **Recommended when convenient** — download the latest flash kit and re-flash the 8MB BIOS region (`*_BIOS_ONLY.bat`) to get the `MSR 0x620` dynamic uncore fix, unified `PpmInitialize` patch, and active NVRAM sync.
> - **Users on the 7 verified Classic primary builds** (`X99-AD3`, `X99M-PLUS D3 V4.1`, `X99-TI D3/D4 PLUS`, `X99-XD3`, `X99-DD31 V1.1`, `X99-PF7`, `X99-QD4`) **running stably**: **No re-flash needed**.

---

## 2026-12-10

- Added **[KOENAO ZX-X99D3 V2.0 (`X99D3201`)](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)** (ref [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)) and synced its active `FV[1]` NVAR tail nodes (`V11`).
- Added **[KOENAO ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** and **[Angxun X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**.
- Standardized directory naming to `Kingbox-X99-Ultra-D3`.

---

## 2026-12-09

- Added **[KOENAO X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)** (based on `GHX99014`), and fixed `FV_MAIN` PAD FFS headers and Guided LZMA `ProcessingRequired` flags.
- Marked **[HUANANZHI X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** as `✅ Community-tested`, added missing `X99-TF V6.0` files, and synced board counts.

---

## 2026-12-08

- Added **12 motherboards**: [Huananzhi X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md), [Huananzhi X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md), [Huananzhi X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md), [Jingyue X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md), [Jingyue X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md), [Jingyue X99M-H D3](Jingyue-X99M-H-D3/README.md), [Angxun X99-P3](Angxun-X99-P3/README.md), [Angxun X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md), [Juxieshi X99-K9](Juxieshi-X99-K9/README.md), [Juxieshi F-X9D D4](Juxieshi-F-X9D-D4/README.md), [Aigo X99-D3MAX](Aigo-X99-D3MAX/README.md), and [Jingsha X99 V1.0](Jingsha-X99-V1.0/README.md).
- Upgraded 10 untested boards to `A134C001` v5 and added optional `*_V5` builds for 7 verified boards.
- Marked **[Huananzhi X99-AD3](Huananzhi-X99-AD3/README.md)** and **[Jingyue X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** as `✅ Community-tested`; documented D4 compatibility for **[Jingyue X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)**.
- Reorganized the root README tables by brand, integrated community check-in links, adaptive logos, and portal auto-dispatch (`.github/workflows/notify-portal.yml`), and archived legacy non-native-ReBAR `Huananzhi-X99-TF-V3.0`.

---

## 2026-12-07

- Added **`_DEF` stock-defaults companion variants** (`*_DEF.ROM` / `*_DEF_8M.bin`) across all boards (preserving modded features while keeping CSM Enabled for legacy GPUs without UEFI GOP); updated **[Huananzhi X99-TF V3R](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)** to `SnowMod v5`.
- Added **[Soyo X99E-D3](Soyo-X99E-D3/README.md)** (with `_DEF` variant).
- Promoted **[Huananzhi X99-QD4](Huananzhi-X99-QD4/README.md)** (`SnowMod-QD4-12` with stock `PpmInitialize` + classic `A134C001`) and marked it `✅ Community-tested`.
- Synced CSM and UEFI OpROM defaults across four storages on `Koenao X99-EV3`; upgraded Windows flash and microcode toggle `.bat` scripts with PowerShell colored UI and restructured board READMEs.

---

## 2026-12-06

- Added **[Huananzhi X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**, **[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)**, and **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**.
- Added native `PciBus` ReBAR variant `PF7ZH_NATIVE` for **[HSGM X99-PF7](HSGM-X99-PF7/README.md)**.
- Refined Chinese localization and synced checksums across all boards; fixed `X99-AD3` Memory Timings `EFI_IFR_REF` target (`FormId 0x0081`), bound `X99-QD4` ReBAR policy byte to `Above 4G Decoding`, and synced AMITSE `$SPF` defaults across 8 boards.

---

## 2026-12-04 – 2026-12-05

- Added **[Huananzhi X99-QD4 V1.0](Huananzhi-X99-QD4/README.md)**, **[Jingyue X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**, **[Angxun X99-DD41 V1.0 Dual-Socket](Angxun-X99-DD41-V1.0/README.md)**, **[Angxun X99-P8D3](Angxun-X99-P8D3/README.md)**, **[Huananzhi X99-BD3](Huananzhi-X99-BD3/README.md)**, **[Koenao X99-D3M4](Koenao-X99-D3M4/README.md)**, **[Jingsha X99-8D3 Dual-Socket](Jingsha-X99-8D3/README.md)**, and **[Jingsha X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**.
- Patched LZMA unknown uncompressed size headers in `D4M4`, `X99M-PLUS D4`, and `8D3-2.5G` ROMs.

---

## 2026-12-02 – 2026-12-03

- Rebranded repository to **Snow X99 (`SnowMod-X99BIOS`)** with unified branding, SMBIOS DXE, and boot logo; standardized `Envinda → KOENAO` across directories, docs, scripts, and CI.
- Added **[Jingyue X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**; enforced CRLF line endings for Windows `.bat` scripts and `fparts.txt`.
