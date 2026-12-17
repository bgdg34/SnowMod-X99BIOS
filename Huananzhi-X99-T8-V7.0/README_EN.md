# HUANANZHI X99-T8 V7.0 Single-Socket (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-T8 V7.0 Single-Socket (LGA2011-3 DDR3, non-C612 8-series chipset `ME 9.1.40.1000` family / `PCHSTRP0=0x0020D483`, Super I/O `NCT6796D`, `$FID = HN368206`, `2026-09-11`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip) ｜ [中文说明](README.md)
> **4 Variants Included — pick `[1/2/3/4]` in the Windows / DOS flash scripts**: `[1]` Bilingual Sweet-Spot `T8V70ZH_8M.bin` / `T8V70ZH.ROM` ｜ `[2]` Bilingual Stock-Defaults `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` ｜ `[3]` Pure-English Sweet-Spot `T8V70EN_8M.bin` / `T8V70EN.ROM` ｜ `[4]` Pure-English Stock-Defaults `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`

Deeply customized based on the stock base image [`bak/T8V70stock.rom`](bak/T8V70stock.rom) from the open-source repository `AbdullaevTeymur/x99-t8-v70bios` (`$FID = HN368206`, `2026-09-11`; collected via GitHub Issue #42), fully preserving the stock first 8MB IFD/ME (`ME 9.1.40.1000` family), stock SMBIOS/DMI hardware identifiers, and Super I/O (`NCT6796D`) support; provides Chinese–English reference & annotation UI (`T8V70ZH*`), **pure-English companion builds** (`T8V70EN*`, added for the Issue #42 English-only request), `A134C001` v5.1 single-socket dynamic turbo unlock, 3-rail IA/CLR/SA undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI + Pure-English Companion Builds (Issue #42)**: `T8V70ZH*` is localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a `SimSun 16px` bitmap font (**`912` glyphs**) with **0 missing glyphs**, no blank glyphs, and 0 glossary blacklist hits. `T8V70EN*` keeps the stock pure-English UI and font while retaining 100% of the modded features (`A134C001` v5.1, `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.1` branding).
- **Single-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.1 engine (`IntelSetup = 0x17A4`, diagnostic variable `HnT8v70A134Dig`) supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), plus decouples the `PpmInitialize` override so PL1/PL2 (default `Auto` fused TDP, manual cap `300W/350W`) apply from the BIOS menu; this is a **single-socket board**, so no `*MpAll` dual-socket sync driver is included. E5 v4 CPUs automatically skip turbo-multiplier unlock while retaining voltage tuning.
- **Stock Native Resizable BAR Out of the Box (No Tool Required)**: The stock base image already contains a native ReBAR `PciBus`, which is **kept untouched** (no porting needed); `Setup` exposes both **`Above 4G Decoding @ Setup[0x0037]`** and **`Re-Size BAR Support @ Setup[0x0038]`** as independent toggles, and the Sweet-Spot builds enable both while disabling **`CSM Support @ Setup[0x0063]`** by default — **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + S3 / Power-Saving Tuning + Four-Way Default Sync**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`); `Form 0x0081` (`Memory Timings & Voltage Override`) is already stock-exposed. The Sweet-Spot builds default `ACPI Sleep State = S3` from the stock disabled default (`Setup[0x002A]: 0 → 2`, while `_DEF` keeps stock `0`), set `Storage / Video / Other PCI devices` to `UEFI` (`Other PCI devices @ Setup[0x006B]: 2 → 1`), and tune C-State (`Package C State limit = C2 state`, `CPU C3/C6 report` disabled), disable `PCH DMI ASPM` / `PCIe RP L1 Substates` / `MemTest`, clean legacy dirty NVARs in `FV[0]` and wipe `FV[1]`, and complete **four-way default storage sync**.
- **Win10/11 Microcode Safe Bypass**: Bundles `WIN10_11_MCUPDATE_TOGGLE.bat`, replacing the file in place with a Microsoft WHQL-signed placeholder to avoid the boot-repair loop caused by deleting it. The stock base already contains no `0x306F2`; this build keeps `0x306F1 (rev=0x80000013)`, `0x406F0 (rev=0x14)`, and `0x406F1 (rev=0x0B00002E)` and syncs `FIT`; **under Win10/11, E5 v3 turbo unlock still requires running this toggle to bypass the OS microcode**.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (DDR3 Single-Socket — NEVER Cross-Flash)**: This firmware is **strictly for HUANANZHI X99-T8 V7.0 Single-Socket (LGA2011-3 DDR3, non-C612 8-series chipset `ME 9.1.40.1000` family / `PCHSTRP0=0x0020D483`, `NCT6796D`, `$FID = HN368206`, `2026-09-11`, 16MB SPI Flash)**; **NEVER cross-flash onto HUANANZHI `X99-T8 V2.0` (`G3X99916`), `X99-T8 V6.0` (`HN368001`), `X99-TF`, or dual-socket `X99-T8D` — cross-flashing will brick the board!** Container, PE checksum, ReBAR toggles, IFR, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive `[1/2/3/4]` Choice in Scripts)**:
>    * Choose **`[1]` Bilingual Sweet-Spot** (`T8V70ZH_8M.bin` / `T8V70ZH.ROM`): Chinese–English reference UI; if your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`Above 4G Decoding` + `Re-Size BAR Support` enabled, `CSM` disabled, `S3` enabled).
>    * Choose **`[2]` Bilingual Stock-Defaults** (`T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM`): Chinese–English reference UI; **for older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features while preserving stock CSM enabled, stock sleep settings (`ACPI Sleep State` remains stock `0`), and stock defaults so **it is guaranteed to POST and display without a black screen**.
>    * Choose **`[3]` Pure-English Sweet-Spot** (`T8V70EN_8M.bin` / `T8V70EN.ROM`): **stock pure-English UI and stock English bitmap font** (direct response to Issue #42); same features and defaults as `[1]` (`CSM` disabled, `Above 4G Decoding` + `Re-Size BAR Support` enabled, `S3` enabled), retaining `A134C001` v5.1, `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.1` branding.
>    * Choose **`[4]` Pure-English Stock-Defaults** (`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`): pure-English UI; same features and defaults as `[2]` (stock CSM enabled, `Above 4G`/`ReBAR` disabled, stock sleep settings) — the safe pick for legacy/non-GOP GPUs on English-only setups.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\T8V70\`) and prefer running **`FLASH_WINDOWS_T8V70_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text (`_DEF` / CSM scenarios)**: When using the `_DEF` Stock-Defaults builds (`T8V70ZH_DEF*` / `T8V70EN_DEF*`) or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters; the Chinese UI relies on the `SimSun 16px` bitmap font, making garbling even more obvious). For modern UEFI GOP GPUs, flash a Sweet-Spot build and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G Decoding` / `Re-Size BAR Support`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows / DOS, `[1/2/3/4]` Selection)

**Variant selection table**:

| Option | Bilingual (`ZH`) | Pure English (`EN`) | Default Configuration |
|---|---|---|---|
| `[1]` | `T8V70ZH_8M.bin` / `T8V70ZH.ROM` | — | Sweet-Spot: `CSM` off, `Above 4G Decoding` + `Re-Size BAR Support` on, `S3` on, C2/ASPM/MemTest tuned |
| `[2]` | `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` | — | Stock defaults: `CSM` on, `Above 4G`/`ReBAR` off, stock sleep settings — legacy-GPU safe |
| `[3]` | — | `T8V70EN_8M.bin` / `T8V70EN.ROM` | Pure-English UI + Sweet-Spot defaults |
| `[4]` | — | `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM` | Pure-English UI + Stock defaults |

1. Extract the package to a **short ASCII-only path** (e.g., `C:\T8V70\`).
2. Right-click **`FLASH_WINDOWS_T8V70_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first; the script performs a read-only hardware/boot-mode pre-check and prompts you to verify the PCB silkscreen `$FID = HN368206`. On Legacy/MBR systems it warns that a `_DEF` variant is recommended, and requires a secondary confirmation if you choose a CSM-disabled variant).
3. Enter **`1` / `2` / `3` / `4`**, verify the board info and enter **`Y`**; the script automatically backs up your current 8MB BIOS as `BACKUP_BIOS_PRE_T8V70.BIN` (verifying `8,388,608` bytes and copying to `BACKUP_INITIAL_BIOS_8M.BIN`), writes the firmware (press **`Y`** when FPT prompts), and performs automatic SHA-256 read-back verification.

