# HUANANZHI X99-TF V1.0 (`G3X99016` Custom BIOS)

> **Supported Motherboard**: HUANANZHI `X99-TF V1.0` (`$FID = G3X99016`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `2021-10-01`, `NCT5532D`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the QQ-group HUANANZHI `X99-TF V1.0` live-extracted dump [`bak/tfjix30.bin`](bak/tfjix30.bin) (`$FID = G3X99016`, `2021-10-01`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `NCT5532D`). Completely strips the third-party `XFMod` (`98171327`) into clean `PAD` and repairs the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared to `0xFF`), adds `Form 0x0081` with `$SPF` sync, and ports native ReBAR `PciBus`, enables S3 resume recovery, and integrates v5.1 3-rail independent undervolting + all-core turbo.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting + S3 Resume (`v5.1`)**: Built-in `A134C001` v5.1 turbo/voltage engine (diagnostic variable `Sm17CBA134D`) plus the 32-bit XIP `A134S3Pei` S3 resume driver, supporting independent **Core (IA) / Ring-Cache (CLR) / Uncore System Agent (SA)** `[-]` negative offsets (`5–110 mV`), with power-limit and multiplier sync; the Sweet-Spot edition enables S3 resume by default (`Setup[0x0A]=2`), while `_DEF` restores stock defaults.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; builds a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box (No External Tool)**: Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0-ReBAR-Native` (`Setup=0x53`, bound to `Above 4G Decoding = Setup[0x1E]`); the Sweet-Spot edition enables `Above 4G` and `ReBAR` and disables `CSM` by default — works after clearing CMOS, with **no need to run `ReBarState.exe`**.
- 🧹 **Base Sanitization & FIT Repair**: Cleanly strips the third-party `XFMod` (`98171327`) to `PAD` and repairs the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared `0xFF`); unlocks hidden overclocking / Page Policy / Memory Training / XE Ratio Limit menus, adds `Form 0x0081` (Memory Timings & Voltage Override), and synchronizes `$SPF` `IfrInfo` / `CONTROL_INFO` / `PageParentID`.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: Sweet-Spot syncs `CPU C2` package limit, disables `C3/C6` and PCIe ASPM/L1, and disables MemTest fast-boot memory check; also includes **`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`** Stock-Defaults companion edition (keeping stock defaults and CSM enabled) for **legacy / non-GOP GPUs**.
- 🧬 **Microcode Policy**: Stock `tfjix30.bin` already had `0x0306F2` removed; this build retains `0x0306F1`, `0x0406F0`, and E5 v4 `0x0406F1`, supporting both E5 v3 turbo unlock and E5 v4 drop-in.
- 🛡️ **Win11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `WIN11_MCUPDATE_TOGGLE.bat`, compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Untested Notice & Strict Board Batch Verification (Never Cross-Flash)**: This firmware is **⚠️ not yet hardware-tested** (FV/FFS checksums, LZMA streams, font, `$SPF`/NVRAM defaults, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). **Strictly for HUANANZHI `X99-TF V1.0` (`$FID = G3X99016`, non-C612 8-series desktop bridge `ME 9.1.40.1000`, DDR4/DDR3 (subject to actual DIMM slots))**; **NEVER cross-flash with `X99-TF V2.0` / `X99-TF V3.0` (`C612` chipset or different board revision)!** Always keep a stock backup first; if the board fails to POST or hangs, write back the full 16MB `.ROM` or your original backup with an SPI programmer (**never flash an `_8M.bin` file onto a 16MB chip with a programmer**).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    - Choose **`[1]` Sweet-Spot Default** (`TFV10ZH_8M.bin` / `TFV10ZH.ROM`): If your GPU supports pure UEFI/GOP and your OS drive is GPT, choose this for **native ReBAR and S3 resume enabled out of the box**.
>    - Choose **`[2]` Stock-Defaults Variant** (`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps all modded features while restoring defaults to stock (keeping stock CSM enabled and stock sleep settings) so **it safely POSTs without a black screen**; adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\TFV10\`) and prefer running **`FLASH_WINDOWS_TFV10_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock first-8MB IFD/ME — lowest risk, with automatic read-back verification; for a full 16MB flash, use `FLASH_WINDOWS_TFV10_FULL.bat`; from DOS, boot into FreeDOS and run `X_TFV10.bat`.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\TFV10\`).
2. Right-click **`FLASH_WINDOWS_TFV10_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first).
3. Enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS and verifies its size, writes the 8 MB BIOS region (press **`Y`** when FPT prompts), and performs automatic read-back verification.
   * For a full 16MB flash, use **`FLASH_WINDOWS_TFV10_FULL.bat`**; from DOS, boot into FreeDOS and run **`X_TFV10.bat`** (or `X_TFV10_NOBACKUP.bat` to skip backup); for SPI programmer recovery, flash the full 16MB **`TFV10ZH.ROM`** (or **`TFV10ZH_DEF.ROM`**) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **power off and clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. At default settings, all voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.1 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter an automatic repair BSOD boot loop).
