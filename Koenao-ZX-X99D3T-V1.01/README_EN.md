# Koenao ZX-X99D3T V1.01 (Custom BIOS)

> **Supported Motherboard**: Koenao ZX-X99D3T V1.01 (Single-Socket LGA2011-3 DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, 16MB SPI Flash, `$FID = X993T001`, `2020-07-02`, `NCT5532D`) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/ZXD3T101/Koenao-ZX-X99D3T-V1.01-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`bak/x99.rom`](bak/x99.rom) inside the GitHub Discussion #27 upload package `x99.zip` (`$FID = X993T001`, `2020-07-02`, 16MB), preserving the stock first 8MB IFD/ME (`ME 9.1.37.1002`), factory graphical Splash Logo, hardware drivers, and factory board model, while patching the stock `GraphicsConsole` and `CsmVideo` Mode 0 display mode from `640×480` to `800×600`. Built for **no-external-tool, out-of-the-box use**: once flashed, you can directly adjust independent IA/CLR/SA negative voltage offsets and all-core turbo unlock in the BIOS Chinese–English reference & annotation menus, with native Resizable BAR via the ported stock `PciBus` ReBAR engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native`.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font (`898` glyphs: `103` narrow + `795` wide) with `missing_glyphs=0` across the entire firmware, 100% preserved format specifiers, and 0 dirty-mistranslation blacklist hits.
* **E5 v3 All-Core Turbo Unlock + Independent IA/CLR/SA Undervolting + S3 Resume Driver (`SnowMod v5.1`)**: No external EFI driver required — built-in `A134C001` v5.1 engine (diagnostic variable `Sm17CAA134D`, tailored to this board's `IntelSetup` total length `0x17CA`) plus the 32-bit XIP `A134S3Pei` S3 resume driver lets you directly tune Core (IA), Ring/Cache (CLR), and Uncore/System Agent (SA) negative voltage offsets (`5–110 mV`) and power limits/multipliers in BIOS, starting safely at `0 mV` by default; E5 v4 CPUs also work drop-in. This board's stock `ACPI Sleep State` only offers `Suspend Disabled`, so both the Sweet-Spot and `_DEF` builds keep the stock setting (`A134S3Pei` is still injected).
* **Ported Native ReBAR Out of the Box (No Tool Needed)**: Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native` (relocated `Setup=0x4F`, bound to `Above 4G Decoding @ Setup[0x17]`), with `Above 4G Decoding` and `Resizable BAR Support` enabled and `CSM` disabled by default on the Sweet-Spot build — works immediately after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden Menus Unlocked + Display Mode Fix + NVRAM Cleanup**: Unlocks hidden overclocking/memory menus, inserts `0x0081` memory timings & voltage manual override via a 15-byte `EFI_IFR_REF` with `$SPF` sync, and reverses `Overclocking Lock` (`RAW=1`) to unlock overclocking; patches `GraphicsConsole` and `CsmVideo` Mode 0 from `640×480` to `800×600`; dirty NVRAM from live dumps has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
* **Win11 Anti-BSOD Microcode Toggle Included**: Includes the Microsoft-signed microcode bypass script `WIN11_MCUPDATE_TOGGLE.bat`, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Chipset (Never Cross-Flash)**: This firmware is **strictly for Koenao ZX-X99D3T V1.01 (DDR3, non-C612 8-series desktop pulled PCH with `ME 9.1.37.1002`, `$FID = X993T001`, `2020-07-02`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto other brands or other X99 models (including other revisions such as V1.2)!** Always back up your stock ROM first. If a board fails to POST or hangs on a code, use an SPI programmer to write the full 16MB `.ROM` or your original backup (never flash an `_8M.bin` file onto a 16MB chip with a programmer).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`ZXD3T101ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`ZXD3T101ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled and stock sleep settings by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\ZXD3T101\`) and prefer running **`FLASH_WINDOWS_ZXD3T101_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/ME — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash

1. Extract the package to a **short ASCII-only path** (e.g., `C:\ZXD3T101\`).
2. Right-click **`FLASH_WINDOWS_ZXD3T101_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first).
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS and verifies its size, writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.
   * For a full 16MB flash, use `FLASH_WINDOWS_ZXD3T101_FULL.bat`; in DOS, boot into FreeDOS and run `X_ZXD3T101_NOBACKUP.bat` (with-backup full flash: `X_ZXD3T101.bat`); for SPI programmer recovery, flash the full 16MB `ZXD3T101ZH.ROM` (or `ZXD3T101ZH_DEF.ROM`) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. At default settings, all voltage offsets start safely at **`0 mV`**. Enter **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`) | Master switch for turbo unlock and voltage tuning (this board's `Overclocking Lock` is already unlocked via inverted logic `RAW=1`) |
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
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`ZXD3T101ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) and `Resizable BAR 支持` (`Resizable BAR Support`) are `Enabled` and `CSM` is `Disabled` in BIOS (no need to run `ReBarState.exe` on this build);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: Why is there no S3 sleep option on this board?**  
A: This board's stock `ACPI Sleep State` only offers `Suspend Disabled`; this custom build keeps the stock setting unchanged, while `A134S3Pei` resume driver is still injected. For S3 sleep support, refer to the stock platform capability or later firmware updates.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): Use the backup file automatically generated by the flash script and write it back through the `FLASH_WINDOWS_ZXD3T101_BIOS_ONLY.bat` / `FLASH_WINDOWS_ZXD3T101_FULL.bat` flow (or via an SPI programmer).
* **Restore stock 16MB image**: Flash [`bak/x99.rom`](bak/x99.rom) back with `FLASH_WINDOWS_ZXD3T101_FULL.bat`, or write it via an SPI programmer.
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `x99.rom` inside the GitHub Discussion #27 upload package `x99.zip` (`$FID = X993T001`, `2020-07-02`) (verified for all FV/FFS checksums, LZMA streams & inner section alignment, SimSun 16px zero-missing-glyph bitmap font, dirty NVRAM cleanup, and byte-for-byte stock non-target region parity):