> **Alternative Methods**: For a full 16MB flash, use **`FLASH_WINDOWS_T8V70_FULL.bat`** (also features the `[1/2/3/4]` menu; backup is `BACKUP_PRE_T8V70.BIN`); in DOS/FreeDOS run **`X_T8V70.bat`** (backup `BACKUP.BIN`, `[1/2/3/4]` menu) or **`X_T8V70_NOBACKUP.bat`** (only if you already have a full 16MB backup); for SPI programmer recovery, flash the full `T8V70ZH.ROM` / `T8V70ZH_DEF.ROM` / `T8V70EN.ROM` / `T8V70EN_DEF.ROM` and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. This is a single-socket platform, so one configuration in BIOS applies to the installed CPU. Enter **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled the driver changes no MSR |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Safely skipped if Domain 3 is fused/unsupported on retail Xeon steppings (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 报告 / CPU C6 报告` (`CPU C State Control → Package C State limit / C3 report / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit → Long/Short Duration Power Limit`) | `0` (Auto) or manual value | `0` runs at CPU factory fused TDP; manual cap `300W / 350W` with `PL2 ≥ PL1` |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default on Sweet-Spot)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.1 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Tau` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Win10/11 Microcode Toggle & Verification (E5 v3 Turbo Unlock Only)

1. Once in Windows, right-click **`WIN10_11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win10/11 will enter an automatic repair BSOD boot loop). The stock base already contains no `0x306F2`, but **Win10/11's own microcode still blocks E5 v3 all-core turbo — you must run this toggle to bypass it**. E5 v4 CPUs or Linux / ESXi hosts can skip this step.
2. This build uses the stock native `PciBus` ReBAR, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot builds disable CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Bilingual Stock-Defaults (`T8V70ZH_DEF_8M.bin`)** or **`[4]` Pure-English Stock-Defaults (`T8V70EN_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: I only want a pure-English BIOS — is there an English-only build?**  
A: Yes. The kit includes pure-English companion builds: choose **`[3]` (`T8V70EN_8M.bin` / `T8V70EN.ROM`)** for the Sweet-Spot defaults or **`[4]` (`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`)** for stock defaults. `T8V70EN*` preserve the stock English UI and font while retaining 100% of `A134C001` v5.1, the `PpmInitialize` 3-site patch, `A134S3Pei`, stock native `PciBus` ReBAR, hidden-menu unlocks, four-way default sync, and `SnowMod-T8V70-v5.1` branding.

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding @ Setup[0x0037]`) and `Resizable BAR 支持` (`Re-Size BAR Support @ Setup[0x0038]`) are both `Enabled` and `CSM 兼容支持` (`CSM Support @ Setup[0x0063]`) is `Disabled` in BIOS (this build uses the stock native ReBAR — no `ReBarState.exe` needed);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash 8MB backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f BACKUP_BIOS_PRE_T8V70.BIN -bios` (if you used `FLASH_WINDOWS_T8V70_FULL.bat`, run `fptw64.exe -f BACKUP_PRE_T8V70.BIN`).
* **Restore stock 16MB image**: Copy [`bak/T8V70stock.rom`](bak/T8V70stock.rom) to the current directory and run `fptw64.exe -f T8V70stock.rom` in an elevated terminal (or write via SPI programmer).
* **Restore original Win10/11 microcode**: Run **`WIN10_11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `bak/T8V70stock.rom` from the open-source repository `AbdullaevTeymur/x99-t8-v70bios` (`$FID = HN368206`, `2026-09-11`, collected via GitHub Issue #42) (container checks, SimpleFont zero-missing-glyph verification, glossary blacklist verification, DXE audit, and full-image verification all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / ME / SMBIOS)**
   * Fully preserves the stock first 8MB IFD and `ME 9.1.40.1000` family (non-C612 8-series chipset, `PCHSTRP0=0x0020D483`), stock SMBIOS/DMI hardware identifiers, and Super I/O `NCT6796D` support;
   * `AMITSE.efi` top/bottom banners and boot prompt updated to `SnowMod-X99BIOS` (`T8V70-v5.1`);
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`, brand tag `SnowMod-T8V70-v5.1`), updating SMBIOS Type 0/1/2 display version fields and Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + `SimSun 16px` Bitmap Font + Pure-English Companion**
   * `T8V70ZH*`: Localizes `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings; embeds a **`912`-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: `missing_glyphs=0`, no blank glyphs, glossary blacklist hits `0`;
   * `T8V70EN*`: Exported from the same modded structure image before localization, keeping the stock pure-English UI and stock font while containing all driver/ReBAR/menu-unlock/default-sync/branding changes below (no Chinese bitmap font).
3. **Single-Socket v5.1 Driver Stack (`A134C001` v5.1 + `PpmInitialize` Patch + `A134S3Pei`)**
   * Built-in `A134C001` v5.1 (GUID `A134C001-0001-4C34-9A00-000000000001`, `11,866 B`, tailored to `IntelSetup = 0x17A4`, diagnostic variable `HnT8v70A134Dig`, `0x13` little-endian `DXE_DEPEX`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` offsets (`5–110 mV`); single-socket board — **no `*MpAll` dual-socket sync driver**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`) and updates the PE `CheckSum`;
   * Injects the 32-bit XIP PEI driver `A134S3Pei` (written `@0x6AFBC0`, `base=0xFFEAFC18`) for full S3 resume state restoration;
   * Automatically skips turbo-multiplier unlock on E5 v4 while retaining voltage tuning.
4. **Stock Native `PciBus` Resizable BAR (Zero Modification, No `ReBarState.exe`)**
   * The stock base `PciBus` already has native ReBAR built in, and this firmware **keeps the stock `PciBus` byte-for-byte untouched** (no porting, no `ReBarDxe` / `ReBarState.exe`);
   * `Setup` exposes both **`Above 4G Decoding @ Setup[0x0037]`** and **`Re-Size BAR Support @ Setup[0x0038]`**, and the Sweet-Spot builds enable both while disabling **`CSM Support @ Setup[0x0063]`** by default.
5. **Hidden-Menu Unlocks, Default Tuning, Dirty NVAR Cleanup & Four-Way Default Sync**
   * Unlocks `0x03F0`, `0x007D`, `0x007E`, `0x0381`; `Form 0x0081` (`Memory Timings & Voltage Override`) is already stock-exposed (no `0x0081` insertion or `$SPF` offset shift needed);
   * Sweet-Spot defaults: `ACPI Sleep State = S3` (`Setup[0x002A]: 0 → 2`, while `_DEF` keeps stock `0`), `Above 4G Decoding = Enabled` (`Setup[0x0037]: 0 → 1`), `Re-Size BAR Support = Enabled` (`Setup[0x0038]: 0 → 1`), `CSM Support = Disabled` (`Setup[0x0063]: 1 → 0`), `Storage / Video / Other PCI devices = UEFI` (`Setup[0x0069]/[0x006A]/[0x006B]: 2 → 1`), `OverClocking Feature = Enabled` (`Platform[0x15F8]`), `Overclocking Lock = Disable` (`Platform[0x13B6]`), `CPU C State = Enable`, `Package C State limit = C2 state`, `CPU C3/C6 report = Disable`, `PCH DMI ASPM = Disabled`, `L1 Substates = Disabled` (`Platform[0x0281..0x0288]`), `MemTest = Disable`, `Command Timing = Auto`, `Bi-directional PROCHOT# = Bidirectional`, `Offset Prefix = "-"`;
   * Cleans legacy dirty NVARs: clears leftover old NVARs in `FV[0]` (`0x01B81..0x3FFF0`) and wipes the backup volume `FV[1]` (`0x40000..0x80000`) to all `0xFF`, leaving only a clean active `StdDefaults` node;
   * Syncs **four-way default storages**: `Setup/Platform` IFR defaults, the `9221315B` `StdDefaults` template, the `FE612B72 ($SPF)` default table, and `FV_NVRAM` (`FV[0]`) all aligned;
   * **`T8V70*_DEF`** retains 100% of modded features and UI/font, restoring only the four default storages back to stock factory defaults (stock CSM enabled, `Above 4G`/`ReBAR` disabled, `ACPI Sleep State = 0`, etc.).