2. This build integrates the ported native ReBAR `PciBus`, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f <backup file generated by the script> -bios`.
* **Restore stock 16MB base**: Copy [`bak/tfjix30.bin`](bak/tfjix30.bin) to the current directory and run `fptw64.exe -f tfjix30.bin` in an elevated terminal (or write it via SPI programmer).
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized from the QQ-group HUANANZHI `X99-TF V1.0` live-extracted dump [`bak/tfjix30.bin`](bak/tfjix30.bin) (`$FID = G3X99016`, `2021-10-01`, DDR4/DDR3 (subject to actual DIMM slots), non-C612 8-series desktop bridge `ME 9.1.40.1000`, `NCT5532D`) (all FV/FFS checksums, LZMA streams and inner section alignment, `UEFIExtract`, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, and `audit-ffs` static audits passed):

1. **Dump Sanitization, Broken FIT Repair & Branding**
   * Stock base is the 16MB full image `bak/tfjix30.bin` (`$FID = G3X99016`, `2021-10-01`, `ME 9.1.40.1000`);
   * Cleanly stripped the third-party `XFMod` (`98171327`) into `PAD`; repaired the broken 2021 `FIT[3]` / `FIT[4]` (`0xFFE8ADB0`, `FIT[4]` cleared to `0xFF`);
   * Updated `AMITSE` top/bottom bars to `SnowMod-X99BIOS` (recalculated PE CheckSum) and injected `SnowModBrandDxe` (`SnowMod-TFV10-v5.1`) for branding and SMBIOS info (product `X99-TF V1.0 (SnowMod-X99BIOS)`, version `V1.0 / SnowMod-v5.1`).
2. **`A134C001` v5.1 + `A134S3Pei` S3 Resume + `IntelSetup` Adaptation**
   * Injected `A134C001` v5.1 targeting this board's `IntelSetup` (total length **`0x17CB`**, diagnostic variable `Sm17CBA134D`), supporting all-core turbo unlock and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`), with PL1/PL2 and PCU CSR power-limit synchronization;
   * Injected the 32-bit XIP `A134S3Pei` driver; the Sweet-Spot edition enables S3 resume (`Setup[0x0A]=2`), while `_DEF` restores stock defaults; `has_s3_option=true`.
3. **Ported Native ReBAR `PciBus` + `Form 0x0081` Unlock & `$SPF` Sync**
   * Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0-ReBAR-Native` (`Setup=0x53`, bound to `Above 4G Decoding @ Setup[0x1E]`); all 4 default stores enabled `Above 4G` / `ReBAR`, disabled `CSM`, and unified OpROMs to UEFI — no `ReBarState.exe` needed after clearing CMOS;
   * Unlocked hidden overclocking / Page Policy / Memory Training / XE Ratio Limit menus; added `Form 0x0081` (Memory Timings & Voltage Override) and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`;
   * Synced all 4 default storages: `FV[0] StdDefaults`, `9221315B`, `$SPF`, and `Setup/Platform IFR`; Sweet-Spot syncs `CPU C2` limit, disables `C3/C6` and PCIe ASPM/L1, while `_DEF` restores stock defaults.