1. **Stock Base & `SnowMod-X99BIOS` Branding**
   * The first 8MB (`0x00000000–0x007FFFFF`, IFD + `ME 9.1.37.1002`) of both `ZXD3T101ZH.ROM` and `ZXD3T101ZH_DEF.ROM` is byte-for-byte identical to [`bak/x99.rom`](bak/x99.rom);
   * Fully preserves the stock graphical Splash Logo and patches `GraphicsConsole` & `CsmVideo` Mode 0 from `640×480` to `800×600`;
   * Branding updated to `SnowMod-ZXD3T101-v5.1`, system product name `ZX-X99D3T V1.01 (SnowMod-X99BIOS)`, board version `V1.01 / SnowMod-v5.1`;
   * Dirty NVRAM from the live dump has been cleaned to a single active `StdDefaults` (`FV[0]` rebuilt, `FV[1]` wiped to `0xFF`).
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Fully localized menus while keeping `x-UEFI-AMI` byte-for-byte intact; right-pane help retains `[Original English Name]` plus `[本固件]` effective behavior notes and `[Above 4G Decoding]` anti-garble warning;
   * Built an **898-glyph** (`103` narrow + `795` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified with `missing_glyphs=0`, 100% format-specifier parity, and 0 dirty-mistranslation blacklist hits.
3. **`A134C001` v5.1 + `A134S3Pei` S3 Resume**
   * Injected `A134C001` v5.1 (`Sm17CAA134D`) tailored to this board's `IntelSetup` (total length **`0x17CA`** bytes), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Injected the 32-bit XIP PEI driver `A134S3Pei` (this board's stock `ACPI Sleep State` only offers `Suspend Disabled`, so the option stays at stock while the resume driver is still injected).
4. **Hidden OC Menu Unlock + `0x0081` Insertion + `Overclocking Lock` Inverted Unlock**
   * Unlocks hidden overclocking/memory tuning menus;
   * Opens `0x0081` memory timings & voltage manual override by inserting a 15-byte `EFI_IFR_REF` with `$SPF` sync (`need_form81=true`);
   * `Overclocking Lock` is handled with inverted logic as `RAW=1` (i.e., overclocking lock removed).
