# AIGO X99L D3 V1.0 (`AGX99111` Modded BIOS)

> **Supported Motherboard**: aigo `X99L D3 V1.0` (`$FID = AGX99111`, 8-series ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783` / DDR3, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Aigo-X99L-D3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Aigo-X99L-D3/Aigo-X99L-D3-flash-kit.zip) · [📄 Stock Base Backup](bak/AGX99111_stock.rom) ｜ [中文说明](README.md)

Deeply customized from the aigo `X99L D3 V1.0` stock 16 MB hardware dump [`bak/AGX99111_stock.rom`](bak/AGX99111_stock.rom) (`$FID = AGX99111`). Cleans 494 dirty live-dumped NVARs into a pure single-`StdDefaults` `FV[0]`, restores the hidden memory timings menu, and brings transplanted native ReBAR plus v5.1 3-rail undervolting & all-core turbo out of the box.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5-C turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `887`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box**: Transplanted native `PciBus` ReBAR engine from `X99-TF V3R` with `Setup` buffer size (`0x4F`), both `Above 4G` / `ReBAR` policy reads bound to `Setup[0x17]`, and missing SR-IOV slot zero-guarded; enabled by default with **no need for `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks `OverClocking Feature` (`0x03F0`), `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `XE Ratio Limit` (`0x0381`), and inserts **`Memory Timings & Voltage Override` (`0x0081`)** into `Memory Configuration` (`0x0004`) with full `$SPF` synchronization.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: Cleans dirty `FV[0]/FV[1]` NVARs into a pure single-`StdDefaults` `FV[0]`; Sweet-Spot edition disables CSM, unifies OpROMs to UEFI, sets inverted `Overclocking Lock` to Disabled, sets Package C State to `C2`, and disables `C3/C6` & `PCH DMI ASPM`; Also includes the **`X99LD3ZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Strict Batch Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). Before flashing, confirm your board is **aigo `X99L D3 V1.0` (DDR3, `$FID = AGX99111`, 8-series ME `9.1.37.1002`)**. **NEVER cross-flash with C612-based `Aigo-X99-D3MAX (X9MD3001)`!**
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`X99LD3ZH_8M.bin` / `X99LD3ZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`X99LD3ZH_DEF_8M.bin` / `X99LD3ZH_DEF.ROM`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\X99LD3\`), right-click **`FLASH_WINDOWS_X99LD3_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: For a full 16 MB flash in Windows, use `FLASH_WINDOWS_X99LD3_FULL.bat`; from a DOS boot drive, use `X_X99LD3.bat` (or `X_X99LD3_NOBACKUP.bat`). **If the board fails to POST/black-screens after flashing, do NOT run Windows flash scripts—use a SPI programmer to write the full 16 MB `X99LD3ZH.ROM` (or `X99LD3ZH_DEF.ROM` for non-GOP legacy GPUs); NEVER write `_8M.bin` to a 16 MB SPI chip via programmer.**

### Step 2: Clear CMOS & Beginner Undervolting Guide
1. After flashing and rebooting, **power off and clear CMOS** (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and reboot).
2. Default undervolts start safely at `0 mV`; to undervolt for lower temps, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win10/11 Microcode Safe Bypass
- Run **`WIN10_11_MCUPDATE_TOGGLE.bat`** and press **`Y`** to enable the Microsoft-signed microcode bypass (press `R` anytime to restore; **never directly delete `System32\mcupdate_GenuineIntel.dll`**).

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Stock Hardware Base & SnowMod Branding**
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-identical to [`bak/AGX99111_stock.rom`](bak/AGX99111_stock.rom); preserves stock `SioDxeInit`, `GenericSio`, boot logo (`7BB28B99`), and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer updated to `SnowMod-X99BIOS`; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-X99LD3-v5.1`).
2. **`A134C001` v5-C + 3-Site `PpmInitialize` + `A134S3Pei`**
   - Injected `A134C001` v5-C targeting `IntelSetup` (`0x17CA` layout) with little-endian DEPEX.
   - Patched `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) at all 3 sites; injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFEC8B88`; `Setup[0x0A]` kept at `0`).
3. **Transplanted Native ReBAR + IFR Unlocks & `$SPF` Sync + Clean NVRAM**
   - Transplanted `TF V3R` native `PciBus` (`3C1DE39F`), relocated `Setup` buffer size (`0x53 -> 0x4F`), remapped all 32 target `Setup` offsets (zero-guarding the absent `+5` slot), and bound both `Above 4G` and `ReBAR` reads to `Setup[0x17]`.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`; inserted 15B `EFI_IFR_REF` (`QID=0x2852`) for `Form 0x0081` (expanding `.rsrc` and shifting `.reloc`), and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`.
   - Rebuilt live-dumped `FV[0]` (214 NVARs) + `FV[1]` (280 NVARs) into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]` to `0xFF`; synced all 4 default stores (including inverted `Overclocking Lock = 1` and `OpROM=UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0306F0`, `0x0306F1`, `0x0406F0`, **E5 v4 `0x0406F1 rev 0x0B000036`**, `MPDT`, and `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Aigo-X99L-D3/
├─ X99LD3ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ X99LD3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ X99LD3ZH.ROM                         # Sweet-Spot 16MB full image
├─ X99LD3ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ FLASH_WINDOWS_X99LD3_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ FLASH_WINDOWS_X99LD3_FULL.bat        # Windows fallback: full 16MB flash
├─ X_X99LD3.bat / X_X99LD3_NOBACKUP.bat  # DOS flash scripts
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ AGX99111_stock.rom                       # Stock 16MB base image ($FID = AGX99111)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`X99LD3ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `3267f4908f58aae0b768e0cf88bb6651` | `0f84b5d2f9528ceb7db083953d007a6016bb622f75e73a0ff42742d83a004a3e` |
| **`X99LD3ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `44ce72d11427e215241a0ebd220e1f6d` | `3330cd4f52593830581e15e921326ed188326635b6fd6429f5bb5ac2caa5471a` |
| **`X99LD3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `3660a7239e17df5797e9d79aeec9aab2` | `98d01de436abc4da01d88e61fae66241ac4f4053146de03a208f8e53d5795562` |
| **`X99LD3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `37b77319f82fd73be9e686490654c01c` | `497d712a6e862cfdd7068bcaea1380b71bd00cfb2f0957abd53477143b6028c8` |
| [`bak/AGX99111_stock.rom`](bak/AGX99111_stock.rom) | `16,777,216` | Stock 16MB base image (`AGX99111`) | `4ca4f1b07465205d4a3995df8163a455` | `ded865af9a3101edcd41a19272427435ce2e1db9a2a6ff50599f966176b94ba0` |

</details>
