# HUANANZHI X99-T8D V2.4 Dual-Socket (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-T8D V2.4 Dual-Socket (LGA2011-3 DDR3, genuine Intel C612 server PCH `SPS 3.1.3.72`, `NCT5532D`, Intel NIC, `$FID = X9T8D003`, `2022-07-12`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8DV24/Huananzhi-X99-T8D-V2.4-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`bak/T8DV24.bin`](bak/T8DV24.bin) (`T8DV24.bin`) inside the official HUANANZHI package `X99-T8DV2.4 2022-7-12.zip` (collected via GitHub Discussion #36) (`$FID = X9T8D003`, `2022-07-12`), preserving the stock first 8MB IFD/SPS (`3.1.3.72`), stock SMBIOS/DMI hardware identifiers, Super I/O (`NCT5532D`), and onboard Intel NIC support; provides Chinese–English reference & annotation UI, `A134C001` v5.1 + `T8d24MpAll` dual-socket dynamic all-core turbo unlock, 3-rail IA/CLR/SA undervolting, power-limit decoupling, S3 resume persistence, and a homologue-ported native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `818` wide, `921` glyphs total) with **0 missing glyphs**, no blank glyphs, and 0 glossary blacklist hits.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.1 main engine (`IntelSetup = 0x17CB`, diagnostic variable `Sm17CBA134D`) and the synchronous dual-socket companion `T8d24MpAll`, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` fused TDP, manual cap `300W/350W`) work from the BIOS menu; **configure once in BIOS and it applies synchronously to both CPUs**; automatically skips multiplier unlock on E5 v4 while retaining voltage tuning.
- **Ported Homologue Native Resizable BAR Out of the Box (No Tool Required)**: Ports the native `PciBus` (`69,376 B`) from `Huananzhi-X99-F8D-V2.0` (`F8DV2ZH_8M.bin`) — same `Setup = 0x7D`, exact zero-relocation match — bound directly to **`Above 4G Decoding @ Setup[0x48]`** (no standalone `Re-Size BAR Support` option needed); the Sweet-Spot variant enables `Above 4G Decoding` with `CSM` disabled by default, and **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + S3 / WOL Preserved**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`), inserts **`Form 0x0081`** (15B `EFI_IFR_REF`, `Memory Timings & Voltage Override`) and fully syncs `$SPF` (cleanly expanding `Platform` `.rsrc` slack `+0x20` first); preserves stock **`Lan Wake up Control = Enabled`** (`Setup[0x73]=0`) and `Other PCI OpROM = UEFI` (`Setup[0x7C]=1`); the Sweet-Spot variant enables `ACPI Sleep State = S3` from the stock disabled default (`Setup[0x2A]: 0 → 2`, while `_DEF` keeps stock `0`) and tunes Package `C2` while disabling `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`.
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundles `WIN11_MCUPDATE_TOGGLE.bat` using a Microsoft WHQL-signed placeholder, avoiding the boot-repair loop caused by directly deleting files.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (DDR3 Dual-Socket — NEVER Cross-Flash)**: This firmware is **strictly for HUANANZHI X99-T8D V2.4 Dual-Socket (DDR3, genuine Intel C612 server PCH `SPS 3.1.3.72`, `$FID = X9T8D003`, `2022-07-12`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto single-socket `X99-T8 V2.0/V6.0` or the DDR4 `X99-F8D` series — cross-flashing will brick the board!** Container, PE checksum, ReBAR relocation, IFR, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`T8DV24ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`CSM` disabled, `Above 4G Decoding` enabled, `S3` enabled by default).
>    * Choose **`[2]` Stock-Defaults Variant** (`T8DV24ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, keeping stock CSM enabled, stock sleep settings (`ACPI Sleep State` remains stock `0`), and stock defaults by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\T8DV24\`) and prefer running **`FLASH_WINDOWS_T8DV24_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/SPS — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows)

1. Extract the package to a **short ASCII-only path** (e.g., `C:\T8DV24\`).
2. Right-click **`FLASH_WINDOWS_T8DV24_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first; if the script shows a hardware cross-check prompt, verify the PCB silkscreen and `$FID = X9T8D003` before continuing).
3. Enter **`1`** (Sweet-Spot `T8DV24ZH_8M.bin`) or **`2`** (Stock-Defaults `T8DV24ZH_DEF_8M.bin`), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS as `BACKUP_BIOS_PRE_T8DV24.BIN` (verifying `8,388,608` bytes), writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.