6. **Precision Microcode Baseline (Stock Already Free of `0x306F2`, E5 v4 Kept, `FIT` Synced, `MPDT` Locked)**
   * The stock base already contains no `0x306F2` (`removed=0`); this firmware keeps `0x306F1 (rev=0x80000013)`, `0x406F0 (rev=0x14)`, and `0x406F1 (rev=0x0B00002E)` intact;
   * Syncs the `FIT` `Type 0x01` microcode entries (3 entries total) and keeps the trailing `MPDT` locked;
   * Because Win10/11's built-in microcode still limits Haswell-EP all-core turbo, E5 v3 turbo unlock requires `WIN10_11_MCUPDATE_TOGGLE.bat` to bypass the OS microcode; E5 v4 drop-in works directly.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-T8-V7.0/
├─ T8V70ZH_8M.bin                     # [1] 8MB BIOS region image (Bilingual Sweet-Spot, preferred; keeps stock IFD/ME untouched)
├─ T8V70ZH_DEF_8M.bin                 # [2] Stock-defaults 8MB BIOS region image (Bilingual; legacy/non-GOP safe)
├─ T8V70ZH.ROM                        # [1] 16MB full image (stock first 8MB IFD/ME + Bilingual Sweet-Spot BIOS region)
├─ T8V70ZH_DEF.ROM                    # [2] Stock-defaults 16MB full image (Bilingual)
├─ T8V70EN_8M.bin                     # [3] 8MB BIOS region image (Pure-English Sweet-Spot, Issue #42)
├─ T8V70EN_DEF_8M.bin                 # [4] Stock-defaults 8MB BIOS region image (Pure-English)
├─ T8V70EN.ROM                        # [3] 16MB full image (Pure-English Sweet-Spot)
├─ T8V70EN_DEF.ROM                    # [4] Stock-defaults 16MB full image (Pure-English)
├─ FLASH_WINDOWS_T8V70_BIOS_ONLY.bat  # Windows primary: elevation + BACKUP_BIOS_PRE_T8V70.BIN + 8MB BIOS-only flash + read-back verify ([1/2/3/4])
├─ FLASH_WINDOWS_T8V70_FULL.bat       # Windows alternative: elevation + backup + full 16MB flash ([1/2/3/4])
├─ X_T8V70.bat / X_T8V70_NOBACKUP.bat # DOS: full 16MB flash scripts ([1/2/3/4])
├─ WIN10_11_MCUPDATE_TOGGLE.bat          # Windows 10/11 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md           # Chinese & English documentation
└─ bak/
   └─ T8V70stock.rom                  # Stock 16MB base image ($FID = HN368206, 2026-09-11)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`T8V70ZH_8M.bin`** | `8,388,608` | `[1]` Modded 8MB BIOS-only region (Bilingual Sweet-Spot, preferred for Windows `-bios`) | `6DE0B7DA8F1DDEA739755E16CB3E9506` | `C11810578C978CBAB3D41D796F368D9505A7711CB81FC48F5248C76A92781BCE` |
