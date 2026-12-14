# HUANANZHI X99-TF V1.1 (Stock ME + `V3R v5.1` Compat Modded BIOS)

> **Supported Motherboard**: HUANANZHI `X99-TF V1.1` early revision (stock `$FID = GHX99014`, 2020-05-25, ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D403` / DDR3+DDR4 dual-mode / `NCT5532D` SIO, 16 MB SPI Flash)
> **Verification Status**: ⚠️ Pending real-hardware re-test (**first 8 MB byte-identical to stock V1.1 IFD/ME + rear 8 MB built from the hardware-verified `X99-TF V3R (v5.1)` BIOS**, avoiding legacy 2020-05 `PciBus` POST `A6` hang)
> **Quick Entry**: [📦 Download One-Click Flash Kit (Huananzhi-X99-TF-V1.1-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V1.1/Huananzhi-X99-TF-V1.1-flash-kit.zip) · [📄 Stock Base Backup](bak/HNX99TF_200525_original_E5C88C6F.bin) ｜ [中文说明](README.md)

Uses a **"Stock V1.1 first 8 MB IFD/ME + hardware-verified `X99-TF V3R (v5.1)` rear 8 MB BIOS"** hybrid architecture: preserves the exact [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) IFD/PCH Straps (`PCHSTRP0 = 0x0020D403`, `PCHSTRP16 = 0x00050000`) and ME `9.1.37.1002`, paired with the proven `V3R v5.1` 8 MB BIOS region (same 8-series chipset + `NCT5532D` SIO + DDR3/DDR4 dual-mode platform), bringing the 2021 Realtek UEFI UNDI driver, newer 14.3 KB `Nvme` + `NvmeDynamicSetup`, hardware-verified native ReBAR, and `A134C001 v5.1` (`PL1/PL2/Tau` + `SVID=Disabled` 145W fuse-wall bypass).

---

## ✨ What Do You Get After Flashing?

- ⚡ **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting (`v5.1`)**: Built-in `A134C001` v5-C turbo engine with the 3-site `PpmInitialize` anti-overwrite patch (plus `A134S3Pei`), supporting independent **Core (IA) / Ring-Cache (CLR) / System Agent (SA)** `[-]` negative offsets (`5–110 mV`), IFR `PL1/PL2` + `PL1 Tau` window, and `SVID Support = Disabled` (`0x8000079A` 145W `pcode` fuse bypass); preserves E5 v4 `0x0406F1 rev 0x0B000038` microcode.
- 🌐 **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; built-in `958`-glyph `SimSun 16px` bitmap font with 0 missing glyphs and 0 blacklisted terminology hits, plus custom `SnowMod-X99BIOS` header/footer bars and SMBIOS branding.
- 🚀 **Hardware-Verified Native ReBAR + Newer Storage/LAN Stack**: Inherits `V3R`'s hardware-verified V6.0 native `PciBus` ReBAR engine (with dedicated `Re-Size BAR Support` toggle enabled by default—**no need to run `ReBarState.exe`**), plus 2021 Realtek UEFI UNDI and newer `Nvme` / `NvmeDynamicSetup` / `AtaPassThru`.
- 🔓 **Hidden Overclocking & Memory Menus Unlocked**: Unlocks `OverClocking Feature` (`0x03F0`) and `XE Ratio Limit` (`0x0381`); `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `Memory Timings & Voltage Override` (`0x0081`) are already open from stock.
- 🛡️ **Out-of-the-Box Sweet-Spot Tuning + Dual Variant Choice**: The Sweet-Spot edition disables CSM by default, unifies OpROMs to UEFI, enables S3 resume (`ACPI Sleep State = S3`), sets Package C State to `C2`, and disables `C3/C6` and `PCH DMI ASPM`; Also includes the **`TF_V11ZH_DEF`** Stock-Defaults companion edition, compatible with **non-GOP / legacy GPUs**.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Target Batch & Anti-Cross-Flash Notice**: Designed for **HUANANZHI `X99-TF V1.1` (stock `$FID = GHX99014`, ME `9.1.37.1002`, `PCHSTRP0 = 0x0020D403`; V1.1 boards already running `V3R / G3X99916` can also upgrade directly)**. **NEVER flash onto `X99-TF V6.0 (HN368001)` or Koenao `EV3` boards!** Always power off and clear CMOS after flashing.
> 2. **Choose `[1]` or `[2]` When Flashing?**:
>    - **`[1]` Sweet-Spot Defaults Edition (`TF_V11ZH_8M.bin` / `TF_V11ZH.ROM`, recommended for modern UEFI GPUs)**: Disables CSM, enables Above 4G and native ReBAR by default, and applies turbo/C-State/ASPM tuning.
>    - **`[2]` Stock-Defaults Edition (`TF_V11ZH_DEF_8M.bin` / `TF_V11ZH_DEF.ROM`, legacy GPU / mining-card compatibility)**: Keeps all modded features and Chinese–English reference menus while restoring all 4 default stores to stock factory defaults (CSM enabled, Above 4G/ReBAR disabled)—**specifically prepared for legacy GPUs / non-GOP GPUs that black-screen when CSM is disabled**.
> 3. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: One-Click BIOS Flash
- **Windows Recommended (8 MB BIOS Region Only)**: Extract to a short ASCII-only path (e.g., `C:\TF_V11\`), right-click **`FLASH_WINDOWS_TF_V11_BIOS_ONLY.bat`** → **Run as administrator**, select `1` or `2` when prompted, and confirm with `Y`.
- **Full 16 MB / DOS Flashing**: For a full 16 MB flash in Windows, use `FLASH_WINDOWS_TF_V11_FULL.bat`; from a DOS boot drive, use `X_TF_V11.bat` (or `X_TF_V11_NOBACKUP.bat`). **If the board fails to POST/black-screens after flashing, do NOT run Windows flash scripts—use a SPI programmer to write the full 16 MB `TF_V11ZH.ROM` (or `TF_V11ZH_DEF.ROM` for non-GOP legacy GPUs); NEVER write `_8M.bin` to a 16 MB SPI chip via programmer.**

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
| `PL1/PL2 & Long Duration Time Window (Tau)` | Default `Auto` / `1s`; set `200W+` / `56s` if needed | To exceed 145W bursts, raise both PL1/PL2 wattage and set `PL1 Tau = 56` |
| `FIVR → SVID Support` (`SVID 调压通信支持`) | `Enabled` (default) or `Disabled` | Only set `Disabled` (sends `0x8000079A`) when VRM cooling is strong and you need sustained >145W past the `pcode` fuse wall |

> [!WARNING]
> **When adjusting voltage offsets, `偏移符号` (`Offset Prefix`) MUST be `[-]` (negative)!** Entering `[+]` will not take effect.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass
- Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`Y`** to enable the Microsoft-signed microcode bypass (press `R` anytime to restore; **never directly delete `System32\mcupdate_GenuineIntel.dll`**).

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Hybrid Compatibility Architecture (Stock V1.1 First 8 MB + Proven V3R Rear 8 MB)**
   - First 8 MB IFD/ME (`0x000000..0x7FFFFF`) is byte-identical to [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) (ME `9.1.37.1002`, `PCHSTRP0=0x0020D403`, `PCHSTRP16=0x00050000`, identical IFD BIOS boundary `0x800000..0xFFFFFF`).
   - Rear 8 MB BIOS Region (`0x800000..0xFFFFFF`) is byte-identical to the hardware-verified [`Huananzhi-X99-TF-V3.0-ReBAR-Native/TFZH_V3R_8M.bin`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/TFZH_V3R_8M.bin) (`_DEF` matches `TFZH_V3R_DEF_8M.bin`), preserving `NCT5532D` sensor/fan control, 2021 Realtek UEFI UNDI, newer 14.3 KB `Nvme` + `NvmeDynamicSetup`, and `SnowModBrandDxe` (`SnowMod-TF-V3R-v5.1`).
2. **`A134C001` v5-C + 3-Site `PpmInitialize` + `A134S3Pei`**
   - Injected `A134C001` v5-C targeting `IntelSetup` (`0x17CB` layout, diagnostic variable `TFV3RA134Dg`, including `PL1 Tau` and `SVID=Disabled` `0x8000079A` bypass) with little-endian DEPEX (`VariableWrite AND CpuCsrAccess`).
   - Patched `PpmInitialize` (`3FFCAE95`) at all 3 sites (PE CheckSum recalculated); injected 32-bit XIP `A134S3Pei` (`ImageBase=0xFFE93768`), keeping `ACPI Sleep State = S3 (2)` in Sweet-Spot edition.
3. **Hardware-Verified Native ReBAR + IFR Unlocks & 4-Store Defaults**
   - Uses `V3R`'s hardware-verified V6.0 native `PciBus` (`3C1DE39F`) with full `Setup` (`0x53`) relocation and dedicated `Re-Size BAR Support` toggle; synced across all 4 default stores (`FV[0]`, `9221315B`, `$SPF`, and `Setup/Platform` IFR).
4. **Precision Microcode Layout**
   - Free of `0x000306F2` (native `MSR 0x8B = 0` on E5 v3), preserving `0x0306F1 rev 0x80000013`, `0x0406F0 rev 0x14`, newer **E5 v4 `0x0406F1 rev 0x0B000038`**, `MPDT`, and `FIT`.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Huananzhi-X99-TF-V1.1/
├─ TF_V11ZH_8M.bin                      # Sweet-Spot 8MB BIOS-only region (preferred for Windows -bios)
├─ TF_V11ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS-only region (legacy GPU / mining card compatible)
├─ TF_V11ZH.ROM                         # Sweet-Spot 16MB full image
├─ TF_V11ZH_DEF.ROM                     # Stock-defaults 16MB full image
├─ FLASH_WINDOWS_TF_V11_BIOS_ONLY.bat   # Windows preferred: elevation + backup + 8MB verify + -bios flash + read-back verify
├─ FLASH_WINDOWS_TF_V11_FULL.bat        # Windows fallback: full 16MB flash
├─ X_TF_V11.bat / X_TF_V11_NOBACKUP.bat  # DOS flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat           # Win11 microcode bypass toggle
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ HNX99TF_200525_original_E5C88C6F.bin                       # Stock 16MB base image ($FID = GHX99014)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TF_V11ZH.ROM`** | `16,777,216` | Sweet-Spot 16MB full image (V1.1 Stock ME + V3R v5.1 BIOS) | `15202dc5374640d7a4ab8e2e42112763` | `38fbd0416464e53078bc4acd43ef835e43bcf73cf74a3ab8f3b508fb3f7725b3` |
| **`TF_V11ZH_8M.bin`** | `8,388,608` | Sweet-Spot 8MB BIOS-only Region (V3R v5.1) | `d90ce8f48082a1aad7d8c6a30fa548d2` | `9885daa11e6f1e8d5864ae29c5d3dc074c7c6701780fa762afccd52ca566ffc2` |
| **`TF_V11ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (V1.1 Stock ME + V3R `_DEF`) | `e7b41db6626bd1c5ce944124af204999` | `0c89c030931ac9ae3999418a870778b729683a1c5c7b56013a4466cbcbafb6e0` |
| **`TF_V11ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (V3R `_DEF`, legacy GPU) | `f4f1a92fe5a892ed73cbb072c813999e` | `0b36cce97f49756ea9706b5c0f4100e5e8217ac697e8e08dbdfab5ea4971229e` |
| [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) | `16,777,216` | Stock 16MB base image (`GHX99014`) | `64d9745d13d8a9197f8f63ec6c607f3c` | `7e9d25443d5955e990f5f24cd1e7288d82e6655eb9c0f9f8c1ec5851de6a1c5d` |

</details>
