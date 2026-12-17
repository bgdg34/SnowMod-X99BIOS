# HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (LGA2011-3 DDR4, 12-layer PCB, 8+8 phase VRM, dual RTL8125BG 2.5GbE, `$FID = X9F8P009`, `2023-12-12`, 16 MB SPI Flash) ｜ **Verification Status**: ✅ Community-tested (verified by GitHub user [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453): dual-socket boot, 38x all-core turbo unlock, native ReBAR variant, and thermals all working; ~30x under full load with PL Auto is normal fused-TDP power-limit behavior)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-F8D-PLUS-V1.3/X99-F8D-PLUS-V1.3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official HUANANZHI **X99-F8D PLUS V1.3** stock BIOS [`bak/F8DPV13.bin`](bak/F8DPV13.bin) (`$FID = X9F8P009`, `2023-12-12`, C612 SPS `3.72.0.0`), preserving stock IFD/ME, SMBIOS/DMI hardware identifiers, Super I/O, and dual RTL8125BG 2.5GbE support; provides Chinese–English reference & annotation UI, dual-socket `A134C001` v5.1 + `F8dpMpAll` dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `810` wide, `913` glyphs total) with **0 missing glyphs**.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & S3 Resume**: Integrates `A134C001` v5.1, `F8dpMpAll` dual-socket sync driver, and `A134S3Pei` S3 resume driver, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` fused TDP, clamped at `300W/350W`) work from the BIOS menu; automatically skips multiplier unlock on E5 v4 while retaining voltage tuning.
- **Stock Native Resizable BAR (No Tool Required)**: Uses the stock `PciBus` (`69,312 B`) native ReBAR engine (PCIe ExtCap `0x15` enumeration); the Sweet-Spot variant enables `Above 4G Decoding`, `Re-Size BAR Support`, and `UEFI OpROM` with `CSM` disabled by default.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removes `0x306F2` from `FV[2]` microcode (`17088572`) while preserving E5 v4 `0x0406F1`, `MPDT`, and `FIT`; unlocks `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.
- **Win10/11 Microcode Safe Bypass**: Bundles `WIN10_11_MCUPDATE_TOGGLE.bat` using a Microsoft WHQL-signed placeholder.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check PCB Revision — NEVER Cross-Flash Older F8D Revisions**: This firmware is strictly for **HUANANZHI X99-F8D PLUS V1.3 Dual-Socket (`$FID = X9F8P009`, `2023-12-12`, dual 2.5GbE, 16 MB SPI Flash)**. **NEVER flash onto `X99-F8D V2.0` (`X9F8D006`) or `X99-F8D V3.x` (`X9F8D012`)**. Now **✅ Community-tested** (GitHub user [GaleFu](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453) confirmed dual-socket boot, 38x turbo unlock, native ReBAR, and normal thermals; ~30x under full load at default `PL = Auto` is normal fused-TDP behavior) — still verify your board revision and back up first.
> 2. **Choose `[1]` or `[2]` Based on Your GPU**:
>    - Modern UEFI GOP GPUs + GPT OS drives: choose **`[1]` Sweet-Spot Default** (`F8DPZH_8M.bin`, CSM off, Above 4G/native ReBAR on);
>    - Legacy/non-GOP GPUs or MBR boot: choose **`[2]` Stock-Defaults Variant** (`F8DPZH_DEF_8M.bin`, keeps all mods/menus/localization while reverting defaults to stock).
> 3. **Strongly Recommend Flashing Only the 8 MB BIOS Region**: Run **`FLASH_WINDOWS_F8DP_BIOS_ONLY.bat`** first (auto-backup `BACKUP_BIOS_PRE_F8DP.BIN` + 8MB boundary guard + `SHA256` verify). For an external SPI programmer clip, always write the full 16 MB `.ROM` (never clip-flash `_8M.bin`).
> 4. **Prevent Garbled Chinese BIOS Text**: On `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Switch `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`. Clear CMOS to recover if garbled.

