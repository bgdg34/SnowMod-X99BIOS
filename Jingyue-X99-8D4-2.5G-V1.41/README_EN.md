# JGINYUE X99-8D4/2.5G Dual-Socket V1.41 (Custom BIOS)

> **Supported Motherboard**: JGINYUE (精粤) X99-8D4/2.5G Dual-Socket Board V1.41 (Dual LGA2011-3, DDR4 8 slots, genuine Intel C612 server PCH `SPS`, `PCHSTRP0=0x4120D783`, Super I/O `NCT5532D`, `$FID = J9984402`, `2024-09-19`, 16 MB SPI Flash) ｜ **Verification Status**: ⚠️ Not yet hardware-tested (community check-ins welcome!)
> **Quick Entry**: [📥 Download One-Click Flash Kit](https://github.com/snow930/SnowMod-X99BIOS/releases/download/JY8D4/Jingyue-X99-8D4-2.5G-V1.41-flash-kit.zip) ｜ [中文说明](README.md)

Deeply customized based on the official "mass-production BIOS" [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) inside the official JGINYUE webpage `id/225` (`$FID = J9984402`, `2024-09-19`; cleaner as a reconstruction base than the official so-called "turbo BIOS", collected via GitHub Issue #55), fully preserving the stock first 8MB IFD / C612 `SPS`, stock SMBIOS/DMI hardware identifiers, and Super I/O (`NCT5532D`); provides a Chinese–English reference & annotation UI, `A134C001` v5.1 + `Jy8d4MpAll` dual-socket dynamic all-core turbo unlock, 3-rail IA/CLR/SA undervolting, power-limit decoupling, and the stock native `PciBus` Resizable BAR.

---

## ✨ What You Get After Flashing

- **Player-Focused Chinese–English Reference & Annotation Menus**: Localized from stock English `AMITSE`, `Setup`, and `Platform`, with `[Original English Name]` and **`[本固件]`** practical notes pinned at the top of the right-pane help; embeds a homologous `SimSun 16px` bitmap font (**`908` glyphs**) with **0 missing glyphs** and 0 glossary blacklist hits.
- **Dual-Socket Dynamic E5 v3 Turbo Unlock + 3-Rail IA/CLR/SA Undervolt & Power-Limit Decoupling**: Integrates the `A134C001` v5.1 main engine (`IntelSetup = 0x17C5`, diagnostic variable `Jy8d4A134Dig`) and the synchronous dual-socket companion `Jy8d4MpAll`, supporting independent `5–110 mV` undervolting for Core (IA), Ring/Cache (CLR), and System Agent (SA), and decoupling `PpmInitialize` so PL1/PL2 (default `Auto` fused TDP, manual cap `300W/350W`) work from the BIOS menu; **configure once in BIOS and it applies synchronously to both CPUs**; automatically skips multiplier unlock on E5 v4 while retaining voltage tuning.
- **Stock Native Resizable BAR Out of the Box (No Tool Required)**: Leaves the **stock `PciBus` untouched** (native ReBAR), bound directly to **`Above 4G Decoding @ Setup[0x0034]`** and **`Re-Size BAR Support @ Setup[0x0035]`**; the Sweet-Spot variant enables both by default with `CSM Support @ Setup[0x0060]` disabled, and **no `ReBarState.exe` is needed**.
- **Hidden Menus Unlocked + Stock Defaults Preserved**: Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`); stock `Form 0x0081` (`Memory Timings & Voltage Override`) is already open; the Sweet-Spot variant syncs `Overclocking Lock = Disable`, `Storage/Video = UEFI`, Package `C2`, disables `C3`/`C6`/`DMI ASPM`, and sets `Offset Prefix = [-]` (`L1 Substates`/`MemTest` are already disabled in stock defaults), while `_DEF` keeps stock CSM enabled and other stock defaults; stock `ACPI Sleep State = Suspend Disabled` (`Setup[0x0022]=0`) is fully preserved (stock `Setup` has no S3 sleep option).
- **Win11 24H2/25H2 Microcode Safe Bypass**: Bundles `WIN11_MCUPDATE_TOGGLE.bat` using a Microsoft WHQL-signed placeholder, avoiding the boot-repair loop caused by directly deleting files.

---

## ⚠️ Must-Read Before Flashing (4 Red Lines)

> [!CAUTION]
> 1. **Verify Motherboard Revision & Memory Type (DDR4 8-Slot Dual-Socket — NEVER Cross-Flash)**: This firmware is **strictly for JGINYUE X99-8D4/2.5G Dual-Socket Board V1.41 (Dual LGA2011-3, DDR4 8 slots, genuine Intel C612 server PCH `SPS`, `PCHSTRP0=0x4120D783`, `NCT5532D`, `$FID = J9984402`, `2024-09-19`, 16 MB SPI Flash)**; **NEVER cross-flash onto the DDR3 `Jingyue-X99-8D3/2.5G` (`8D3`) or Huananzhi `X99-F8D`/`X99-T8D` or any other board — cross-flashing will brick the board!** Container, PE checksum, ReBAR policy offsets, IFR, and font coverage checks all passed, but this build is **not yet hardware-tested** — always keep a stock backup first; if the board fails to POST or shows a hang code, write back the full 16 MB `.ROM` or your original backup with an SPI programmer (never clip-flash `_8M.bin` onto a 16 MB chip).
> 2. **Pick the Right Variant Before Flashing (Interactive Choice in Script)**:
>    * Choose **`[1]` Sweet-Spot Default** (`JY8D4ZH_8M.bin`): If your GPU supports pure UEFI/GOP and your OS drive uses GPT partitioning, choose this for **native ReBAR enabled out of the box** (`CSM` disabled, both `Above 4G Decoding` and `Re-Size BAR Support` enabled, `OverClocking Feature` enabled, `Overclocking Lock = Disable`, `Storage/Video = UEFI`, Package `C2`, `C3`/`C6`/`DMI ASPM` disabled, `Offset Prefix = [-]`; `ACPI Sleep State` remains stock `Suspend Disabled`).
>    * Choose **`[2]` Stock-Defaults Variant** (`JY8D4ZH_DEF_8M.bin`): **For older GPUs, mining cards, non-GOP GPUs, or if you are unsure whether your GPU/OS supports pure UEFI**, strongly choose this! It retains 100% of all modded features, menu unlocks, and localized font, keeping stock `CSM` enabled, `Storage/Video = Legacy`, `Above 4G Decoding`/`Re-Size BAR Support` disabled, `OverClocking Feature = Disabled`, `Overclocking Lock = Enable`, Package `C0/C1`, `C3`/`C6`/`DMI ASPM` enabled, `Offset Prefix = [+]`, and `ACPI Sleep State = Suspend Disabled` by default so **it is guaranteed to POST and display without a black screen**; you can adjust settings in BIOS afterward.
> 3. **Prefer Flashing Only the 8MB BIOS Region**: Extract to a **short ASCII-only path** (e.g., `C:\JY8D4\`) and prefer running **`FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat`** to flash only the latter 8MB without touching stock IFD/SPS — lowest risk, with automatic read-back verification.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` or `Re-Size BAR Support` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → 视频 (Video)` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G Decoding` / `Re-Size BAR Support`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 3-Step Flash & Quick Start

### Step 1: One-Click Firmware Flash (Windows)

1. Extract the package to a **short ASCII-only path** (e.g., `C:\JY8D4\`).
2. Right-click **`FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat`** → **Run as administrator** (if Windows blocks the FPT driver, disable Windows Security → Core Isolation → Memory Integrity and reboot first; if the script shows a hardware cross-check prompt, verify the PCB silkscreen shows JGINYUE X99-8D4/2.5G Dual-Socket V1.41, DDR4 8 slots, and `$FID = J9984402` before continuing).
3. Enter **`1`** (Sweet-Spot `JY8D4ZH_8M.bin`) or **`2`** (Stock-Defaults `JY8D4ZH_DEF_8M.bin`), verify the board info and enter **`Y`**; the script automatically backs up your current BIOS as `BACKUP_BIOS_PRE_JY8D4.BIN` (verifying `8,388,608` bytes), writes the firmware (press **`Y`** when FPT prompts), and performs automatic read-back verification.

> **Alternative Methods**: For a full 16 MB flash, use **`FLASH_WINDOWS_JY8D4_FULL.bat`** (auto backup: `BACKUP_PRE_JY8D4.BIN`; if it reports `Error 280`, the ME region is locked as normal hardware protection — use `FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat` instead); in DOS/FreeDOS run **`X_JY8D4.bat`** (no-backup script: `X_JY8D4_NOBACKUP.bat`); for SPI programmer recovery, flash the full `JY8D4ZH.ROM` (or `JY8D4ZH_DEF.ROM`) and clear CMOS.

### Step 2: Clear CMOS & Tune Undervolting as Needed

1. After rebooting from the flash, power off and **clear CMOS once** (or enter BIOS, press **`F3`** to Load Optimized Defaults, then **`F4`** to Save & Exit).
2. On dual-socket boards you only need to configure once: `Jy8d4MpAll` mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 so both CPUs apply the settings synchronously. Note that this board's stock `Setup` has no S3 sleep option — `ACPI Sleep State` only supports the stock `Suspend Disabled` (`Setup[0x0022]=0`), which both the Sweet-Spot and `_DEF` variants keep. Enter **`Intel 平台设置 → 超频设置`** and tune as needed:

| Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Starter Value | Plain-English Effect |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, already default on Sweet-Spot) | Master switch for turbo unlock and voltage tuning; when disabled the driver changes no MSR |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or `36` | `0` automatically unlocks max all-core turbo; enter a multiplier cap to reduce heat/noise |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset` / `Offset Prefix`) | `50` ~ `65` / **`[-]`** | Start stress-testing from `-50 mV` (`5 mV` steps, range `5–110 mV`) |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins under heavy large-RAM loads improves cache & IMC stability |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset` / `Offset Prefix`) | `35` ~ `45` / **`[-]`** | With large RAM capacities, don't push too low to avoid WHEA errors (`5–110 mV`) |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / **`[-]`** | Safely skipped if Domain 3 is fused/unsupported on retail Xeon steppings (`5–110 mV`) |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`CPU C State Control → Package C State limit / C3 / C6 report`) | `C2 状态` / `禁用` / `禁用` (`C2` / `Disabled` / `Disabled`, already default on Sweet-Spot) | Prevents voltage-droop freezes during sudden light/heavy load transitions under heavy undervolt |
| `功耗限制 → 长时/短时功耗限制` (`Power Limit → Long/Short Duration Power Limit`) | `0` (Auto) or manual value | `0` runs at CPU factory fused TDP; manual cap `300W / 350W` with `PL2 ≥ PL1`; `PL1 Tau` defaults to `1 s` |

> [!WARNING]
> **Must-Check Before Tuning Voltage: `偏移符号` (`Offset Prefix`) MUST be set to `[-]` (minus sign, pre-configured on Sweet-Spot)!** Never change it to `[+]` (the engine safely ignores positive offsets); the valid `A134C001` v5.1 undervolt range is `5–110 mV` (`5 mV` steps).

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage, manual cap `300W / 350W` on this build) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Win11 Microcode Toggle & Verification (E5 v3 Turbo Unlock Only)

1. Once in Windows, right-click **`WIN11_MCUPDATE_TOGGLE.bat`** → **Run as administrator**, and press **`Y`** to enable the Microsoft-signed microcode bypass (**NEVER delete `System32\mcupdate_GenuineIntel.dll` directly**, or Win11 24H2/25H2 will enter an automatic repair BSOD boot loop). E5 v4 CPUs or Linux / ESXi hosts can skip this step.
2. This build uses the stock native `PciBus` ReBAR engine, so **you do NOT need to run `ReBarState.exe`**. Reboot and verify all-core turbo, negative voltage offsets, and `Resizable BAR = Enabled` in CPU-Z / HWiNFO / GPU-Z.

---

## ❓ FAQ, WOL Troubleshooting & Rollback

**Q: What if I get a black screen on boot or no display on an older GPU after flashing?**  
A: The Sweet-Spot build disables CSM by default (pure UEFI). If you are using a legacy or mining GPU without UEFI GOP support, flash **`[2]` Stock-Defaults (`JY8D4ZH_DEF_8M.bin`)** instead, or temporarily use a GOP-capable GPU to enter BIOS and enable `CSM 兼容支持` (`CSM Support`).

**Q: Why does GPU-Z still show `Resizable BAR` as `Disabled` in Windows?**  
A: Check the following in order:
1. Whether you cleared CMOS or pressed `F3` (Load Optimized Defaults) and `F4` (Save) after flashing;
2. Whether `大于 4G 地址解码` (`Above 4G Decoding @ Setup[0x0034]`) and `Resizable BAR 支持` (`Re-Size BAR Support @ Setup[0x0035]`) are both `Enabled` and `CSM` is `Disabled` in BIOS (this build uses the stock native `PciBus`, bound to those two `Setup` switches, with no need to run `ReBarState.exe`);
3. Whether your OS drive uses GPT + UEFI boot mode, and whether your GPU hardware and driver support ReBAR.

**Q: Why is there no S3 sleep option in BIOS?**  
A: This board's stock `Setup` has no S3 sleep option: `ACPI Sleep State` (`Setup[0x0022]`) only provides the stock `Suspend Disabled` (`0`), which both the Sweet-Spot and `_DEF` variants keep. The PEI XIP driver `A134S3Pei` is written to `FV[2]` (`@0x6BFE60`) for S3 resume state restoration, but the menu exposes no S3 switch.

**Q: Wake-on-LAN (WOL) does not work — how do I troubleshoot?**  
A: This board exposes `Wake on LAN` (`IntelSetup[0xE4]`, stock default `Disabled`) and `PCH Internal LAN` (`IntelSetup[0xE1]`, stock default `Enabled`) under `Intel 平台设置 → PCH 配置 (PCH Configuration) → PCH 设备 (PCH Devices) → 网络 (Networking)`; both the Sweet-Spot and `_DEF` variants leave these stock defaults untouched. Check:
1. Confirm `PCH Internal LAN = Enabled` in BIOS and manually set `Wake on LAN = Enabled`;
2. Enable WOL in the OS/driver (Windows NIC properties → "Wake on Magic Packet"; Linux `ethtool -s eth0 wol g`), and verify the onboard NIC link LED stays lit/blinking while in S5 — if the LED goes completely dark after shutdown, the OS shutdown path cut NIC PHY power.

**Q: How do I roll back to my pre-flash backup or the stock factory image?**  
A:
* **Restore pre-flash backup** (recommended): From an elevated terminal in an ASCII-only folder, run `fptw64.exe -f BACKUP_BIOS_PRE_JY8D4.BIN -bios` (if you used the full 16 MB script, the backup file is `BACKUP_PRE_JY8D4.BIN`; run `fptw64.exe -f BACKUP_PRE_JY8D4.BIN`).
* **Restore stock 16 MB image**: Copy [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) to the current directory and run `fptw64.exe -f J9984402_stock.bin` in an elevated terminal (or write via SPI programmer).
* **Restore original Win11 microcode**: Run **`WIN11_MCUPDATE_TOGGLE.bat`** and press **`R`** to restore losslessly.

---

## 🔧 Technical Details, File List & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-level architecture & mod technical details</summary>

Deeply customized based on the official "mass-production BIOS" [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) inside the official JGINYUE webpage `id/225` (`$FID = J9984402`, `2024-09-19`; cleaner as a reconstruction base than the official so-called "turbo BIOS", collected via GitHub Issue #55) (container check, SimpleFont zero-missing-glyph check, and glossary blacklist check all passed):

1. **Stock Base & `SnowMod-X99BIOS` Branding (IFD / SPS / SMBIOS)**
   * Fully preserves the stock first 8MB IFD and Intel C612 `SPS`, stock SMBIOS/DMI hardware identifiers, and Super I/O `NCT5532D`;
   * The stock `AMITSE` has no hardcoded PE banner strings; `AMITSE` HII #2/#3 are updated to `SnowMod-X99BIOS` in Stage 6;
   * Injected `SnowModBrandDxe` (GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`, `4,696 B`) with brand tag `SnowMod-JY8D4-v5.1`, **fully preserving stock Type 2 motherboard manufacturer and model**.
2. **Chinese–English Reference & Annotation UI + SimSun 16px Bitmap Font**
   * Localized `AMITSE`, `Setup`, and `Platform`, keeping `[Original English Name]` on the first line of right-pane help plus `[本固件]` practical notes and anti-garble warnings;
   * Embeds a **908-glyph** `SimSun 16px` 1bpp `SimpleFont` bitmap font; verification results: **0 missing glyphs**, **0 glossary blacklist hits**.
3. **Dual-Socket v5.1 Driver Stack (`A134C001` v5.1 + `Jy8d4MpAll` + `A134S3Pei`)**
   * Built-in `A134C001` v5.1 (GUID `A134C001-0001-4C34-9A00-000000000001`, `11,866 B`, tailored to `IntelSetup = 0x17C5`, diagnostic variable `Jy8d4A134Dig`), supporting dynamic turbo unlock, Auto fused TDP + PCU CSR sync, and independent IA / CLR / SA `[-]` undervolting (`5–110 mV`, `5 mV` steps); automatically skips multiplier unlock on E5 v4 while retaining voltage tuning;
   * Synchronous dual-socket companion `Jy8d4MpAll` (GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`, `8,286 B`) mirrors Socket 0 MSRs and PCU CSR `Tau` to Socket 1 during DXE, so **a single BIOS configuration applies synchronously to both CPUs**;
   * Applies the 3-site anti-overwrite patch to `PpmInitialize` (`sigB`) and updates the PE checksum;
   * Injects the PEI XIP driver `A134S3Pei` into `FV[2]` (written `@0x6BFE60`) for full S3 resume state restoration; **note that this board's stock `Setup` has no S3 sleep option and only supports the stock `Suspend Disabled` (`Setup[0x0022]=0`)**.
4. **Stock Native `PciBus` Resizable BAR (Stock `PciBus` Untouched)**
   * Keeps the stock native ReBAR `PciBus` untouched (GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`), bound directly to `Above 4G Decoding @ Setup[0x0034]` and `Re-Size BAR Support @ Setup[0x0035]`;
   * The Sweet-Spot variant enables both `Above 4G Decoding` and `Re-Size BAR Support` and disables `CSM Support @ Setup[0x0060]` by default, so no `ReBarState.exe` is needed after clearing CMOS.
5. **Hidden Menu Unlocks, Default Sync & Stock-Defaults Variant**
   * Unlocks `0x03F0` (`OverClocking Feature`), `0x007D` (`Page Policy`), `0x007E` (`Memory Training`), and `0x0381` (`XE Ratio Limit`); stock `Form 0x0081` (`Memory Timings & Voltage Override`) is already open;
   * Sweet-Spot defaults: `Above 4G Decoding = Enabled`, `Re-Size BAR Support = Enabled`, `CSM Support = Disabled`, `Storage = UEFI`, `Video = UEFI`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disable`, `Package C State limit = C2`, `CPU C3/C6 report = Disable`, `PCH DMI ASPM = Disabled`, and four `Offset Prefix = [-]` entries; `L1 Substates` and `MemTest` are already disabled in stock defaults;
   * `_DEF` Stock-Defaults variant: retains 100% of modded features, menu unlocks, and localized font, restoring only default values to stock (`CSM Support = Enabled`, `Storage/Video = Legacy`, `Above 4G Decoding = Disabled`, `Re-Size BAR Support = Disabled`, `OverClocking Feature = Disabled`, `Overclocking Lock = Enable`, Package `C0/C1`, `CPU C3/C6 = Enable`, `PCH DMI ASPM = Enabled`, `Offset Prefix = [+]`, `ACPI Sleep State = Suspend Disabled`);
   * Both the Sweet-Spot and `_DEF` variants keep stock `ACPI Sleep State = Suspend Disabled` (`Setup[0x0022]=0`).
6. **Precision Microcode Cleanup (Supports E5 v3 Turbo Unlock & E5 v4 Drop-In, Locked `MPDT` / `FIT`)**
   * Stock base microcodes: `0x0306F0 (rev=0xFFFF0017)`, `0x0306F1 (rev=0x00000014)`, `0x0306F2 (rev=0x0000003D)`, `0x0406F0 (rev=0x00000014)`, `0x0406F1 (rev=0x0B00002E)`;
   * Modded image removes only Haswell-EP `0x0306F2 (rev=0x3D)`, keeping `0x0306F0`, `0x0306F1`, `0x0406F0`, and E5 v4 `0x0406F1 (rev=0x0B00002E)`, syncing `FIT` (4 Type `0x01` entries) and strictly locking `MPDT @+0x26400`.

</details>

<details>
<summary>📦 Click to expand: Directory file list & MD5 / SHA-256 checksums</summary>

```text
Jingyue-X99-8D4-2.5G-V1.41/
├─ JY8D4ZH_8M.bin                        # 8MB BIOS region image (recommended first choice, keeps stock IFD/SPS untouched)
├─ JY8D4ZH_DEF_8M.bin                    # Stock-defaults 8MB BIOS region (keeps stock defaults for legacy GPUs)
├─ JY8D4ZH.ROM                           # 16MB full image (stock IFD/SPS + modded BIOS region)
├─ JY8D4ZH_DEF.ROM                       # Stock-defaults 16MB full image (keeps stock defaults for legacy GPUs)
├─ FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat     # Windows primary: UAC elevation + backup + 8MB BIOS-only flash + read-back verify
├─ FLASH_WINDOWS_JY8D4_FULL.bat          # Windows alternative: UAC elevation + backup + full 16MB flash
├─ X_JY8D4.bat / X_JY8D4_NOBACKUP.bat    # DOS: full 16MB flash scripts
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 Microsoft-signed microcode bypass script
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # Chinese & English documentation
└─ bak/
   └─ J9984402_stock.bin                 # Stock 16MB base image ($FID = J9984402, 2024-09-19)
```

| File | Size (Bytes) | Description | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JY8D4ZH_8M.bin`** | `8,388,608` | Modded 8MB BIOS-only region (`0x800000–0xFFFFFF`, preferred for Windows `-bios`) | `1A90520887EAA362F8E440A860CF00AB` | `6A6E2C4BCBC1C0D48EE907E56154D5B78C29107EC61416AC62779924415AA5B3` |
| **`JY8D4ZH_DEF_8M.bin`** | `8,388,608` | Stock-defaults 8MB BIOS-only region (retains stock defaults for legacy/non-GOP GPUs) | `59364FD38A02D00ABC211310FF26D8C3` | `D11A0C5B378F57B39C0F438DA299817B2D166F2D5990D45E39705A46E46616FC` |
| **`JY8D4ZH.ROM`** | `16,777,216` | Modded 16MB full image (first 8MB IFD/SPS byte-identical to stock) | `A861D7FB1BC764DBF2A1F17CB8541D33` | `3710179C383E529BA9613B5AB590712E96908CF06822E521EE687EDDD9772E6D` |
| **`JY8D4ZH_DEF.ROM`** | `16,777,216` | Stock-defaults 16MB full image (first 8MB stock IFD/SPS, stock defaults for legacy GPUs) | `FACCCDF31AD1B215B8D04ACC4644A6A6` | `9D80C5EB8EFAA2B0BD195FB0F356D490BF10936FB2411359E444C7A326DF553B` |
| [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) | `16,777,216` | Stock 16MB base image (`$FID = J9984402`, `2024-09-19`) | `4E6AB830854FF08C45F9C53751CDC998` | `0A2072B1B8526EE3FDB59F35D94B76848FED48566CB265F8872BE62B282ED9D4` |

</details>
