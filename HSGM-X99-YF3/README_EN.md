# HSGM X99-YF3 (Custom BIOS)

> **Supported Motherboard**: HSGM **X99-YF3** (Single-Socket LGA2011-3, 16MB SPI Flash, `$FID = G3X99911`, `2021-06-28`) ｜ **Verification Status**: ⚠️ Untested on real hardware  
> **Quick Entry**: [📦 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/HSGM-X99-YF3/HSGM-X99-YF3-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock HSGM **X99-YF3** English 16MB firmware [`bak/X99YF3.bin`](bak/X99YF3.bin), with stock IFD/ME and hardware drivers fully preserved. Once flashed, you immediately get **Chinese–English reference & annotation menus, E5 v3 dynamic all-core turbo unlock + 3-rail independent undervolting + S3 resume persistence, transplanted native ReBAR, and out-of-the-box stability tuning**, without any external EFI driver.

---

## ✨ What You Get After Flashing

* **Player-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned on the first line of the right-pane help, and practical `[本固件]` notes on key items; includes a built-in `SimSun 16px` bitmap font (`900` glyphs) with 0 missing glyphs across the entire firmware.
* **E5 v3 All-Core Turbo Unlock + 3-Rail Independent Undervolting + S3 Resume**: No external driver required — built-in `A134C001` v5.1 engine + `A134S3Pei` lets you directly adjust Core (IA), Ring/Cache (CLR), and Uncore (SA) negative voltage offsets (`5–110 mV`) and multipliers in BIOS, starting safely at `0 mV`; E5 v4 CPUs also work drop-in with dynamic voltage tuning supported.
* **Built-In Native ReBAR (No Tool Needed)**: Transplanted native `PciBus` from homologous `G3X99911` (`HSGM-X99-PF7 NATIVE`) and bound to `大于 4G 地址解码` (`Above 4G Decoding`) — works out of the box after clearing CMOS, with **no need to run `ReBarState.exe`**.
* **Hidden OC & Memory Menus Unlocked**: Exposes `OverClocking Feature`, `Page Policy`, `Memory Training`, `XE Ratio Limit`, and restores the `Memory Timings & Voltage Override` (`Form 0x0081`) entry inside `Memory Configuration` with full `$SPF` cache synchronization; pre-tunes C-State (C2 Package limit, C3/C6 disabled), PCH DMI ASPM disabled, and MemTest disabled.
* **Win11 Anti-BSOD Microcode Toggle Included**: Bundles a Microsoft-signed microcode bypass script, fully compatible with Win11 24H2 / 25H2.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Model & Revision**: Strictly for **HSGM X99-YF3** (16MB SPI Flash, `$FID = G3X99911`, `2021-06-28`, SMBIOS `HSGM / X99`). Although it shares the same `G3X99911` underlying driver architecture with `HSGM-X99-PF7`, always confirm your board is **X99-YF3** — NEVER cross-flash onto other brands or different `$FID` batches. All containers, bitmap font, defaults, and disassembly audits have passed, though it is **untested on real hardware**; always keep a backup on your first flash.
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`YF3ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box**.
>    * Choose **`[2]` Stock-Defaults Variant** (`YF3ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Using `FLASH_WINDOWS_YF3_BIOS_ONLY.bat` is safest — it leaves your stock ME and LAN MAC untouched and automatically creates `BACKUP_BIOS_PRE_YF3.BIN` before flashing. If the board is already stuck on a POST code or black screen, use an **SPI programmer** to write a full 16MB `.ROM` (`YF3ZH.ROM` for modern UEFI GPUs, `YF3ZH_DEF.ROM` for non-GOP legacy GPUs) and clear CMOS — NEVER flash an `_8M.bin` image across the entire 16MB chip.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Flash (Windows)
1. Download and extract the flash kit to a **short ASCII-only path** (e.g., `D:\YF3\`, not on the Desktop or in folders with non-ASCII characters).
2. Right-click [`FLASH_WINDOWS_YF3_BIOS_ONLY.bat`](FLASH_WINDOWS_YF3_BIOS_ONLY.bat) → **Run as administrator**.
3. Follow the prompt and enter **`1`** (Sweet-Spot) or **`2`** (Stock-Defaults / Legacy-GPU-compatible), and press **`Y`** when FPT prompts for confirmation.
   > The script automatically backs up your current BIOS and runs read-back verification. For a full 16MB flash, use `FLASH_WINDOWS_YF3_FULL.bat`; under DOS, use `X_YF3.bat`.

### Step 2: Clear CMOS & Tune Undervolting as Needed
1. After rebooting from the flash, enter BIOS and press **`F3`** (Load Optimized Defaults) followed by **`F4`** (Save & Reboot) (or power off and clear CMOS) so native ReBAR and the new defaults take effect.
2. By default, the OC master switch and native ReBAR are enabled and voltage offsets are `0 mV`. To lower temperatures or power draw, go to **`Intel 平台设置 → 超频设置`** (`IntelRCSetup` → `OverClocking Feature`) and tune per the table below:

| Setting (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Explanation |
| :--- | :--- | :--- |
| `超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default) | Set to `Disabled` to skip all turbo unlock and undervolting in one click |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) | `0` automatically unlocks max all-core turbo; enter a manual cap to cool sustained full loads |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `40` ~ `50` / **`[-]`** | Start stress-testing from `-40 ~ -50 mV` (`5 mV` steps, max `110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | Start from `-35 mV` to avoid WHEA errors from excessive cache undervolting |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Optional; safely skipped automatically if retail CPU does not support Domain 3 |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |

> [!WARNING]
> **The offset prefix MUST be `[-]` (negative undervolt)!** Setting `[+]` positive values has no effect (the engine only processes negative offsets; positive values are ignored).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Win11 Microcode Toggle (Required Only for E5 v3 Turbo Unlock)
1. Once in Windows, right-click [`WIN11_MCUPDATE_TOGGLE.bat`](WIN11_MCUPDATE_TOGGLE.bat) → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (to restore the official microcode later, run it again and press **`R`**).
   > **NEVER manually delete** `System32\mcupdate_GenuineIntel.dll` — Win11 24H2/25H2 will enter an automatic repair BSOD loop!
2. **Reboot your PC** and open **GPU-Z / CPU-Z / HWiNFO** to verify all-core turbo, 3-rail undervolting, and Resizable BAR are active (**no need to run `ReBarState.exe`**).

---

## ❓ FAQ & Rollback

* **Q: What if I get a black screen or cannot boot into OS after flashing?**
  * Usually this is because an older GPU/mining card does not support CSM disabled, or the OS disk uses Legacy MBR boot. Power off and clear CMOS first; if it stays black, swap in a UEFI-capable GPU to boot and either flash the **`_DEF` Stock-Defaults variant** or re-enable `CSM 支持` (`CSM Support`) in BIOS.
* **Q: Why is there no separate ReBAR toggle under "Above 4G Decoding" in BIOS?**
  * **This is by design**. This board's native `PciBus` binds ReBAR directly to `大于 4G 地址解码 (Above 4G Decoding)` (enabled by default), so no separate sub-toggle is required.
* **Q: What if GPU-Z shows Resizable BAR as Disabled?**
  * Click the `Resizable BAR` button in GPU-Z to see which item says `No`. Common causes: ① the GPU itself does not support it (e.g., RTX 20-series or older NVIDIA cards, mining cards); ② CSM was manually enabled; ③ the OS uses MBR instead of pure GPT UEFI boot.
* **Q: How do I roll back to my pre-flash BIOS or the official stock BIOS?**
  * **Method 1 (Recommended — restore your pre-flash state)**: Open an elevated command prompt in the flash directory and run `fptw64.exe -f BACKUP_BIOS_PRE_YF3.BIN -bios` (the 8MB backup auto-created before flashing).
  * **Method 2 (Restore stock HSGM factory BIOS)**: Place the archived stock image [`X99YF3.bin`](bak/X99YF3.bin) in the flash directory and run `fptw64.exe -f X99YF3.bin` as Administrator for a full-chip restore.
  * **Restore official Win11 microcode**: Run `WIN11_MCUPDATE_TOGGLE.bat` again and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details (SnowMod v5.1 / Native PciBus / $SPF Form 0x0081 / Defaults Sync)</summary>

1. **Stock Base & Branding (IFD / ME / SMBIOS)**
   * The first 8 MB (`0x00000000–0x007FFFFF`, IFD + Intel ME) of `YF3ZH.ROM` is byte-for-byte identical to [`bak/X99YF3.bin`](bak/X99YF3.bin) (`[:0x800000]` SHA-256 = `33616cfa071a9ab75c1903f45a21ee5fb8b4294f427129f858985599a5b360ea`);
   * Cleaned 698/660 live-dumped dirty NVRAM entries in stock `FV[0]/FV[1]`, rebuilding `FV[0]` as clean `StdDefaults`-only and erasing `FV[1]` to `0xFF`;
   * `AMITSE.efi` top/bottom banners updated to `SnowMod-X99BIOS` (PE CheckSum recalculated, preserving `%04x` / `%x.%02x.%04x`); stock boot Logo (`7BB28B99`) preserved;
   * `SnowModBrandDxe` (`5A90D301`) updates Type 0 (`SnowMod-X99BIOS (AMI)` / `SnowMod-YF3-v5.1` / `12/14/2026`), Type 1 (`X99-YF3 (SnowMod-X99BIOS)`), Type 2 Version (`YF3 / SnowMod-YF3-v5.1`), and the first Type 11 OEM string at `ReadyToBoot`, **fully preserving stock Type 2 vendor/model (`HSGM / X99`)**.
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   * Concise Chinese in the left pane, `[Original English]` pinned on the first line of the right-pane help; localized `Setup` (`478` labels / `118` help), `Platform` (`4310` labels / `862` help), and `AMITSE` (`155` strings);
   * Built a **900-glyph** (103 narrow + 797 wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font from scratch, verified via `x99_bios_localize.py verify` with **0 missing glyphs, 0 blank glyphs, 0 glossary blacklist hits, and 100% format-specifier parity**.
3. **`A134C001` v5.1 Fully Dynamic Turbo Unlock + 3-Rail Undervolt + S3 Resume + `PpmInitialize` Decoupling**
   * Injected single-socket `A134C001` v5-C (`DEPEX = 665E3FF6... AND 0067835F...`) for this board's `IntelSetup` (total size **`0x17CB`**, `OverClocking Feature = 0x161E`, `Core Max OC Ratio = 0x1640`, `Core Voltage Offset/Prefix = 0x1644/0x1646`, `CLR Max OC Ratio = 0x167B`, `CLR Voltage Offset/Prefix = 0x167F/0x1681`, `CLR Min Ratio = 0x17A7`, `Uncore(SA) Voltage Offset/Prefix = 0x1684/0x1686`, `PL1 = 0x13B5`, `PL2 = 0x13BC`);
   * Injected 32-bit XIP `A134S3Pei` (`A134C001-0002-...`, `ImageBase = 0xFFE9BB78`) into `FV[2]` for full S3 sleep/resume state restoration;
   * `PpmInitialize (3FFCAE95)` patched at 3 `sigA` sites to prevent `MSR 0xCE[29]` overwrites and `ExitPmAuth` lockouts (PE CheckSum recalculated, outer `0x13 DXE_DEPEX` preserved).
4. **Hidden OC Menu Unlock + Form `0x0081` & `$SPF` Synchronization**
   * Unlocked `OverClocking Feature (0x03F0)`, `Page Policy (0x007D)`, `Memory Training (0x007E)`, and `XE Ratio Limit (0x0381)`;
   * Inserted the 15-byte `EFI_IFR_REF` (`Target = Form 0x0081`, `QID = 0x2852`, preserving outer `0x13 DXE_DEPEX`) inside `Memory Configuration (Form 0x0004)` in `Platform` IFR, shifted 2,112 `ControlPtr` offsets in `$SPF (FE612B72)`, updated `IfrInfo` (`207024 -> 207039`), appended `Form 0x0081` `CONTROL_INFO` (`[77/96]`), and updated `PageParentID` to `0x0004`.
5. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4, Preserves `MPDT`)**
   * Removed `0x000306F2 rev 0x3D`, keeping `0x0306F1 (0x80000013)`, `0x0406F0 (0x00000014)`, and **E5 v4 `0x0406F1 rev 0x0B000038`**, with `MPDT` fully preserved and `FIT` updated in sync.
6. **Native `PciBus` Resizable BAR Enabled Out of the Box (Homologous Transplant)**
   * Transplanted native ReBAR `PciBus (3C1DE39F)` from homologous `G3X99911` (`HSGM-X99-PF7 NATIVE`, inner sections strictly 4-byte aligned), binding ReBAR directly to `Above 4G Decoding (Setup+0x1E)`, enabled by default with `CSM` disabled — no `ReBarState.exe` needed.
7. **Full 4-Store Default Sync (Including `_DEF` Companion)**
   * `FV[0] StdDefaults` + `9221315B` + `$SPF (FE612B72)` + `Setup/Platform IFR` (including explicit `CSM` / `OpROM` `EFI_IFR_DEFAULT`) synced to sweet-spot defaults: `OverClocking Feature = Enabled`, `Overclocking Lock = Disabled`, `Above 4G = Enabled`, `CSM = Disabled`, `Storage/Video OpROM = UEFI`, `ACPI Sleep State = S3 (2)`, `Package C State limit = C2`, `CPU C3/C6 = Disabled`, `PCH DMI ASPM = Disabled`, `MemTest = Disabled`; `*_DEF` reverts all 4 stores to stock defaults.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
HSGM-X99-YF3/
├─ YF3ZH_8M.bin                      # 8MB BIOS region image (recommended first choice, keeps stock IFD/ME untouched)
├─ YF3ZH_DEF_8M.bin                  # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ YF3ZH.ROM                         # 16MB full image (stock IFD/ME + modded BIOS region)
├─ YF3ZH_DEF.ROM                     # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_YF3_BIOS_ONLY.bat   # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_YF3_FULL.bat        # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_YF3.bat / X_YF3_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat         # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                         # Chinese documentation
├─ README_EN.md                      # English documentation
└─ bak/
   └─ X99YF3.bin                     # Stock 16MB base image ($FID = G3X99911)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YF3ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `d5e049e0a185ff2755a4015b90e3276c` | `e115889935e3b3c0fad835a26726b618686972b37fceedb08189fd05a9cac06b` |
| **`YF3ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `398486bcb74c3b9122384557c0e98608` | `b650621fd5989ea87bb2f1131c699e73c458309cc7545a9afee30ded492234e9` |
| **`YF3ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/ME byte-identical to stock) | `158876b6d06030b4b29d969d1b8e6d83` | `5b0175067a0f155f6174b0338222b60e3687b60a8da6693856b2aad7432ed335` |
| **`YF3ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/ME, stock defaults for legacy GPUs) | `5cd773c379e36c210a85fa7f378f47f5` | `637184204da04056e51b6877c004b5fc6e40695bf7206e218da6fa2f5c92f4da` |
| [`bak/X99YF3.bin`](bak/X99YF3.bin) | `16,777,216` | Stock 16MB base image (`G3X99911`, `2021-06-28`) | `dfe48c0ae50056f9c78f54b1bc80eced` | `21f3e9ffcf88e8701661c49f6b756dd5264760427e79c8cf86c3bd5870da8a57` |

</details>
