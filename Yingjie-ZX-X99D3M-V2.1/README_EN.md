# YINGJIE ZX-X99D3M V2.1 (`9D3MR202` Modded BIOS)

> **Supported Motherboard**: YINGJIE `ZX-X99D3M V2.1` (`$FID = 9D3MR202`, 2026-01-29 factory base, 8-series chipset ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783` / Quad-channel DDR3, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, and instruction-level static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Yingjie-ZX-X99D3M-V2.1-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip) · [📄 Stock 16MB Base Backup](bak/yijieX99D3MBIOS.rom) · [🔗 Requested in Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24) ｜ [中文说明](README.md)

Deeply customized from the YINGJIE `ZX-X99D3M V2.1` stock 16 MB hardware dump [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom) (`$FID = 9D3MR202`, 2026-01-29) submitted in [Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24). **Preserves your board's native quad-channel DDR3 memory routing and PCIe/display initialization**—eliminating the missing-channel and DisplayPort issues caused by cross-flashing Koenao firmware—while enabling full Chinese UI, 3-rail undervolting, all-core turbo unlock, and native ReBAR out of the box.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5-C turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1 rev 0x0B000036` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `901`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Stock Native ReBAR Out of the Box**: Retains the stock native `PciBus` ReBAR engine (`Setup[0x36]` / `Setup[0x37]`) and enables it by default, taking effect automatically after clearing CMOS—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Removes hide restrictions on `超频设置` (`0x03F0`), `页面策略` (`0x007D`), `内存训练` (`0x007E`), and `XE 倍频限制` (`0x0381`), and inserts the **`内存时序与电压手动调节` (`0x0081` / `Memory Timings & Voltage Override`)** entry inside `内存设置` (`0x0004` / `Memory Configuration`) with all 2,111 `$SPF` pointers synchronized.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, aligns Mode 0 to `800×600`, sets Package C State to `C2`, disables `C3/C6` and `PCH DMI ASPM`, and rebuilds the stock live-dump's 186 dirty NVARs into a clean `StdDefaults`-only `FV[0]`; also includes the **`YJD3MZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Strict Batch Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). Before flashing, verify your PCB silkscreen reads **YINGJIE `ZX-X99D3M V2.1` (`$FID = 9D3MR202`, 2026-01-29, 8-series ME `9.1.37.1002`, quad-channel DDR3, 16 MB SPI Flash)**. **NEVER cross-flash with Koenao `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)` or other `X99D3` variants!**
> 2. **Recovering from Cross-Flashing Another Brand's BIOS**: If you previously cross-flashed Koenao `XD3201` or another vendor's firmware, flash **`YJD3MZH_8M.bin`** (or use a SPI programmer to write the full 16 MB **`YJD3MZH.ROM`**) and **power off and clear CMOS**. If the board fails to POST or hangs on a POST code, do NOT run Windows flash scripts—use an external SPI programmer to write the full 16 MB **`YJD3MZH.ROM`** (or **`YJD3MZH_DEF.ROM`** for non-GOP legacy GPUs).
> 3. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`YJD3MZH_8M.bin` / `YJD3MZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`YJD3MZH_DEF_8M.bin` / `YJD3MZH_DEF.ROM`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\YJD3M\`), right-click **`FLASH_WINDOWS_YJD3M_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: For a full 16 MB flash in Windows, use `FLASH_WINDOWS_YJD3M_FULL.bat`; from a DOS boot drive, use `X_YJD3M.bat` (or `X_YJD3M_NOBACKUP.bat` if already backed up).

### Step 2: Clear CMOS & Beginner Undervolting Guide
1. After flashing and rebooting, **power off and clear CMOS** (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and reboot).
2. Default undervolts start safely at `0 mV`; to undervolt for lower temps, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`):

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Value (Beginner) | Plain-English Description |
|---|---|---|
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Master switch for turbo unlock & undervolting |
| `核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` auto-unlocks max all-core turbo |
| `核心电压偏移` / `偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `60` / **`[-]`** | Supports `5–110 mV` negative offset; start stress testing at `-40 mV` |
| `环形总线电压偏移` / `偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `30` ~ `45` / **`[-]`** | Keep cache undervolt conservative to avoid WHEA errors (`5–110 mV`) |
| `Uncore (SA) 电压偏移` / `偏移符号` (`Uncore (SA) Voltage Offset` / `Offset Prefix`) | `0` or `20` ~ `30` / **`[-]`** | Independent System Agent undervolt; keep conservative or `0` for quad-channel DDR3 |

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
   - The first 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-for-byte identical to stock [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom); completely preserves `SioDxeInit`, `GenericSio`, onboard LAN/audio drivers, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer bars in PE and `.rsrc` updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-YJD3M-v5.1`) to update SMBIOS Type 0/1/2 Str 3/11 (preserving Type 2 Str 1/2).
   - `GraphicsConsole` (`43E7ABDD`) and `CsmVideo` (`29CF55F8`) Mode 0 patched from `640×480` to `800×600`.
