# KOENAO ZX-X99D3 V1.2 (`KLX99109` 8MB-Only Modded BIOS)

> **Supported Motherboard**: KOENAO `ZX-X99D3 V1.2` (`$FID = KLX99109`, DDR3, **8 MB Pure BIOS Region base**, `2020-12-23`, `NCT5532D`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3V12/Koenao-ZX-X99D3-V1.2-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-X99D3 V1.2` stock 8 MB pure BIOS Region image [`bak/ZX_X99D3V1.2.rom`](bak/ZX_X99D3V1.2.rom) (`$FID = KLX99109`, `ZX_X99D3V1.2.rom` inside the GitHub Discussion #41 upload `ZX_X99D3V1.2.zip`). Cleans dirty live-dumped NVRAM into a pure single-`StdDefaults` store, aligns Mode 0 display from `640×480` to `800×600`, expands `Platform` `.rsrc` slack and shifts `.reloc` for `Form 0x0081` with `$SPF` synchronization, and ports native ReBAR `PciBus` with v5.1 3-rail independent undervolting.

> [!IMPORTANT]
> **8 MB Pure BIOS Region Notice**: The stock base is an **8 MB pure BIOS Region** image (without the first 8 MB IFD/ME). Accordingly, this kit **provides ONLY two 8 MB images (`ZXD3V12ZH_8M.bin` / `ZXD3V12ZH_DEF_8M.bin`) and `-bios` flash scripts** — **no `.ROM` and no `_FULL.bat`** — fully preserving your board's original IFD/ME.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5.1 turbo/voltage engine (diagnostic variable `Sm17CAA134D`) supporting independent **Core (IA) / Ring-Cache (CLR) / Uncore System Agent (SA)** `[-]` negative offsets (`5–110 mV`), with power-limit and multiplier sync; preserves `0x0406F1` and other E5 v4 microcodes for E5 v4 drop-in use.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; builds a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box (No External Tool)**: Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0-ReBAR-Native`, relocated to `Setup=0x4F` and bound to `Above 4G Decoding = Setup[0x17]`; the Sweet-Spot edition enables `Above 4G` and `ReBAR` and disables `CSM` by default — works after clearing CMOS, with **no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks hidden overclocking, Page Policy, Memory Training, and XE Ratio Limit menus; expands `Platform` `.rsrc` slack and shifts `.reloc` to add `Form 0x0081` (Memory Timings & Voltage Override) with full `$SPF` `IfrInfo` / `CONTROL_INFO` sync.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: Rebuilds dirty NVRAM into pure single `StdDefaults`; fixes `GraphicsConsole` and `CsmVideo` Mode 0 from `640×480` to `800×600`; fixes `Overclocking Lock` with inverted logic (`RAW=1`, unlocked), unifies OpROMs to UEFI, sets `C2` and disables `C3/C6` & ASPM. Stock IFR `ACPI Sleep State` only offers `Suspend Disabled` (`has_s3_option=false`), kept at stock default; also includes the **`ZXD3V12ZH_DEF_8M.bin`** Stock-Defaults companion edition compatible with **legacy / non-GOP GPUs**.
- 🛡️ **Win11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `WIN11_MCUPDATE_TOGGLE.bat`, compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Untested Notice & Strict Board Batch Verification (Never Cross-Flash)**: This firmware is **⚠️ not yet hardware-tested** (FV/FFS checksums, LZMA streams, font, `$SPF`/NVRAM defaults, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). **Strictly for KOENAO `ZX-X99D3 V1.2` (`$FID = KLX99109`, DDR3, 8 MB Pure BIOS Region)**; **NEVER cross-flash with `ZX-X99D3 V1.5 (KLX99117)`, `ZX-X99D3 V2.0`, or any other KOENAO X99 model!** This kit contains no `.ROM` and no `_FULL.bat`; **never write an 8 MB pure BIOS Region image as a full-chip image with an SPI programmer**. If the board fails to POST or hangs, write back your full original-chip backup with an SPI programmer, or restore the full original backup via `-bios`.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    - Choose **`[1]` Sweet-Spot Default** (`ZXD3V12ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive is GPT, choose this for **native ReBAR enabled out of the box**.
>    - Choose **`[2]` Stock-Defaults Variant** (`ZXD3V12ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps all modded features while restoring defaults to stock (keeping stock CSM enabled) so **it safely POSTs without a black screen**; adjust settings in BIOS afterward.
> 3. **`-bios` 8 MB BIOS Region Flash Only**: Extract to a **short ASCII-only path** (e.g., `C:\ZXD3V12\`); on Windows run **`FLASH_WINDOWS_ZXD3V12_BIOS_ONLY.bat`** (automatic backup + verification + `-bios` flash + read-back verify); from a DOS boot drive use **`X_ZXD3V12_BIOS_ONLY.bat`** (`fpt -f ... -bios`). This kit has no 16 MB full `.ROM` — do not look for or mix in other variants' images.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\ZXD3V12\`).
2. On Windows, right-click **`FLASH_WINDOWS_ZXD3V12_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first).
3. Enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS and verifies its size, writes only the 8 MB BIOS region via `-bios` (press **`Y`** when FPT prompts), and performs read-back verification.
   * From DOS, boot into FreeDOS and run **`X_ZXD3V12_BIOS_ONLY.bat`** (`-bios`). If the board cannot boot, use an SPI programmer to write back your full original-chip backup (never write an 8 MB BIOS-region image as a full chip image onto an SPI chip with IFD/ME).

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
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`ZXD3V12ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Re-Size BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f <backup file generated by the script> -bios`.
* **Restore stock 8 MB base**: Copy [`bak/ZX_X99D3V1.2.rom`](bak/ZX_X99D3V1.2.rom) to the current directory and run `fptw64.exe -f ZX_X99D3V1.2.rom -bios` in an elevated terminal.
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized from the KOENAO `ZX-X99D3 V1.2` stock 8 MB pure BIOS Region image [`bak/ZX_X99D3V1.2.rom`](bak/ZX_X99D3V1.2.rom) (`$FID = KLX99109`, `2020-12-23`, from GitHub Discussion #41 upload `ZX_X99D3V1.2.zip`) (all FV/FFS checksums, LZMA streams and inner section alignment, `UEFIExtract`, SimSun 16px zero-missing-glyph bitmap font, 4-store default sync, and `audit-ffs` static audits passed):

1. **8 MB Pure BIOS Region Base, Display Mode Alignment & Branding**
   * Stock base is an 8 MB pure BIOS Region (`bak/ZX_X99D3V1.2.rom`, `$FID = KLX99109`), preserving stock static SMBIOS and SIO (`NCT5532D`) drivers;
   * Fixed `GraphicsConsole` and `CsmVideo` Mode 0 from non-standard `640×480` to `800×600`;
   * Updated `AMITSE` top/bottom bars to `SnowMod-X99BIOS` (recalculated PE CheckSum) and injected `SnowModBrandDxe` (`SnowMod-ZXD3V12-v5.1`) for branding and SMBIOS info (product `ZX-X99D3 V1.2 (SnowMod-X99BIOS)`, version `V1.2 / SnowMod-v5.1`).
2. **`A134C001` v5.1 Turbo/Undervolt Engine + `IntelSetup` Adaptation**
   * Injected `A134C001` v5.1 targeting this board's `IntelSetup` (total length **`0x17CA`**, diagnostic variable `Sm17CAA134D`), supporting all-core turbo unlock and independent IA / CLR / SA `[-]` negative offsets (`5–110 mV`), with PL1/PL2 and PCU CSR power-limit synchronization;
   * Fixed `Overclocking Lock` with inverted logic to `RAW=1` (unlocked); `has_s3_option=false`, stock IFR `ACPI Sleep State` only offers `Suspend Disabled`, kept at stock default on the Sweet-Spot edition.
3. **Ported Native ReBAR `PciBus` + `Form 0x0081` Unlock & `$SPF` Sync + Dirty NVRAM Cleanup**
   * Ported native ReBAR `PciBus` from `Huananzhi-X99-TF-V3.0-ReBAR-Native`, relocated `Setup=0x4F` and bound `Above 4G Decoding @ Setup[0x17]`; all 4 default stores enabled `Above 4G` / `ReBAR`, disabled `CSM`, and unified OpROMs to UEFI — no `ReBarState.exe` needed after clearing CMOS;
   * Unlocked hidden overclocking / Page Policy / Memory Training / XE Ratio Limit menus; expanded `Platform` `.rsrc` slack and shifted `.reloc` for `Form 0x0081` (Memory Timings & Voltage Override), and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`;
   * Rebuilt live-dumped dirty NVRAM into a pure single-`StdDefaults` active store, syncing all 4 default storages: `FV[0] StdDefaults`, `9221315B`, `$SPF`, and `Setup/Platform IFR`; Sweet-Spot syncs `CPU C2` limit, disables `C3/C6` and PCIe ASPM/L1, while `_DEF` restores stock defaults.
4. **Chinese–English Reference Menus & SimSun 16px Bitmap Font**
   * Fully localized `AMITSE`, `Setup`, and `Platform` menus while keeping the `x-UEFI-AMI` language pack byte-for-byte intact; right-pane help keeps `[Original English Name]` on the first line plus `[本固件]` effective notes and `[Above 4G Decoding]` anti-garble warning;
   * Built a **`898`-glyph** (`103` narrow + `795` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch; verification results: `Modified FV[1] (0x90000..0x590000): 209 FFS checksums & 196 LZMA streams OK`, `SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0`, 0 terminology blacklist hits, 100% format-specifier parity, and all non-target regions byte-identical to stock.
5. **Microcode Set**
   * Retained microcodes: `0x0406F0 (rev=0x14)`, `0x0406F1 (rev=0xB000036)`, `0x0306F0 (rev=0xFFFF0017)`, `0x0306F1 (rev=0x14)`, supporting both E5 v3 turbo unlock and E5 v4 drop-in.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-ZX-X99D3-V1.2/
├─ ZXD3V12ZH_8M.bin                       # Sweet-Spot 8MB pure BIOS Region (Windows/DOS -bios flash)
├─ ZXD3V12ZH_DEF_8M.bin                   # Stock-Defaults 8MB pure BIOS Region (legacy GPU / mining-card compatible)
├─ FLASH_WINDOWS_ZXD3V12_BIOS_ONLY.bat    # Windows preferred: elevation + backup + verify + -bios flash + read-back verify
├─ X_ZXD3V12_BIOS_ONLY.bat                # DOS: backup + fpt -f ... -bios flash
├─ WIN11_MCUPDATE_TOGGLE.bat              # Win11 24H2/25H2 Microsoft-signed microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # Chinese & English documentation
└─ bak/
   └─ ZX_X99D3V1.2.rom                    # Stock 8MB pure BIOS Region base ($FID = KLX99109)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3V12ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB pure BIOS Region (preferred for `-bios`) | `4BF88E4772D4CC4327679871821C7CA9` | `07DDAB55AA3C5FE67AF3266E610C5B3E6CB342A51C7C5C1E6D30C085C6115941` |
| **`ZXD3V12ZH_DEF_8M.bin`** | `8,388,608` | Stock-Defaults 8MB pure BIOS Region (stock defaults, legacy/non-GOP GPU compatible) | `C92E8DBC48C6439785D0223741CDEBF2` | `809E1BAAAA4587B942E6BA028F1A45350D998E6BCA82CFB7A07DA7FC4DF43B2D` |
| [`bak/ZX_X99D3V1.2.rom`](bak/ZX_X99D3V1.2.rom) | `8,388,608` | Stock 8MB pure BIOS Region base (`$FID = KLX99109`, `2020-12-23`) | `7D173807FE95B23319352CA9DDE11971` | `4389AB526AA31FEE7708C9A3414A92854E19F65208FFF2BBBE533F5FD7A02E6F` |

</details>