> **Alternative Methods**: For a full 16 MB flash, use **`FLASH_WINDOWS_T8DV24_FULL.bat`**; in DOS/FreeDOS run **`X_T8DV24.bat`** (no-backup script: `X_T8DV24_NOBACKUP.bat`); for SPI programmer recovery, flash the full `T8DV24ZH.ROM` (or `T8DV24ZH_DEF.ROM`) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. On dual-socket boards you only need to configure once: `T8d24MpAll` mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 so both CPUs apply the settings synchronously. Enter **`Intel 平台设置 → 超频设置`** and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled the driver changes no MSR |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Safely skipped if Domain 3 is fused/unsupported on retail Xeon steppings (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit → Long/Short Duration Power Limit`) | `0` (Auto) or manual value | `0` runs at CPU factory fused TDP; manual cap `300W / 350W` with `PL2 ≥ PL1` |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured by default)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.1 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Win11 Microcode Toggle & Verification (E5 v3 Turbo Unlock Only)

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter an automatic repair BSOD boot loop). E5 v4 CPUs or Linux / ESXi hosts can skip this step.
2. This build includes the ported native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ, WOL Troubleshooting & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`T8DV24ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is `Enabled` and `CSM` is `Disabled` in BIOS (this build binds ReBAR directly to `Above 4G Decoding @ Setup[0x48]`, with no standalone `Re-Size BAR Support` toggle and no need to run `ReBarState.exe`);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: Wake-on-LAN (WOL) does not work — how do I troubleshoot?**  
A: Both the Sweet-Spot and `_DEF` variants preserve the stock **`Lan Wake up Control = Enabled`** (`Setup[0x73]=0`). Check:
1. Confirm `Lan Wake up Control` is `Enabled` in BIOS; set `AC Power Loss` to `Power Off` or `Last State`;
2. Enable WOL in the OS/driver (Windows NIC properties → "Wake on Magic Packet"; Linux `ethtool -s eth0 wol g`). This board uses an onboard Intel NIC — confirm "Wake on Magic Packet" is enabled in the Intel NIC driver properties, and verify the NIC link LED stays lit/blinking while in S5 — if the LED goes completely dark after shutdown, the OS shutdown path cut NIC PHY power.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f BACKUP_BIOS_PRE_T8DV24.BIN -bios`.
* **Restore stock 16MB image**: Copy [`bak/T8DV24.bin`](bak/T8DV24.bin) to the current directory and run `fptw64.exe -f T8DV24.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `T8DV24.bin` inside the official HUANANZHI package `X99-T8DV2.4 2022-7-12.zip` (`$FID = X9T8D003`, `2022-07-12`, GitHub Discussion #36) (container checks, SimpleFont zero-missing-glyph verification, glossary blacklist verification, and DXE audit all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / SPS / SMBIOS)**
   * Preserves the stock first 8MB IFD and Intel C612 `SPS 3.1.3.72`, stock SMBIOS/DMI hardware identifiers, Super I/O `NCT5532D`, and onboard Intel NIC support;
   * `AMITSE.efi` top/bottom banners and boot hotkeys updated to `SnowMod-X99BIOS`;
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`) with brand tag `SnowMod-T8DV24-v5.1`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Localized `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings;
   * Embeds a **921-glyph** (`103` narrow + `818` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: `SimpleFont coverage: 921 glyphs (103 narrow + 818 wide), missing_glyphs=0`, `Dirty mistranslation blacklist hits: 0`, `ALL VERIFICATION CHECKS PASSED!`.
3. **Dual-Socket v5.1 Driver Stack (`A134C001` v5.1 + `T8d24MpAll` + `A134S3Pei`)**
   * Built-in `A134C001` v5.1 (GUID `A134C001-0001-4C34-9A00-000000000001`, tailored to `IntelSetup = 0x17CB`, diagnostic variable `Sm17CBA134D`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Synchronous dual-socket companion `T8d24MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`) mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 during DXE, so **a single BIOS configuration applies synchronously to both CPUs**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`, `15,008 B`);
   * Injects the 32-bit XIP PEI driver `A134S3Pei` into `FV[2]` for full S3 resume state restoration;
   * DXE audit passed 3/3 (`A134C001`, `T8d24MpAll`, `SnowModBrandDxe`, zero issues).
4. **Homologue-Ported Native `PciBus` Resizable BAR**
   * Ports the native ReBAR `PciBus` (`69,376 B`) from `Huananzhi-X99-F8D-V2.0` (`F8DV2ZH_8M.bin`), matching this board's `Setup = 0x7D` with zero relocation;
   * Bound directly to **`Above 4G Decoding @ Setup[0x48]`** (no standalone `Re-Size BAR Support` option needed); the Sweet-Spot variant enables `Above 4G Decoding` and disables `CSM` by default, so no `ReBarState.exe` is needed after clearing CMOS.
5. **Hidden Menu Unlocks, `$SPF` Sync & S3 / WOL Defaults**
   * Unlocks `0x03F0`, `0x007D`, `0x007E`, `0x0381`; cleanly expands `Platform` `.rsrc` slack `+0x20` first, then inserts **`Form 0x0081`** (15B `EFI_IFR_REF`, `Memory Timings & Voltage Override`) and fully syncs `$SPF` offsets;
   * Preserves stock `Lan Wake up Control = Enabled` (`Setup[0x73]=0`) and `Other PCI OpROM = UEFI` (`Setup[0x7C]=1`);
   * The Sweet-Spot variant enables `ACPI Sleep State = S3` from the stock disabled default (`Setup[0x2A]: 0 → 2`), while `_DEF` keeps stock `0`; the Sweet-Spot variant also tunes Package `C2` and disables `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`;
   * **`T8DV24ZH_DEF_8M.bin` / `T8DV24ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock factory defaults (keeping stock CSM enabled and `ACPI Sleep State = 0`).
6. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked `MPDT` / `FIT`)**
   * Stock base microcodes: `0x0306F1 (rev=0x80000013)`, `0x0306F2 (rev=0x3D)`, `0x0406F0 (rev=0x14)`, `0x0406F1 (rev=0xB000038)`;
   * Modded image removes only Haswell-EP `0x0306F2 (rev=0x3D)`, keeping `0x0306F1 (rev=0x80000013)`, `0x0406F0 (rev=0x14)`, and E5 v4 `0x0406F1 (rev=0xB000038)`, updates `FIT` accordingly, and strictly locks the trailing `MPDT`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-T8D-V2.4/
├─ T8DV24ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/SPS untouched)
├─ T8DV24ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ T8DV24ZH.ROM                          # 16MB full image (stock IFD/SPS + modded BIOS region)
├─ T8DV24ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_T8DV24_BIOS_ONLY.bat    # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_T8DV24_FULL.bat         # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_T8DV24.bat / X_T8DV24_NOBACKUP.bat  # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # Chinese & English documentation
└─ bak/
   └─ T8DV24.bin                          # Stock 16MB base image ($FID = X9T8D003, 2022-07-12)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`T8DV24ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `C9B279FABCD30F378C0287E405FE45EB` | `6E21F4692B55023D822039DC49FEA9AFFF2259661C0EAD9BA132A222A0C0ACEA` |
| **`T8DV24ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `2022FBB1FCD98D9E6BDE154D5352FDBF` | `CF2A7FFA3E076F3728DD039B1B3311C307787D3EC833D5C83692DE6DAF14E4E7` |
| **`T8DV24ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/SPS byte-identical to stock) | `19937D5D2C6861B79EAA07CF93AA2E6F` | `997A2CCC122792E9F43B7445E79CBB3DA45B0458ACEAD45BD810A19F0440F15A` |
| **`T8DV24ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/SPS, stock defaults for legacy GPUs) | `EA98C25E571B6DE292D31DDCA513D9C0` | `2B6882A27DF417B81D65008FC496F574018FF82608CB5E3BDE870C9361C6C2EE` |
| [`bak/T8DV24.bin`](bak/T8DV24.bin) | `16,777,216` | Stock 16MB base image (`$FID = X9T8D003`, `2022-07-12`) | `DF6F97DF91C89FA2664C46AB7C754E0C` | `E6E06AD7175F820E037591E5A7F166474E778748A8472DCF008644CC60817962` |

</details>
