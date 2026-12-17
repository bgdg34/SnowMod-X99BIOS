# HUANANZHI X99-8M-T V1.3 (`X98MT005` Modded BIOS)

> **Supported Motherboard**: HUANANZHI `X99-8M-T V1.3` (`$FID = X98MT005`, `12/01/2022` factory base, ME `9.1.30.1008` / `PCHSTRP0 = 0x0020D7A2` / DDR3 / `NCT5532D` + `ALC897`, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Huananzhi-X99-8M-T-V1.3-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-8M-T-V1.3/Huananzhi-X99-8M-T-V1.3-flash-kit.zip) · [📄 Stock Base Backup](bak/8MTV13.bin) ｜ [中文说明](README.md)

Deeply customized from the official HUANANZHI `X99-8M-T V1.3` (`12/01/2022`, ALC897, Graphic Logo) stock 16 MB firmware [`bak/8MTV13.bin`](bak/8MTV13.bin) (`$FID = X98MT005`). Preserves the stock graphic boot logo, `NCT5532D` Super I/O, and `ALC897` audio initialization while adding native ReBAR, bilingual Chinese menus, and v5.1 3-rail undervolting + all-core turbo.

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5-C turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), and syncing IFR PL1/PL2 and PCU CSR power limits; also preserves E5 v4 `0x0406F1` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `907`-glyph `SimSun 16px` bitmap font from scratch with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Native ReBAR Out of the Box**: Transplanted native `PciBus` ReBAR engine from `X99-TF V3R` with `Setup` buffer size (`0x7D`) and both `Above 4G` / `ReBAR` policy reads relocated to `Setup[0x47]` and enabled by default—**no need to run `ReBarState.exe`**.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks both `SuppressIf` and `GrayOutIf` gates on `OverClocking Feature` (`0x03F0`), unlocks `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `XE Ratio Limit` (`0x0381`), and inserts **`Memory Timings & Voltage Override` (`0x0081`)** into `Memory Configuration` (`0x0004`) with full `$SPF` synchronization.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, sets inverted `Overclocking Lock` to Disabled, sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; Also includes the **`8MTZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Untested Notice & Strict Batch Verification**: This firmware is **⚠️ not yet hardware-tested** (all checksums, LZMA streams, bitmap font checks, 4-store default synchronization, `UEFIExtract`, and `audit-ffs` static audits passed; real-hardware feedback is pending). Before flashing, confirm your board PCB silkscreen reads **HUANANZHI `X99-8M-T V1.3` (DDR3, `$FID = X98MT005`, `12/01/2022`, ME `9.1.30.1008`)**. **NEVER cross-flash onto DDR4 `X99-8M-F` or other HUANANZHI X99 boards!**
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`8MTZH_8M.bin` / `8MTZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`8MTZH_DEF_8M.bin` / `8MTZH_DEF.ROM`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\8MT\`), right-click **`FLASH_WINDOWS_8MT_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: For a full 16 MB flash in Windows, use `FLASH_WINDOWS_8MT_FULL.bat`; from a DOS boot drive, use `X_8MT.bat` (or `X_8MT_NOBACKUP.bat`). **If the board fails to POST/black-screens after flashing, do NOT run Windows flash scripts—use a SPI programmer to write the full 16 MB `8MTZH.ROM` (or `8MTZH_DEF.ROM` for non-GOP legacy GPUs); NEVER write `_8M.bin` to a 16 MB SPI chip via programmer.**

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
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-identical to [`bak/8MTV13.bin`](bak/8MTV13.bin); preserves stock graphic splash logo (`7BB28B99`), `NCT5532D`, `ALC897`, and static SMBIOS (`DAF4BF89`).
   - `AMITSE.efi` (`B1DA0ADF`) header/footer updated to `SnowMod-X99BIOS` (PE CheckSum recalculated); injected `SnowModBrandDxe` (`5A90D301`, `SnowMod-8MT-V13-v5.1`).
2. **`A134C001` v5-C + 3-Site `PpmInitialize` + `A134S3Pei`**
   - Injected `A134C001` v5-C targeting `IntelSetup` (`0x17CB` layout) with little-endian DEPEX.
   - Patched `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) at all 3 sites; injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFEADD48`; `Setup[0x2A]` kept at `0` because stock IFR only exposes `Suspend Disabled`).
3. **Transplanted Native ReBAR + IFR Unlocks & `$SPF` Sync + 4-Store Defaults**
   - Transplanted `TF V3R` native `PciBus` (`3C1DE39F`), relocated `Setup` buffer size (`0x53 -> 0x7D`), remapped all 33 `Setup` offsets, and bound both `Above 4G` and `ReBAR` reads to `Setup[0x47]`.
   - Unlocked `0x03F0` (including `GrayOutIf`), `0x007D`, `0x007E`, and `0x0381`, inserted 15B `EFI_IFR_REF` (`QID=0x2852`) for `Form 0x0081` (`Memory Timings & Voltage Override`) and synchronized `$SPF` `IfrInfo`, `CONTROL_INFO`, and `PageParentID`; synced all 4 default stores (including inverted `Overclocking Lock = 1`).
4. **Precision Microcode Cleanup**
   - Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1`, `0x0406F0`, **E5 v4 `0x0406F1 rev 0x0B000038`**, `MPDT`, and `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Huananzhi-X99-8M-T-V1.3/
├─ 8MTZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ 8MTZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ 8MTZH.ROM                         # Sweet-Spot 16MB full image
├─ 8MTZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ FLASH_WINDOWS_8MT_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ FLASH_WINDOWS_8MT_FULL.bat        # Windows fallback: full 16MB flash
├─ X_8MT.bat / X_8MT_NOBACKUP.bat  # DOS flash scripts
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ 8MTV13.bin                       # Stock 16MB base image ($FID = X98MT005)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`8MTZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image | `d3ad27ac9b183409124abdb39d341e1b` | `e453cdaa1a7d458b16512a5859c6387cf6a865ff7a595faf5e8d6446d7bb0b1c` |
| **`8MTZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region | `0bdcd9eaa06b4d2395e6ae80ba4a0d82` | `f5a96cd3ab2a02725004df0a2d3c0db7153ccdfc67990c52e15a37279b0ff527` |
| **`8MTZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (legacy GPU compatible) | `d44af2c841f9b382848990046f59b897` | `150a1cc837f8a1b26f0130d60d983c180bd5f63272fc01af1e0a3c9a1acbb096` |
| **`8MTZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (legacy GPU compatible) | `df3ed21c1f71899a080ef8a9f2560f2f` | `73b960ddb5a8df737b65617546d4e06942f9671e3384fc023d6ee4befbb62d3c` |
| [`bak/8MTV13.bin`](bak/8MTV13.bin) | `16,777,216` | Stock 16MB base image (`X98MT005`) | `d6891fa9de5b152aa62641e237bbeddb` | `4d227726d2fd216845742d536b49d8cc7c664e16ef792310f028758879c645f8` |

</details>