---

## 🚀 3-Step Flash & Quick Start

1. Extract to a **short ASCII-only path** (e.g., `D:\F8DP\`), right-click **`FLASH_WINDOWS_F8DP_BIOS_ONLY.bat`** → **Run as administrator**, select **`1`** (or **`2`**), and confirm with **`Y`**. (Full 16 MB: `FLASH_WINDOWS_F8DP_FULL.bat`; DOS: `X_F8DP.bat`.)
2. Power off and clear CMOS (or press `F3` → `F4` in BIOS), then tune **`Intel 平台设置 → 超频设置`** (`F8dpMpAll` automatically syncs to both CPUs). **`偏移符号` (`Offset Prefix`) MUST be `[-]`**.
3. Windows 10/11 users running E5 v3 turbo unlock should run **`WIN10_11_MCUPDATE_TOGGLE.bat`** as Administrator and press **`Y`**.

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning**: `v5.1` defaults `PL1 / PL2` to **`Auto`** (CPU factory fused TDP) and **`PL1 Tau` to `1 s`**. Raising PL1/PL2 wattage and extending `PL1 Tau` (e.g., `56 s`) increases heat rapidly — never stress weak or poorly cooled VRMs blindly.

---

## 🔧 Technical Details, File List & Checksums

<details>
<summary>⚙️ Click to expand: Architecture & Checksums</summary>

1. **Dual-Socket Stack (`A134C001` v5.1 + `F8dpMpAll` + `A134S3Pei`)**: `IntelSetup` `0x17EC` (`OC_FEATURE=0x163F`, `CORE_MV=0x1665`, `CLR_MV=0x16A0`, `SA_MV=0x16A5`), `F8dpA134Dig` / `F8dpMpAll` (`425CA10D`) + `A134S3Pei` in `FV[2]`.
2. **`PpmInitialize` (`3FFCAE95`) 3-Site Patch**: `15,040 B` `sigA` (`+0x1FA0`, `+0x3003`, `+0x32D2`) with PE `CheckSum` recomputed and outer `0x13 DXE_DEPEX` preserved.
3. **Microcode & FIT**: Removed `0x306F2` rev `0x3D` (`0x8400` B) from `FV[2]` `17088572`, kept E5 v4 `0x0406F1` rev `0xB000038` & `MPDT`, updated `FIT` (left `FV[1]` empty microcode placeholder untouched).
4. **Branding (`AMITSE` + `SnowModBrandDxe`)**: Patched `AMITSE.efi` banners & hotkey (`<DEL> / <F7>`); injected `SnowModBrandDxe` (`SnowMod-F8DP-v5.1`, preserving stock Type 2 `HUANANZHI / X99-F8D PLUS`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`F8DPZH_8M.bin`** | 8,388,608 | `e6782dec4ea8adb11eee54f21663b3b3` | `0c11f26bed30c44cd75a7ba16f1166b4ff664f2787e8ec007695df481cae4c95` |
| **`F8DPZH_DEF_8M.bin`** | 8,388,608 | `4d96e0c6cd7a28b4a28f7d1131d49a46` | `a561f737916673d2e41e6859058fbcfca9bd53f1981e71bfd67e40e63d0c3d6f` |
| **`F8DPZH.ROM`** | 16,777,216 | `0c88ba89a555881fefafe793353bc486` | `227418f36672079dd33d1743f7cb36eb120b3b6ec69ec7bafb0ef319e22fd03d` |
| **`F8DPZH_DEF.ROM`** | 16,777,216 | `ddf87fe061cd9c2d41cbac649f70001d` | `be47afda1f23b717935034a37c7aab78643b24c2ab137321bad72ed4984eae86` |
| [`bak/F8DPV13.bin`](bak/F8DPV13.bin) | 16,777,216 | `ba159abdb3d82a5fcbf6c9d6a75a42e5` | `43a6d89eb7a58eef40c9df566d943865385908181d1d8d4ca90a99319abbf30c` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
