# KOENAO ZX-X99D3 V1.5 (`KLX99117` 8MB-Only Modded BIOS)

> **Supported Motherboard**: KOENAO `ZX-X99D3 V1.5` (`$FID = KLX99117`, Quad-channel DDR3, **8 MB Pure BIOS Region**)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Koenao-ZX-X99D3-V1.5-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V1.5/Koenao-ZX-X99D3-V1.5-flash-kit.zip) · [📄 Stock Base Backup](bak/afuwin.rom) ｜ [中文说明](README.md)

Deeply customized from the KOENAO `ZX-X99D3 V1.5` stock 8 MB pure BIOS Region image [`bak/afuwin.rom`](bak/afuwin.rom) (`$FID = KLX99117`). Cleans 1,606 dirty live-dumped NVAR records into a pure single-`StdDefaults` active NVRAM volume, restores the hidden memory timings menu, aligns Mode 0 display to `800×600`, and retains stock native ReBAR with v5.1 3-rail undervolting + all-core turbo.

> [!IMPORTANT]
> **8 MB Pure BIOS Region Notice**: The factory base image is an 8 MB pure BIOS Region dump (without the first 8 MB IFD/ME). Accordingly, this kit **provides 8 MB images (`ZXD3V15ZH_8M.bin` / `ZXD3V15ZH_DEF_8M.bin`) and `-bios` flash scripts ONLY**, preserving your board's original IFD/ME.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5-C turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `887`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box**: Disassembly-verified stock native `PciBus` ReBAR (`69,216 B`, reading `Setup[0x1D]` / `Setup[0x1E]`) is kept untouched and enabled by default—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks `OverClocking Feature` (`0x03F0`), `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `XE Ratio Limit` (`0x0381`), and inserts **`Memory Timings & Voltage Override` (`0x0081`)** into `Memory Configuration` (`0x0004`) with full `$SPF` synchronization.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: Patches `GraphicsConsole` & `CsmVideo` Mode 0 from `640×480` to `800×600`; cleans dirty `FV[0]/FV[1]` NVARs into a pure single-`StdDefaults` `FV[0]`; Sweet-Spot edition disables CSM, unifies OpROMs to UEFI, sets `C2` and disables `C3/C6` & `ASPM`; Also includes the **`ZXD3V15ZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Strict Batch Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). Before flashing, confirm your board is **KOENAO `ZX-X99D3 V1.5` (`$FID = KLX99117`, DDR3)**. This kit contains 8 MB BIOS-region images ONLY (`ZXD3V15ZH_8M.bin` / `ZXD3V15ZH_DEF_8M.bin`). **NEVER cross-flash with `ZX-X99D3 V2.0 (JX9D3205 / X99D3201)` or YINGJIE `ZX-X99D3M V2.1 (9D3MR202)`!**
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`ZXD3V15ZH_8M.bin`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`ZXD3V15ZH_DEF_8M.bin`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\ZXD3V15\`), right-click **`FLASH_WINDOWS_ZXD3V15_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`; from a DOS boot drive, use `X_ZXD3V15_BIOS_ONLY.bat` (`-bios`).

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

1. **8 MB Pure BIOS Base, Display Alignment & SnowMod Branding**
   - Built from 8 MB pure BIOS Region [`bak/afuwin.rom`](bak/afuwin.rom) (`$FID = KLX99117`); preserves static SMBIOS (`DAF4BF89`), SIO drivers, and stock native `PciBus` (`3C1DE39F`).
   - Patched `GraphicsConsole` (`43E7ABDD` @ `0x1FCC`) and `CsmVideo` (`29CF55F8` @ `0xADC`) Mode 0 from `640×480` to `800×600`.
   - `AMITSE.efi` (`B1DA0ADF`) header/footer updated to `SnowMod-X99BIOS`; injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-ZXD3V15-v5.1`).
2. **`A134C001` v5-C + 3-Site `PpmInitialize` + `A134S3Pei`**
   - Injected `A134C001` v5-C targeting `IntelSetup` (`0x17CA` layout) with little-endian DEPEX.
   - Patched `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) at all 3 sites; injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFEC9398`; `Setup[0x0A]` kept at `0`).
3. **Stock Native ReBAR + IFR Unlocks & `$SPF` Sync + Clean NVRAM**
   - Keeps stock native ReBAR `PciBus` (`Setup[0x1D]` / `Setup[0x1E]`) untouched and enabled by default.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`; inserted 15B `EFI_IFR_REF` (`QID=0x2852`) for `Form 0x0081` (cleanly expanding `Platform` `.rsrc` and shifting `.reloc`), and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`.
   - Rebuilt live-dumped `FV[0]` (590 NVARs) + `FV[1]` (1016 NVARs) into a pure single-`StdDefaults` `FV[0]` and erased `FV[1]` to `0xFF`; synced all 4 default stores (including inverted `Overclocking Lock = 1` and `OpROM=UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0306F0`, `0x0306F1`, `0x0406F0`, **E5 v4 `0x0406F1 rev 0x0B000036`**, `MPDT`, and `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-ZX-X99D3-V1.5/
├─ ZXD3V15ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (Windows/DOS -bios flash)
├─ ZXD3V15ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU compatible)
├─ FLASH_WINDOWS_ZXD3V15_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ X_ZXD3V15_BIOS_ONLY.bat               # DOS: backup + fpt -f ZXD3V15ZH_8M.bin -bios
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ afuwin.rom                       # Stock 8MB pure BIOS Region base image ($FID = KLX99117)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3V15ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `f38acf7856e94d544a003e21c0a30842` | `4fdb7728da2358e1e32e0365dd85d854f5707d39b3536add3359da8ada5d0e99` |
| **`ZXD3V15ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `7c7e301d37af108656992e4b80f57963` | `23bd811e67f50beb89626490e6cca90b4eb30cdebe5149898a6963695bed53b3` |
| [`bak/afuwin.rom`](bak/afuwin.rom) | `8,388,608` | Stock 8MB BIOS-only base image (`KLX99117`) | `e6755117c0bbc53cd78b2bf4d0d39e29` | `0a2648b508b18e7052a57a997ddcec4d330323fabe4895081a4b79037b12f11c` |

</details>
