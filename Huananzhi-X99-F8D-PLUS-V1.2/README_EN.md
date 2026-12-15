# HUANANZHI X99-F8D PLUS V1.2 Dual-Socket (Custom BIOS)

> **Supported Motherboard**: HUANANZHI X99-F8D PLUS V1.2 Dual-Socket (LGA2011-3 DDR4, genuine Intel C612 server PCH `SPS 3.1.3.72`, `NCT5532D`, dual Realtek GbE NICs (`RtkUndiDxe`), `$FID = X9F8P003`, `2022-12-10`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/F8DPV12/Huananzhi-X99-F8D-PLUS-V1.2-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the stock base image [`bak/F8DPV12.bin`](bak/F8DPV12.bin) (`F8DPV12.bin`) inside the official HUANANZHI package `X99-F8DPLUSV1.2 22-12-10.rar` (collected via GitHub Discussion #53 / #43) (`$FID = X9F8P003`, `2022-12-10`), preserving the stock first 8MB IFD/SPS (`3.1.3.72`), stock SMBIOS/DMI hardware identifiers, Super I/O (`NCT5532D`), and onboard dual Realtek GbE NIC (`RtkUndiDxe`) support; provides Chinese–English reference & annotation UI, `A134C001` v5.1 + `F8dp12MpAll` dual-socket dynamic all-core turbo unlock, 3-rail IA/CLR/SA undervolting, power-limit decoupling, S3 resume persistence, and a homologue-ported native Resizable BAR.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (`103` narrow + `818` wide, `921` glyphs total) with **0 missing glyphs**, no blank glyphs, and 0 glossary blacklist hits.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.1 main engine (`IntelSetup = 0x17CB`, diagnostic variable `Sm17CBA134D`) and the synchronous dual-socket companion `F8dp12MpAll`, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` fused TDP, manual cap `300W/350W`) work from the BIOS menu; **configure once in BIOS and it applies synchronously to both CPUs**; automatically skips multiplier unlock on E5 v4 while retaining voltage tuning.
- **Ported Homologue Native Resizable BAR Out of the Box (No Tool Required)**: Ports the native `PciBus` (`69,376 B`) from `Huananzhi-X99-F8D-V2.0` (`F8DV2ZH_8M.bin`) — same `Setup = 0x7D`, exact zero-relocation match — bound directly to **`Above 4G Decoding @ Setup[0x48]`** (no standalone `Re-Size BAR Support` option needed); the Sweet-Spot variant enables `Above 4G Decoding` with `CSM` disabled by default, and **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + S3 / WOL Preserved**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`), inserts **`Form 0x0081`** (15B `EFI_IFR_REF`, `Memory Timings & Voltage Override`) and fully syncs `$SPF`; preserves stock **`Lan Wake up Control = Enabled`** (`Setup[0x73]=0`) and `Other PCI OpROM = UEFI` (`Setup[0x7C]=1`); the stock base already has `ACPI Sleep State = S3` enabled (`Setup[0x2A]=2`), and the Sweet-Spot variant also tunes Package `C2` and disables `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`.
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundles `WIN11_MCUPDATE_TOGGLE.bat` using a Microsoft WHQL-signed placeholder, avoiding the boot-repair loop caused by directly deleting files.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (DDR4 Dual-Socket — NEVER Cross-Flash)**: This firmware is **strictly for HUANANZHI X99-F8D PLUS V1.2 Dual-Socket (DDR4, genuine Intel C612 server PCH `SPS 3.1.3.72`, `$FID = X9F8P003`, `2022-12-10`, 16MB SPI Flash, `NCT5532D`)**; **NEVER cross-flash onto `X99-F8D PLUS V1.3 (X9F8P009)`, `X99-F8D V2.0/V3.x`, or `X99-T8D (DDR3)` — cross-flashing will brick the board!** Container, PE checksum, ReBAR relocation, IFR, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`F8DPV12ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`CSM` disabled, `Above 4G Decoding` enabled by default).
>    * Choose **`[2]` Stock-Defaults Variant** (`F8DPV12ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It keeps 100% of all modded features, only leaving stock CSM enabled and stock defaults by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\F8DPV12\`) and prefer running **`FLASH_WINDOWS_F8DPV12_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/SPS — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows)

1. Extract the package to a **short ASCII-only path** (e.g., `C:\F8DPV12\`).
2. Right-click **`FLASH_WINDOWS_F8DPV12_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first; if the script shows a hardware cross-check prompt, verify the PCB silkscreen and `$FID = X9F8P003` before continuing).
3. Enter **`1`** (Sweet-Spot `F8DPV12ZH_8M.bin`) or **`2`** (Stock-Defaults `F8DPV12ZH_DEF_8M.bin`), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS as `BACKUP_BIOS_PRE_F8DPV12.BIN` (verifying `8,388,608` bytes), writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.

> **Alternative Methods**: For a full 16 MB flash, use **`FLASH_WINDOWS_F8DPV12_FULL.bat`**; in DOS/FreeDOS run **`X_F8DPV12.bat`** (no-backup script: `X_F8DPV12_NOBACKUP.bat`); for SPI programmer recovery, flash the full `F8DPV12ZH.ROM` (or `F8DPV12ZH_DEF.ROM`) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. On dual-socket boards you only need to configure once: `F8dp12MpAll` mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 so both CPUs apply the settings synchronously. Enter **`Intel 平台设置 → 超频设置`** and tune as needed:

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
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`F8DPV12ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding`) is `Enabled` and `CSM` is `Disabled` in BIOS (this build binds ReBAR directly to `Above 4G Decoding @ Setup[0x48]`, with no standalone `Re-Size BAR Support` toggle and no need to run `ReBarState.exe`);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: Wake-on-LAN (WOL) does not work — how do I troubleshoot?**  
A: Both the Sweet-Spot and `_DEF` variants preserve the stock **`Lan Wake up Control = Enabled`** (`Setup[0x73]=0`). Check:
1. Confirm `Lan Wake up Control` is `Enabled` in BIOS; set `AC Power Loss` to `Power Off` or `Last State`;
2. Enable WOL in the OS/driver (Windows NIC properties → "Wake on Magic Packet"; Linux `ethtool -s eth0 wol g`). This board has dual Realtek GbE NICs (`RtkUndiDxe`); under ESXi the Realtek driver may not arm the PHY for Magic Packet listening on a clean shutdown, so prefer a driver supporting `WakeOnMagicPacket` and verify the NIC link LED stays lit/blinking while in S5 — if the LED goes completely dark after shutdown, the OS shutdown path cut NIC PHY power.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f BACKUP_BIOS_PRE_F8DPV12.BIN -bios`.
* **Restore stock 16MB image**: Copy [`bak/F8DPV12.bin`](bak/F8DPV12.bin) to the current directory and run `fptw64.exe -f F8DPV12.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the stock base image `F8DPV12.bin` inside the official HUANANZHI package `X99-F8DPLUSV1.2 22-12-10.rar` (`$FID = X9F8P003`, `2022-12-10`, GitHub Discussion #53 / #43) (container checks, SimpleFont zero-missing-glyph verification, glossary blacklist verification, and DXE audit all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / SPS / SMBIOS)**
   * Preserves the stock first 8MB IFD and Intel C612 `SPS 3.1.3.72`, stock SMBIOS/DMI hardware identifiers, Super I/O `NCT5532D`, and onboard dual Realtek GbE NIC (`RtkUndiDxe`) support;
   * `AMITSE.efi` top/bottom banners and boot hotkeys updated to `SnowMod-X99BIOS`;
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`) with brand tag `SnowMod-F8DPV12-v5.1`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Localized `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings;
   * Embeds a **921-glyph** (`103` narrow + `818` wide) `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: `SimpleFont coverage: 921 glyphs (103 narrow + 818 wide), missing_glyphs=0`, `Dirty mistranslation blacklist hits: 0`, `ALL VERIFICATION CHECKS PASSED!`.
3. **Dual-Socket v5.1 Driver Stack (`A134C001` v5.1 + `F8dp12MpAll` + `A134S3Pei`)**
   * Built-in `A134C001` v5.1 (GUID `A134C001-0001-4C34-9A00-000000000001`, tailored to `IntelSetup = 0x17CB`, diagnostic variable `Sm17CBA134D`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`);
   * Synchronous dual-socket companion `F8dp12MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`) mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 during DXE, so **a single BIOS configuration applies synchronously to both CPUs**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`, `15,008 B`);
   * Injects the 32-bit XIP PEI driver `A134S3Pei` into `FV[2]` for full S3 resume state restoration;
   * DXE audit passed 3/3 (`A134C001`, `F8dp12MpAll`, `SnowModBrandDxe`, zero issues).
4. **Homologue-Ported Native `PciBus` Resizable BAR**
   * Ports the native ReBAR `PciBus` (`69,376 B`) from `Huananzhi-X99-F8D-V2.0` (`F8DV2ZH_8M.bin`), matching this board's `Setup = 0x7D` with zero relocation;
   * Bound directly to **`Above 4G Decoding @ Setup[0x48]`** (no standalone `Re-Size BAR Support` option needed); the Sweet-Spot variant enables `Above 4G Decoding` and disables `CSM` by default, so no `ReBarState.exe` is needed after clearing CMOS.
5. **Hidden Menu Unlocks, `$SPF` Sync & S3 / WOL Defaults**
   * Unlocks `0x03F0`, `0x007D`, `0x007E`, `0x0381`, inserts **`Form 0x0081`** (15B `EFI_IFR_REF`, `Memory Timings & Voltage Override`), and fully syncs `$SPF` offsets;
   * Preserves stock `Lan Wake up Control = Enabled` (`Setup[0x73]=0`) and `Other PCI OpROM = UEFI` (`Setup[0x7C]=1`);
   * The stock base already has `ACPI Sleep State = S3` enabled (`Setup[0x2A]=2`), kept enabled on both Sweet-Spot and `_DEF`; the Sweet-Spot variant tunes Package `C2` and disables `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`;
   * **`F8DPV12ZH_DEF_8M.bin` / `F8DPV12ZH_DEF.ROM`**: Retains 100% of modded features and localized font, restoring only the default storages back to stock factory defaults (keeping stock CSM enabled).
6. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked `MPDT` / `FIT`)**
   * Stock base microcodes: `0x0306F1 (rev=0x80000013)`, `0x0306F2 (rev=0x3D)`, `0x0406F0 (rev=0x14)`, `0x0406F1 (rev=0xB000038)`;
   * Modded image removes only Haswell-EP `0x0306F2 (rev=0x3D)`, keeping `0x0306F1 (rev=0x80000013)`, `0x0406F0 (rev=0x14)`, and E5 v4 `0x0406F1 (rev=0xB000038)`, updates `FIT` accordingly, and strictly locks the trailing `MPDT`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Huananzhi-X99-F8D-PLUS-V1.2/
├─ F8DPV12ZH_8M.bin                       # 8MB BIOS region image (recommended first choice, keeps stock IFD/SPS untouched)
├─ F8DPV12ZH_DEF_8M.bin                   # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ F8DPV12ZH.ROM                          # 16MB full image (stock IFD/SPS + modded BIOS region)
├─ F8DPV12ZH_DEF.ROM                      # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_F8DPV12_BIOS_ONLY.bat    # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_F8DPV12_FULL.bat         # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_F8DPV12.bat / X_F8DPV12_NOBACKUP.bat # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat              # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # Chinese & English documentation
└─ bak/
   └─ F8DPV12.bin                          # Stock 16MB base image ($FID = X9F8P003, 2022-12-10)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`F8DPV12ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `4802904081A3AD5C13BB301B7C53815A` | `4ABD0054DE14C7663D188470DAE78D8B67E8E8AC91E9CF1C738B6DC95C023298` |
| **`F8DPV12ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `A08D584C790D9B539235EA37F30C12CA` | `50C72D5AFDE749DE1AEED55CE488AEFCE7B1D81614E20E4D2318E32383E39CA4` |
| **`F8DPV12ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/SPS byte-identical to stock) | `EE09DB602B13A1A320A5E4AC088FD8FD` | `5920AECAFCE6F5069FA7A777F551419B948665116E4A1A39A139E1E5E40E034F` |
| **`F8DPV12ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/SPS, stock defaults for legacy GPUs) | `031F8620BADD6F4563228A2D949430DB` | `360CC8C043414BD65421E62B35DDF82F8AFB4AEBB8DA05BE202F4A3FFDD7600C` |
| [`bak/F8DPV12.bin`](bak/F8DPV12.bin) | `16,777,216` | Stock 16MB base image (`$FID = X9F8P003`, `2022-12-10`) | `79BE30D903C458F411AF32CC06C9486A` | `657368742AA47515BA4BBC45F5E30E6793C1B212058BFD6FBC217D13C3DC69DA` |

</details>
