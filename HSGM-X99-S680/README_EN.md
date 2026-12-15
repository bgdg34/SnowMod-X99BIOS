# HSGM X99-S680 (Custom BIOS)

> **Supported Motherboard**: HSGM X99-S680 (Single-Socket LGA2011-3 DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, 16MB SPI Flash, `$FID = FLX99011`, `2022-05-07`, `NCT5532D`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSS680/HSGM-X99-S680-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`bak/x99s680.rom`](bak/x99s680.rom) inside the GitHub Discussion #56 upload package `x99s680.zip` (`$FID = FLX99011`, `2022-05-07`, 16MB), preserving the stock first 8MB IFD/ME (`ME 9.1.37.1002`), factory graphical Splash Logo, hardware drivers, and factory board model. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR via the ported stock `PciBus` ReBAR engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native` and full S3 resume restoration via `A134S3Pei`.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font (`891` glyphs: `103` narrow + `788` wide) with `missing_glyphs=0` across the entire firmware, 100% preserved format specifiers, and 0 dirty-mistranslation blacklist hits.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting + S3 Resume (`SnowMod v5.1`)**: No external EFI driver required — built-in `A134C001` v5.1 engine (diagnostic variable `Sm17CBA134D`, tailored to this board's `IntelSetup` total length `0x17CB`) plus the 32-bit XIP `A134S3Pei` S3 resume driver lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in.
* **Ported Native ReBAR Out of the Box (No Tool Needed)**: Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native` (relocated `Setup=0x72`, bound to `Above 4G Decoding @ Setup[0x3A]`), with `Above 4G Decoding` and `Resizable BAR Support` enabled and `CSM` disabled by default on the Sweet-Spot build — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + NVRAM Cleanup + Out-of-the-Box Stability**: Unlocks hidden overclocking/memory menus; this board's `0x0081` memory timings & voltage manual override is already natively exposed, so no 15-byte `EFI_IFR_REF` insertion is needed; the Sweet-Spot build enables `ACPI Sleep State = S3` by default; dirty NVRAM from live dumps has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
* **Win11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `WIN11_MCUPDATE_TOGGLE.bat`, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Chipset (Never Cross-Flash)**: This firmware is **strictly for HSGM X99-S680 (DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, `$FID = FLX99011`, `2022-05-07`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto other brands or other X99 models!** Always back up your stock ROM first. If a board fails to POST or hangs on a code, use an SPI programmer to write the full 16MB `.ROM` or your original backup (never flash an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`HSS680ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** and `ACPI Sleep State = S3` enabled by default.
>    * Choose **`[2]` Stock-Defaults Variant** (`HSS680ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled and the stock sleep setting (stock S3 disabled) by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\HSS680\`) and prefer running **`FLASH_WINDOWS_HSS680_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\HSS680\`).
2. Right-click **`FLASH_WINDOWS_HSS680_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first).
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS and verifies its size, writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.
   * For a full 16MB flash, use `FLASH_WINDOWS_HSS680_FULL.bat`; in DOS, boot into FreeDOS and run `X_HSS680.bat` (no-backup variant: `X_HSS680_NOBACKUP.bat`); for SPI programmer recovery, flash the full 16MB `HSS680ZH.ROM` (or `HSS680ZH_DEF.ROM`) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. At default settings, all voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`) | Master switch for turbo unlock and voltage tuning |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or manual cap | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Probes `0x80000310` before applying; safely skipped if fused/disabled on retail stepping (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.1 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Safe Bypass & Verify

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter an automatic repair BSOD boot loop).
2. This build uses the ported native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`HSS680ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Resizable BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): Use the backup file automatically generated by the flash script and write it back through the `FLASH_WINDOWS_HSS680_BIOS_ONLY.bat` / `FLASH_WINDOWS_HSS680_FULL.bat` flow (or via an SPI programmer).
* **Restore stock 16MB image**: Flash [`bak/x99s680.rom`](bak/x99s680.rom) back with `FLASH_WINDOWS_HSS680_FULL.bat`, or write it via an SPI programmer.
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `x99s680.rom` inside the GitHub Discussion #56 upload package `x99s680.zip` (`$FID = FLX99011`, `2022-05-07`) (verified for all FV/FFS checksums, LZMA streams & inner section alignment, SimSun 16px zero-missing-glyph bitmap font, dirty NVRAM cleanup, and byte-for-byte stock non-target region parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + `ME 9.1.37.1002`) of both `HSS680ZH.ROM` and `HSS680ZH_DEF.ROM` is byte-for-byte identical to [`bak/x99s680.rom`](bak/x99s680.rom);
   * Fully preserves the stock graphical Splash Logo and display mode (`640×480` mode untouched);
   * Branding updated to `SnowMod-HSS680-v5.1`, system product name `X99-S680 (SnowMod-X99BIOS)`, board version `V1.0 / SnowMod-v5.1`;
   * Dirty NVRAM from the live dump has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized menus while keeping `x-UEFI-AMI` byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and `[Above 4G Decoding]` anti-garble warning;
   * Built an **891-glyph** (`103` narrow + `788` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified with `missing_glyphs=0`, 100% format-specifier parity, and 0 dirty-mistranslation blacklist hits.
3. **`A134C001` v5.1 + `A134S3Pei` S3 Resume**
   * Injected `A134C001` v5.1 (`Sm17CBA134D`) tailored to this board's `IntelSetup` (total length **`0x17CB`** bytes), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` for seamless full-state restoration after S3 resume;
   * This board's `ACPI Sleep State` natively offers S3: the Sweet-Spot build enables `S3 (Suspend to RAM)` by default, while `_DEF` keeps the stock disabled setting.
4. **Hidden OC Menu Unlock (Memory Timings Already Stock-Exposed)**
   * Unlocks hidden overclocking/memory tuning menus;
   * This board's `0x0081` memory timings & voltage manual override is already natively exposed, so no 15-byte `EFI_IFR_REF` insertion or pointer shifting is needed (`need_form81=false`).
5. **Microcode Set (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In)**
   * Microcodes in the firmware: `0x0406F1 (rev=0xB000040)`, `0x0406F0 (rev=0x14)`, `0x0306F1 (rev=0x14)`.
6. **Ported Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native`, relocated to `Setup=0x72` (`pcie_shift = 28`), bound to `Above 4G Decoding @ Setup[0x3A]`, with `policy_map` synced (`14→14`, `49→77`, `64→92`, `30→58`, `32→58`, `31→59`);
   * Default storages sync `Above 4G Decoding` and `Resizable BAR Support` to `Enabled` and `CSM` to `Disabled`, so no `ReBarState.exe` is needed after clearing CMOS.
7. **Default Store Sync + `_DEF` Stock-Defaults Companion**
   * Sweet-Spot defaults: `Above 4G Decoding = Enabled`, `Resizable BAR Support = Enabled`, `CSM Support = Disabled`, `ACPI Sleep State = S3`;
   * **`HSS680ZH_DEF_8M.bin` / `HSS680ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock factory defaults (keeping stock CSM enabled and the stock sleep setting disabled).

**Localization & integrity verification results (`localize_verify`)**:

```text
[PASS] Modified FV[1] (0x890000..0xd60000): 217 FFS checksums & 204 LZMA streams OK
[PASS] All non-target regions (FD/ME/NVRAM/Microcode/Untouched FVs) are byte-identical to stock
[PASS] PE .text/.data/.reloc & x-UEFI-AMI integrity verified across all modified modules
[PASS] Format specifiers 100% preserved across all modules
[PASS] SimpleFont coverage: 891 glyphs (103 narrow + 788 wide), missing_glyphs=0
[PASS] Dirty mistranslation blacklist hits: 0
ALL VERIFICATION CHECKS PASSED!
```

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
HSGM-X99-S680/
├─ HSS680ZH_8M.bin                      # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ HSS680ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ HSS680ZH.ROM                         # 16MB full image (stock IFD/ME + modded BIOS region)
├─ HSS680ZH_DEF.ROM                     # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_HSS680_BIOS_ONLY.bat   # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_HSS680_FULL.bat        # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_HSS680.bat / X_HSS680_NOBACKUP.bat # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ README.md / README_EN.md             # Chinese & English documentation
└─ bak/
   └─ x99s680.rom                       # Stock 16MB base image ($FID = FLX99011, 2022-05-07)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`HSS680ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `DA165022051ABE3062F54427EE3AAC23` | `6FB8FF95564213EE62C4E6CFF093C9D671DDE22090B7EE752D23908D36C6C976` |
| **`HSS680ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `3B6499B23C532922053E1410359588E4` | `460126A3F9D5D9AAB9A682A365D2D5A0B5E4DF9B0D56FBF3AB69D841BD3A69EA` |
| **`HSS680ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `AD7CF48969DEAB45DC7C47507CCE7EED` | `97BF464A91E110EE0B45493E3CA2194964EAD041643C65C09BB2D2D29302060D` |
| **`HSS680ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `DF01134C6054D538550CD69E694F5047` | `EDF3079A8FD911DDDEACA805D7F3359BF32579CA7E249381C32EF6818B7C3B62` |
| [`bak/x99s680.rom`](bak/x99s680.rom) | `16,777,216` | Stock 16MB base image (`$FID = FLX99011`, 2022-05-07) | `DB1AE0B3E316265C76AC2903E3D34F93` | `A0340F882E8BC75F23E74AE8DCBF0424C5399153CA19B1B40B147D23B3FC8CF4` |

</details>
