# JGINYUE X99 TITANIUM D4 ATX V1.21 (Custom BIOS)

> **Supported Motherboard**: JGINYUE X99 TITANIUM D4 ATX V1.21 (Single-Socket LGA2011-3 DDR4, 8-series desktop ME, `$FID = X99H8816`, `2023-12-06` stock base, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Untested on real hardware
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized from the official JGINYUE **X99 TITANIUM D4 ATX V1.21** stock BIOS [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) (`2024-05-08` package, `$FID = X99H8816`, SMBIOS `Intel / JGINYUE X99 TITANIUM D4`, `12/06/2023`), preserving stock IFD/ME, SMBIOS/DMI, and onboard hardware drivers; features Chinese–English reference & annotation UI, `A134C001` v5.1 dynamic all-core turbo unlock, 3-rail undervolting, power-limit decoupling, S3 resume persistence, and stock native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Chinese–English Reference & Annotation UI**: Localized `AMITSE`, `Setup`, and `Platform` with `[Original English Name]` and **`[本固件]`** notes plus embedded `SimSun 16px` font (`103` narrow + `786` wide, `889` glyphs total, **0 missing glyphs**).
- **Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & S3 Resume**: `A134C001` v5.1 (`0x17A4` `IntelSetup`) + `A134S3Pei` (`5–110 mV` undervolting, `PpmInitialize` 3-site decoupled PL1/PL2 with `Auto` fused TDP default and `300W/350W` manual clamp).
- **Stock Native Resizable BAR**: Stock `PciBus` (`69,440 B`) with PCIe ExtCap `0x15` (`Setup[0x34]` Above 4G + `Setup[0x35]` Re-Size BAR); Sweet-Spot defaults `Above 4G = Enabled`, `Re-Size BAR = Enabled`, `CSM = Disabled`, `OpROM = UEFI`.
- **Microcode Cleanup & Hidden Menu Unlocks**: Removed `0x306F2` while preserving E5 v4 `0x0406F1` rev `0xB00002E`, `MPDT`, and `FIT`; unlocked `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and `Memory Timings & Voltage Override`.

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Check Board Model — NEVER Cross-Flash Shared-FID Boards**: `$FID = X99H8816` is shared across several JGINYUE 8/9-series desktop-PCH boards. Strictly for **JGINYUE X99 TITANIUM D4 ATX V1.21 (DDR4, `12/06/2023` native ReBAR stock base, 16 MB SPI Flash)**. **NEVER flash onto DDR3 `X99M-H D3` or `X99-TI D3/D4 PLUS` (`J99TI302`)**. Untested on real hardware — back up first.
> 2. **Choose `[1]` or `[2]`**: Modern UEFI GOP + GPT → **`[1]` Sweet-Spot (`TID4ZH_8M.bin`)**; legacy/non-GOP GPUs or MBR → **`[2]` Stock-Defaults (`TID4ZH_DEF_8M.bin`)**.
> 3. **Flash 8 MB BIOS Region First**: Run **`FLASH_WINDOWS_TID4_BIOS_ONLY.bat`** as Administrator (leaves stock IFD/ME untouched). For SPI programmer clips, always write the full 16 MB `.ROM`.
> 4. **Prevent Garbled Chinese BIOS Text**: On `_DEF` or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`**. Switch `CSM → Video` to `UEFI`, save & reboot, disable `CSM`, then enable `Above 4G` / `ReBAR`.

---

## 🚀 3-Step Flash & Quick Start

1. Extract to a **short ASCII path** (`D:\TID4\`), run **`FLASH_WINDOWS_TID4_BIOS_ONLY.bat`** as Administrator, choose **`1`** (or **`2`**), confirm with **`Y`**. (Full 16 MB: `FLASH_WINDOWS_TID4_FULL.bat`; DOS: `X_TID4.bat`.)
2. Clear CMOS (or `F3` → `F4` in BIOS) and tune **`Intel 平台设置 → 超频设置`** (`偏移符号` MUST be `[-]`).
3. Windows 10/11 E5 v3 users: run **`WIN10_11_MCUPDATE_TOGGLE.bat`** as Administrator and press **`Y`**.

---

## 🔧 Technical Details, File List & Checksums

<details>
<summary>⚙️ Click to expand: Architecture & Checksums</summary>

- `A134C001` v5.1 (`IntelSetup 0x17A4`, `Tid4A134Dig`) + `A134S3Pei` (`FV[2]`) + `PpmInitialize` (`3FFCAE95`, `15,008 B` `sigB`) 3-site patch + `SnowModBrandDxe` (`SnowMod-TID4-v5.1`) + `AMITSE` banners (`<DEL> / <ESC>`).

| File | Size (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TID4ZH_8M.bin`** | 8,388,608 | `8e09cf068508e6f383e0bbdb4ccbd1f5` | `19e9acde036314c50be7565345794cbfbd5d8b82f7dabc4d1fc5bf137e35ff94` |
| **`TID4ZH_DEF_8M.bin`** | 8,388,608 | `a0b68a600f232bcd7868c4b93c42b353` | `057bba068ed5f1d9ab7bbdde5cc657b389a6d8aa8544fb2cbda9cf19ae42522d` |
| **`TID4ZH.ROM`** | 16,777,216 | `9f99373305c53789d23764c0c748575b` | `d438639f87f32cd8432b8fe38fb109decd42e04829ac0f7502f286c3aa9d54cb` |
| **`TID4ZH_DEF.ROM`** | 16,777,216 | `3144c2e69ac3bc690d152d7b595a5d11` | `c1cb38d985b579076e15ccc1c63159730d979789d974870c0e3bb8b465bf9753` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | 16,777,216 | `769c5792ff5e319c2c0bbe93803d9842` | `3baa38e3d705a8bbcf7ec036f269aea40fc894ea42d95e2ba1ff9b36fd15d9f5` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