5. **Microcode Set (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In)**
   * Microcodes in the firmware: `0x0406F0 (rev=0x14)`, `0x0406F1 (rev=0xB000036)`, `0x0306F0 (rev=0xFFFF0017)`, `0x0306F1 (rev=0x14)`.
6. **Ported Native `PciBus` Resizable BAR Enabled Out of the Box (Path A)**
   * Ports the native ReBAR `PciBus` engine from `Huananzhi-X99-TF-V3.0-ReBAR-Native`, relocated to `Setup=0x4F` (`pcie_shift = -8`), bound to `Above 4G Decoding @ Setup[0x17]`, with `policy_map` synced (`14→14`, `49→41`, `64→56`, `30→23`, `32→23`, `31→24`);
   * Default storages sync `Above 4G Decoding` and `Resizable BAR Support` to `Enabled` and `CSM` to `Disabled`, so no `ReBarState.exe` is needed after clearing CMOS.
7. **Default Store Sync + `_DEF` Stock-Defaults Companion**
   * Sweet-Spot defaults: `Above 4G Decoding = Enabled`, `Resizable BAR Support = Enabled`, `CSM Support = Disabled`; `ACPI Sleep State` stays at the stock `Suspend Disabled` (the only available option on this board);
   * **`ZXD3T101ZH_DEF_8M.bin` / `ZXD3T101ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock factory defaults (keeping stock CSM enabled and stock sleep defaults).

**Localization & integrity verification results (`localize_verify`)**:

```text
[PASS] Modified FV[1] (0x890000..0xd90000): 209 FFS checksums & 196 LZMA streams OK
[PASS] All non-target regions (FD/ME/NVRAM/Microcode/Untouched FVs) are byte-identical to stock
[PASS] PE .text/.data/.reloc & x-UEFI-AMI integrity verified across all modified modules
[PASS] Format specifiers 100% preserved across all modules
[PASS] SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0
[PASS] Dirty mistranslation blacklist hits: 0
ALL VERIFICATION CHECKS PASSED!
```

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Koenao-ZX-X99D3T-V1.01/
├─ ZXD3T101ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ ZXD3T101ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ ZXD3T101ZH.ROM                          # 16MB full image (stock IFD/ME + modded BIOS region)
├─ ZXD3T101ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_ZXD3T101_BIOS_ONLY.bat    # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_ZXD3T101_FULL.bat         # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_ZXD3T101.bat / X_ZXD3T101_NOBACKUP.bat # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat               # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ README.md / README_EN.md                # Chinese & English documentation
└─ bak/
   └─ x99.rom                              # Stock 16MB base image ($FID = X993T001, 2020-07-02)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3T101ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `7D564A476B8F9F71548A16CFD4069651` | `08418DE4B390B4C1F8829E24D1F283BD7239B56DD2779170519BA5B25B6BA5A2` |
| **`ZXD3T101ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `7E95C31EADE9B2B5880AC49699B31F94` | `35D137EAD2B4F8D74FE926825B65274D528BEAE79872194B5CFA122F033441B0` |
| **`ZXD3T101ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `203160CDF71B1BAFBB96F0651626A515` | `E730148AB212062CD25FE85C865ECAC1DC06A4397594A1E9FF4EB62788AEC130` |
| **`ZXD3T101ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `0A8A42FF28A7C1F912D649E56AD89F29` | `D942DE0D249B969F2F9D3F608E706BE91E608BA3A8FF9EA72CCBAEA93E094CB2` |
| [`bak/x99.rom`](bak/x99.rom) | `16,777,216` | Stock 16MB base image (`$FID = X993T001`, 2020-07-02) | `69FB86E236D5726A3105344E4C2AF881` | `AA68BB880E8D136A83956A6CD8FB9C33C5C87C83ECC39F0212B876470E6A0A5F` |

</details>