4. **Chinese–English Reference Menus & SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` menus while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; right-pane help keeps `[Original English Name]` on the first line plus `[本固件]` effective notes and `[Above 4G Decoding]` anti-garble warning;
   * Built a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch; verification results: `Modified FV[1] (0x880000..0xd90000): 206 FFS checksums & 197 LZMA streams OK`, `SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0`, 0 terminology blacklist hits, 100% format-specifier parity, and all non-target regions byte-identical to stock.
5. **Microcode Policy**
   * Stock `tfjix30.bin` already removed `0x0306F2`; this build retains `0x0306F1 (rev=0x80000013)`, `0x0406F0 (rev=0x14)`, and E5 v4 `0x0406F1 (rev=0xB000038)`, supporting both E5 v3 turbo unlock and E5 v4 drop-in.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Huananzhi-X99-TF-V1.0/
├─ TFV10ZH.ROM                            # 16MB full image (stock IFD/ME + modded BIOS region)
├─ TFV10ZH_8M.bin                         # Sweet-Spot 8MB BIOS-only region (leaves first-8MB IFD/ME untouched)
├─ TFV10ZH_DEF.ROM                        # Stock-Defaults 16MB full image (stock defaults, legacy GPU compatible)
├─ TFV10ZH_DEF_8M.bin                     # Stock-Defaults 8MB BIOS-only region (stock defaults, legacy GPU compatible)
├─ FLASH_WINDOWS_TFV10_BIOS_ONLY.bat      # Windows preferred: elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_TFV10_FULL.bat           # Windows alternative: elevation + backup + full 16MB flash
├─ X_TFV10.bat / X_TFV10_NOBACKUP.bat     # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat              # Win11 24H2/25H2 Microsoft-signed microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # Chinese & English documentation
└─ bak/
   └─ tfjix30.bin                          # OEM stock 16MB base image ($FID = G3X99016, 2021-10-01)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TFV10ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only region (preferred for Windows `-bios`) | `E46D0EF00C00D767440043B346825410` | `F2BF5BB8520DFA60FB5A3FC208E4396578CD10F61F63CB68FEB5B8E9D1C25301` |
| **`TFV10ZH_DEF_8M.bin`** | `8,388,608` | Stock-Defaults 8MB BIOS-only region (stock defaults, legacy/non-GOP GPU compatible) | `DB5DEDBFBBD7C595F51BFDB0A9C54EA3` | `44BF406B005F928CF41A05F6C273597CA1474644DD2ABF7F7BEE0EB924599AF2` |
| **`TFV10ZH.ROM`** | `16,777,216` | Modded 16MB full image (stock IFD/ME + modded BIOS region) | `EFF8F841D7DFF1AA2304BE97C8D02F2B` | `18ABF0271CBA86A39097A0A831A6AAF83BA10BAFB93C4000B868AF8B0E93172B` |
| **`TFV10ZH_DEF.ROM`** | `16,777,216` | Stock-Defaults 16MB full image (stock defaults, legacy GPU compatible) | `785922509E203CC89217202C99AEC477` | `019E4F33C2BC76804DE97E792479B6762472EE042DDE0E7E8A33F6B6970D585E` |
| [`bak/tfjix30.bin`](bak/tfjix30.bin) | `16,777,216` | Stock 16MB base image (`$FID = G3X99016`, `2021-10-01`) | `9ABE039FA76410561C410122F502F2E4` | `BCBD7594CA66F4D18D26A1D2980F238ACAFEDB8E2ED646DCBAA0E5D2297EE7AC` |

</details>