2. **`A134C001` v5-C + 3-Site `PpmInitialize` Anti-Overwrite + `A134S3Pei`**
   - Injected `A134C001` v5-C (`VariableWrite AND CpuCsrAccess` little-endian DEPEX) targeting this board's `IntelSetup` (total length `0x17CA`: `OverClocking Feature=0x161E`, `Core Max OC=0x1640`, `Core Offset/Prefix=0x1644/0x1646`, `CLR Max OC=0x167B`, `CLR Offset/Prefix=0x167F/0x1681`, `CLR Min=0x17A6`, `SA Offset/Prefix=0x1684/0x1686`, `PL1=0x13B5/0x13B7`, `PL2=0x13BB/0x13BC`).
   - `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) precisely matched and patched at 3 sites against `1.0x/1.2x` power-limit overwrites and `ExitPmAuth` `0x0A0040EC[31]` locking (PE CheckSum recalculated).
   - Injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFEDE7F8`) into `FV[3]` PAD before VTF without moving microcode or VTF (`Setup[0x2A]` kept at `0` because stock IFR only exposes `Suspend Disabled`).
3. **Native ReBAR + IFR Unlocks & `$SPF` Offset Shifting + 4-Store Defaults**
   - Stock `PciBus` (`3C1DE39F`) already includes native ReBAR (reading `Setup[0x36]/[0x37]`) and is left untouched.
   - Unlocked `0x03F0`, `0x007D`, `0x007E`, and `0x0381`, inserted a 15-byte `EFI_IFR_REF` (`QID=0x2852`) in `Form 0x0004` to expose **`0x0081` (Memory Timings & Voltage Override)**, shifted 2,111 Platform IFR pointers and the FormSet length table (`206978 -> 206993`) in `$SPF` (`FE612B72`) by `+15` bytes, appended `CONTROL_INFO`, and fixed `Page 0x0081` `PageParentID`.
   - Rebuilt stock live-dumped `FV[0]` (186 dirty NVARs) into a clean single-`StdDefaults` active volume and erased `FV[1]` to `0xFF`, synchronized `9221315B` (skipping the 6-byte shadow `Setup`) + `$SPF` (14 controls including explicit `ndef` entries) + `Setup/Platform` IFR (including explicit `0x5B` `EFI_IFR_DEFAULT`, inverted `Overclocking Lock = 1`, and `OpROM = UEFI`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x43`, keeping `0x0406F0`, `0x0406F1 rev 0x0B000036` (E5 v4), `0x0306F0`, `0x0306F1`, and `MPDT`, and updated `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Yingjie-ZX-X99D3M-V2.1/
├─ YJD3MZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ YJD3MZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ YJD3MZH.ROM                         # Sweet-Spot 16MB full image
├─ YJD3MZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ FLASH_WINDOWS_YJD3M_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ FLASH_WINDOWS_YJD3M_FULL.bat        # Windows fallback: full 16MB flash
├─ X_YJD3M.bat / X_YJD3M_NOBACKUP.bat  # DOS flash scripts
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ yijieX99D3MBIOS.rom              # Stock 16MB backup base image ($FID = 9D3MR202, 2026-01-29)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YJD3MZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `0a41235f4fec1bc4ea4fa35b33ede381` | `1bd2938fe77560ed6bfd48a166095dd845ab2679c3bda7d18f6c120f15f88440` |
| **`YJD3MZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `9e86647ee046bac563c69935148ae2c6` | `452ff483cf4fb83f51910588d2c57159948cd178706597594a7e0635cb6825ff` |
| **`YJD3MZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `5053c5ca6f75f2f7f1650d7bff58fac6` | `0aa7f55473e68d4d7989c66c057ac647d0b0eb387711806c6544c3b95b64991e` |
| **`YJD3MZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `eba83efc78decf90b27484d4e63605dc` | `d5fa4d22227feeee63bc5e46e128a4166ff31ce533d55f918222b60be9dba9a8` |
| [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom) | `16,777,216` | Stock 16MB backup base image (`9D3MR202`) | `ed610f48362115eeca91c6aab09a6b7f` | `203c9d029749b93d3f0b66c2f2c2d99272b243e64ef49797595d36e1f7b44506` |

</details>