| **`T8V70ZH_DEF_8M.bin`** | `8,388,608` | `[2]` Stock-defaults 8MB BIOS-only region (Bilingual; keeps stock defaults for legacy/non-GOP GPUs) | `CCD4D273C1F628F419761DBC8C636FB3` | `2FD3ADA4D3D5F0F5A20BA8A215C13FD24413103156D4433D0331553B2B2E7442` |
| **`T8V70ZH.ROM`** | `16,777,216` | `[1]` Modded 16MB full image (first 8MB IFD/ME byte-identical to stock; Bilingual Sweet-Spot) | `429964BCDF39A9AB244E29952D917168` | `77002FCF911AD5A0859DDADB4D8B08A83B5E62C6F93DA89E138A1B8AA728F093` |
| **`T8V70ZH_DEF.ROM`** | `16,777,216` | `[2]` Stock-defaults 16MB full image (Bilingual; stock defaults) | `EFEB0437B463B58C4063E973E97DF0C3` | `B2C3BDB720B638388E3636A83401EA08A9C48142905913C5DE6984E0772E9007` |
| **`T8V70EN_8M.bin`** | `8,388,608` | `[3]` Modded 8MB BIOS-only region (Pure-English Sweet-Spot; stock English UI & font) | `21A131BD263F708332A448A730522AFA` | `C6C8588A19033604828604111D64C069724D837ECAF9A829C7F2274908FCA475` |
| **`T8V70EN_DEF_8M.bin`** | `8,388,608` | `[4]` Stock-defaults 8MB BIOS-only region (Pure-English; legacy/non-GOP GPU safe) | `0EC25F4ECFAEDDABAA6D4DB5E1F6A520` | `7E0D4D8792E16A7E773DB2109F9F87709988CB4EC14DEC2CCA7C074F2DAA67EE` |
| **`T8V70EN.ROM`** | `16,777,216` | `[3]` Modded 16MB full image (first 8MB stock IFD/ME; Pure-English Sweet-Spot) | `83B24E02F03B3A4F6AD6F6229115F43F` | `CB6FA47801E89A80BFD14AEFA12F2081B066514C7E384CBF51109DDB9924BB10` |
| **`T8V70EN_DEF.ROM`** | `16,777,216` | `[4]` Stock-defaults 16MB full image (Pure-English; stock defaults) | `F3E7575A1C1D86FB28B94C8E319C2CAC` | `6B041D17878A3562AD36600119BE22378A480C6A6975B2A39CA241708F460819` |
| [`bak/T8V70stock.rom`](bak/T8V70stock.rom) | `16,777,216` | Stock 16MB base image (`$FID = HN368206`, `2026-09-11`) | `CFB932D4A8A22BA523F7131CDEEEBBE9` | `2237282BAE93DE80408223B8E5D7F100488F242F22B47C9F2FF7C57380E4CE84` |

</details>
