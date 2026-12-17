# KOENAO / PlexHD X99-EV3 V1.23 (Modded BIOS)

> **Supported Motherboard**: KOENAO / PlexHD / Atermiter `ZX-99EV3 V1.23` (based on a hardware-dumped HUANANZHI `X99-TF` cross-flash base image, `$FID: GHX99014` / `2019-10-28` / Intel ME `9.1.37.1002`, **not a KOENAO factory base**; distinct from later `V1.51 / A9EV3403`—do NOT cross-flash)
> **Verification Status**: ⚠️ Not yet hardware-tested (full firmware structure, checksums, font, `$SPF`/NVAR 4-store defaults, and instruction-level relocation static checks passed; real-hardware power-on feedback pending)
> **Quick Entry**: [📦 Download All-in-One Flash Kit (Release Zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-EV3-V1.23/X99-EV3-V1.23-flash-kit.zip) · [📄 Hardware Dump Base Backup (X99-TF / GHX99014)](bak/ZX-99EV3_V1.23.bin) ｜ [中文说明](README.md)

This modded BIOS is deeply customized from the `ZX-99EV3 V1.23` hardware-dumped base image [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) (**inspection verified that this dump is actually an early `HUANANZHI X99-TF` cross-flashed firmware: `$FID: GHX99014`, build date `2019-10-28`, Intel ME `9.1.37.1002`, SMBIOS Type 2 `HUANANZHI / X99-TF`, rather than an official KOENAO `ZX-99EV3` factory base**), delivering **Chinese–English reference-and-annotation menus, E5 v3 dynamic all-core turbo with 3-rail Core/Ring/SA independent undervolting (`A134C001` v5 + 3-site `PpmInitialize` anti-overwrite patch), `ReBarDxe` configurable Resizable BAR, and full hidden overclocking menu unlocks**, while leaving the base IFD/ME, stock `PciBus`, thermal control, and LAN/audio drivers intact (`v5.2` fixes the transplanted `PciBus` POST `02` hang and missing `IntelRCSetup` tab; `v5.3` further unlocks `XE Ratio Limit` 2–24 cores, `CPU - Advanced Power Management Tuning` (including `PP0_CURT_CFG_CTRL_MSR`), `CPU C/T State Control`, `CPU Thermal Management`, `Uncore (SA Voltage)`, `SVID/FIVR`, and `TJ-Max offset`, and sets the Sweet-Spot default `Power Technology` to `Custom`).

---

## ✨ What Do You Get After Flashing?

- **Enthusiast-Focused Chinese–English Reference & Annotation Menus**: Concise professional Chinese in the left pane, `[Original English Name]` pinned at the top of the right-hand help pane, and `[本固件]` practical firmware notes on key items; embedded `SimSun 16px` bitmap font (`901` glyphs) with zero missing glyphs.
- **E5 v3 Dynamic All-Core Turbo + Core/Ring/SA 3-Rail Independent Undervolting + `PpmInitialize` Anti-Overwrite**: Injects the `A134C001` v5 DXE driver with the 3-site `PpmInitialize` anti-overwrite patch to automatically unlock max all-core turbo and sync IFR PL1/PL2 and PCU CSR power limits (default `Auto` factory fused TDP, with manual PL1/PL2 and time-window adjustment in `SOCKET RAPL`), allowing Core / Ring / SA undervolting (`5–110 mV`) and ratio tuning directly in BIOS.
- **`ReBarDxe` Resizable BAR Support (with `ReBarState.exe`)**: To stay compatible with the early `ZX-99EV3 V1.23` (`GHX99014`) hardware base and avoid the POST `02` hang triggered by cross-generational `PciBus` transplantation, `v5.3` continues the `v5.2` compatibility scheme, retaining the stock `PciBus` and injecting the `ReBarDxe` driver (CSM disabled and `Above 4G Decoding` enabled by default); in Windows, run `ReBarState.exe` as Administrator, enter `32`, press Enter, and reboot to enable Resizable BAR.
- **Hidden Overclocking, Power Management & Memory Tuning Menus Fully Unlocked**: Unlocks hidden submenus including `OverClocking Feature`, `Page Policy`, `Memory Training`, and `XE Ratio Limit` (`v5.3` unlocks all 1–24 core ratio limits); `v5.3` also unlocks `CPU - Advanced Power Management Tuning` (including `PP0_CURT_CFG_CTRL_MSR`; entering `2048` as the MSR `0x601` current limit removes the ICC limit), `CPU C State Control` / `CPU T State Control`, `CPU Thermal Management`, `Uncore (SA Voltage)`, `SVID/FIVR`, and `TJ-Max offset` (stock already exposes `Memory Timings & Voltage Override` inside `Memory Configuration`).
- **Precision Microcode Cleanup & Stability Tuning**: Removes `0x000306F2 rev 0x3D` microcode while fully preserving `MPDT` and E5 v4 `0x000406F1 rev 0x0B00002E`, with Package C2 limit preset and C6 / PCH DMI ASPM / PCIe Root Port 1~8 L1 Substates / MemTest disabled for high-load stability under turbo and undervolting.
- **Sweet-Spot Out-of-the-Box Default (`v5.3`)**: The Sweet-Spot edition defaults `Power Technology` to `Custom` (`IntelSetup[0x135A] = 2`), synchronized across all four default stores: `Platform` IFR, `FV[0]/FV[1] StdDefaults` (including the active `IntelSetup` tail node), `9221315B`, and `AMITSE $SPF`; the `_DEF` Stock-Defaults edition keeps the stock `Power Technology = Energy Efficient` (`1`).

---

## ⚠️ Must-Read Before Flashing

> [!CAUTION]
> 1. **Verify Motherboard Model & Hardware Revision**: Confirm your board is **KOENAO / PlexHD / Atermiter `ZX-99EV3 V1.23` (16 MB SPI Flash)**. This firmware uses the hardware-dumped cross-flashed **HUANANZHI `X99-TF` (`$FID: GHX99014`, `2019-10-28`, ME `9.1.37.1002`)** 16 MB base (**not a KOENAO in-house/factory base**), which differs from the `V1.51 (A9EV3403)` firmware base in [`Koenao-X99-EV3/`](../Koenao-X99-EV3/README.md)—**strictly do NOT cross-flash!** This firmware is currently **⚠️ not yet hardware-tested**; always back up your current working full image before flashing, ensure stable power, avoid flashing under heavy load, and have a hardware programmer ready.
> 2. **Select `[1]` Sweet-Spot Defaults or `[2]` Stock-Defaults (`_DEF`) Based on Your GPU**: The flash script interactively asks you to choose a version—**for modern UEFI GOP GPUs, choose `[1]` Sweet-Spot Defaults Edition** (CSM disabled, Above 4G and turbo/C-State/ASPM/L1 Substates tuning enabled by default); **for legacy / non-GOP display GPUs, choose `[2]` Stock-Defaults Edition (`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`)**, which restores CSM enabled and Above 4G disabled by default to prevent a black screen while keeping 100% of modded features (Chinese–English reference-and-annotation UI, turbo/undervolt, microcode cleanup, `ReBarDxe`, and menu unlocks).
> 3. **Prefer the 8 MB BIOS-Only Flash Script**: On Windows, strongly prefer running **`FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat`**, which overwrites only the 8 MB BIOS region and leaves stock IFD and Intel ME partitions untouched for maximum safety.
> 4. **Prevent Garbled Chinese BIOS Text**: When using the `_DEF` Stock-Defaults edition or with CSM enabled, **never enable `Above 4G Decoding` while `Video = Legacy`** (this causes Legacy VBE initialization to fail and fall back to 80×25 plain text mode, resulting in full-screen garbled characters). For modern UEFI GOP GPUs, flash the Sweet-Spot edition and clear CMOS, or change BIOS settings strictly in this order: **set `CSM → Video` to `UEFI` → save & reboot → disable `CSM` → enable `Above 4G` / `ReBAR`**. Legacy/non-GOP GPUs should keep Above 4G disabled under `_DEF`. If garbled text already occurred, power off and clear CMOS to recover.

---

## 🚀 Three-Step Flash & Quick Start

### Step 1: Flash Firmware
- **Windows Recommended (8 MB BIOS Region Only)**: Extract the entire `Koenao-X99-EV3-V1.23` folder to a **short ASCII-only path** (e.g., `D:\Koenao-X99-EV3-V1.23`), right-click **`FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat`** → **Run as administrator**. After selecting `[1]` or `[2]`, the script automatically backs up the current 8 MB BIOS region to **`BACKUP_BIOS_PRE_EV3_V123.BIN`** and flashes the firmware (press **`Y`** when FPT asks to continue).
- **Other Flashing Methods**: To flash the full 16 MB image, run **`FLASH_WINDOWS_EV3_V123_FULL.bat`** (backs up `BACKUP_PRE_EV3_V123.BIN` and flashes `EV3V123ZH.ROM`); under DOS, copy files to a FAT32 DOS bootable USB drive and run `X_EV3_V123.bat` (or `X_EV3_V123_NOBACKUP.bat` if you have already backed up).

### Step 2: Clear CMOS & Tune Undervolting / Multipliers as Needed
1. After flashing, power off and clear CMOS (or enter BIOS, press **`F3`** to load optimized defaults + **`F4`** to save and exit).
2. The overclocking master switch, pure UEFI, `大于 4G 地址解码` (`Above 4G Decoding`), and Package C2 limit are now active by default, starting safely at **`0 mV` default undervolt**.
3. To tune undervolting or multipliers, open **`Intel 平台设置 → 超频设置`** (`Intel Platform Setup → OverClocking Feature`) and adjust per the table below:

| BIOS Menu Path (`Intel 平台设置 → 超频设置`) | Recommended Value | Plain-English Description |
|---|---|---|
| `超频设置 → 超频功能总开关` (`OverClocking Feature`) | `启用` (`Enabled`, default) | Enables E5 v3 dynamic all-core turbo & Core/Ring undervolting |
| `处理器核心 (Core) → 核心最大超频倍频` (`Core Max OC Ratio`) | `0` (auto full turbo) or cap as needed | Unlocks max all-core turbo; cap manually to lower temps under sustained full load |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` (`Core Voltage Offset / Offset Prefix`) | `50` ~ `65` / `[-]` | Supports `5–110 mV` (`5 mV` steps); start testing from `-50 mV` |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` (`CLR Max OC Ratio`) | `28` / `29` (default `0` = Auto) | Stepping down 1–2 bins helps stability under heavy large-RAM loads |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` (`CLR Voltage Offset / Offset Prefix`) | `35` ~ `45` / `[-]` | Supports `5–110 mV` (`5 mV` steps); avoid undervolting cache too deeply |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` (`Uncore (SA) Voltage Offset`) | `0` ~ `30` / `[-]` | Supports `5–110 mV` (`5 mV` steps); probes `0x80000310` before applying |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` (`Package C State limit / C3 / C6 report`) | `C2 状态` (`C2 state`) / `禁用` / `禁用` (default) | Prevents Vdroop freezes during sudden light-to-heavy load transitions under deep undervolting |

> [!WARNING]
> **When adjusting voltage offsets, the `偏移符号` (`Offset Prefix`) below MUST be set to `[-]` (negative undervolt)! Entering `[+]` has no effect.**

> [!CAUTION]
> **⚡ v5.1 VRM & Power Delivery Safety Warning (Mandatory Read)**: `v5.1` keeps `PL1 / PL2` at **`Auto`** by default (**CPU factory fused TDP** `1.0x / 1.2x`) with **`PL1 Time Window (Tau)` defaulting to `1 s`**. **If you want higher clocks during single FPU / AVX2 stress tests, you must manually raise both the power limits (PL1 / PL2 wattage) and the duration window (`PL1 Tau`, e.g., `56 s`) in BIOS**, which significantly raises clocks, power draw, and heat. **On X99 motherboards with weak VRM cooling, no direct airflow, or aging MOSFETs, NEVER blindly extend PL1 Tau or disable SVID for prolonged stress tests — doing so risks burning out the VRM!** Air-cooled or older/budget boards should keep the default `1 s` window and `SVID = Enabled` (or manually cap PL1/PL2 lower).

### Step 3: Enable Windows 10/11 Microcode Safe Bypass & Resizable BAR
- If Windows 10/11 reloads `306F2` microcode via built-in `mcupdate_GenuineIntel.dll` and disables turbo unlock, right-click **`WIN10_11_MCUPDATE_TOGGLE.bat`** → Run as administrator and press **`Y`** to enable the safe bypass (run again to check status or press `R` for lossless restore; **never manually delete `System32\mcupdate_GenuineIntel.dll`**).
- **Enable Resizable BAR**: Confirm **`大于 4G 地址解码` (`Above 4G Decoding`) = `启用` (`Enabled`)** and **`CSM 兼容支持` (`CSM Support`) = `禁用` (`Disabled`)** in BIOS, then right-click **`ReBarState.exe`** in the kit folder → Run as administrator, enter **`32`**, press Enter, and reboot; check GPU-Z in Windows to confirm `Resizable BAR` shows `Enabled` (re-run `ReBarState.exe` after clearing CMOS; if using `_DEF` on a UEFI GOP GPU, first set `Video = UEFI`, save & reboot, disable `CSM` and enable `Above 4G`, then run `ReBarState.exe`).

---

## ❓ FAQ & Rollback

- **Q: Black screen on boot, cannot enter OS, or older GPU shows no display?**
  - The Sweet-Spot edition disables `CSM` and enables `Above 4G Decoding` by default; some older GPUs or non-UEFI-GOP display cards cannot initialize display output in pure UEFI mode.
  - Clear CMOS first or borrow a UEFI-capable GPU to enable `CSM 兼容支持` (`CSM Support`) in BIOS; or re-flash selecting **`[2]` Stock-Defaults Edition (`EV3V123ZH_DEF_8M.bin` / `EV3V123ZH_DEF.ROM`)**.
- **Q: Why is there no separate `Re-Size BAR` toggle below "Above 4G Decoding" in BIOS, and what if GPU-Z shows `Disabled`?**
  - **This is normal, not a missing ReBAR feature**: `ZX-99EV3 V1.23` stock menus and `$SPF` do not reserve a standalone `Re-Size BAR Support` item, so under `高级 → PCI 子系统设置` (`Advanced → PCI Subsystem Settings`), **`SR-IOV 支持` (`SR-IOV Support`) sits directly below `大于 4G 地址解码` (`Above 4G Decoding`)**.
  - To prevent the early `V1.23` board from hanging at POST `02`, `v5.3` continues the `v5.2` compatibility scheme, keeping the stock `PciBus` and injecting the **`ReBarDxe` driver**. As long as **`大于 4G 地址解码` = `启用`** (`Enabled`) and **`CSM 兼容支持` = `禁用`** (`Disabled`), right-click **`ReBarState.exe`** in the kit directory → Run as administrator, enter **`32`**, press Enter, and reboot for GPU-Z to report `Resizable BAR: Enabled` (re-run `ReBarState.exe` after clearing CMOS, or enter `0` to disable).
- **Q: How do I roll back to my pre-flash backup or the hardware-dumped base image?**
  - **Restore pre-flash backup**: Run `fptw64.exe -f BACKUP_BIOS_PRE_EV3_V123.BIN -bios` as Administrator in the kit directory to restore the 8 MB BIOS region (or `BACKUP_PRE_EV3_V123.BIN` if you used the `FULL` script).
  - **Restore hardware-dumped base image (`X99-TF / GHX99014`)**: Copy [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) to the same directory and run `fptw64.exe -f ZX-99EV3_V1.23.bin` (or flash using a CH341A / XGecu programmer).
  - **Restore stock Windows Intel microcode**: Run **`WIN10_11_MCUPDATE_TOGGLE.bat`** again as Administrator and press **`R`** for a lossless restore.

---

## 🔧 Technical Details, File Manifest & Checksums (Advanced Reference)

<details>
<summary>⚙️ Click to expand: Low-Level Architecture & Modding Technical Details</summary>

1. **Full Preservation of Base Hardware Stack & Branding**
   - Static inspection confirmed that the hardware-dumped base `ZX-99EV3_V1.23.bin` actually originates from an early **`HUANANZHI X99-TF` cross-flash firmware** (`$FID: GHX99014`, Build `2019-10-28`, Intel ME `9.1.37.1002`, SMBIOS `HUANANZHI / X99-TF`), rather than an official KOENAO `ZX-99EV3` base. This firmware preserves the base `0x000000..0x7FFFFF` (IFD + Intel ME), `FV_NVRAM` boundary layout, onboard SMBIOS/DMI (`DAF4BF89 @ 0xA724B0`), boot Logo (`7BB28B99`), and thermal/LAN/audio/USB/NVMe drivers intact.
   - Patched hardcoded header/footer bars in-place inside `AMITSE.efi` (`B1DA0ADF`), aligned `DataDirectory[2].Size`, and recalculated PE CheckSum (`0x00063357`), and injected `SnowModBrandDxe` (`5A90D301`, version `SnowMod-EV3-V123-v5.3`) to sync SMBIOS Type 0/1/2 Str 3/11 at `ReadyToBoot` (fully preserving base Type 2 manufacturer `HUANANZHI` and model `X99-TF`).
2. **Chinese–English Reference & Annotation Menus + SimSun 16px Bitmap Font**
   - Fully localized `AMITSE` (`B1DA0ADF`, 135 entries), `Setup` (`899407D7`, 538 left-pane / 117 help), and `Platform` (`ABBCE13D`, 4,308 left-pane / 858 help), keeping `[Original English Name]` references and `[本固件]` practical notes.
   - Built from scratch and embedded in `AMITSE` a **SimSun 16px 1bpp `SimpleFontPkg`** (`narrow=103`, `wide=798`, total `901` glyphs), independently verified across all firmware strings with **0 missing glyphs** and **0 machine-translation blacklist words**.
3. **Dynamic All-Core Turbo Unlock (`A134C001` v5 + 3-Site `PpmInitialize` Anti-Overwrite Patch)**
   - Injected an exact-matched `A134C001-0001-4C34-9A00-000000000001` v5 DXE driver (`@0xB67718`) targeting this board's `Platform` `IntelSetup` variable layout (total length **`0x17CB`** bytes: `OverClocking Feature @0x161E`, `PL1/PL2 @0x13B5/0x13BC`, `Core Max OC Ratio @0x1640`, `Core Voltage Offset @0x1644`/`Prefix @0x1646`, `CLR Max OC Ratio @0x167B`, `CLR Voltage Offset @0x167F`/`Prefix @0x1681`, `SA Voltage Offset @0x1684`/`Prefix @0x1686`, `CLR Min Ratio @0x17A7`).
   - Applied the 3-site anti-overwrite patch to stock `PpmInitialize` (`3FFCAE95 @0x8C3C18`) (skipping `1.0x/1.2x` overwrites to `MSR 0x610` and PCU CSR `0x0A0040E8/EC` when `MSR 0xCE[29]==1`, and skipping `0x0A0040EC[31]` locking at `ExitPmAuth` when `CAPID4[28]==0`), working alongside `A134C001` to lift BIOS/PPM power-limit overwrites.
4. **Precision Microcode Cleanup & Compatibility Preservation**
   - Removed Haswell-EP `0x000306F2 rev 0x3D` microcode from the `FV_BB` microcode region (`17088572 @ 0xE791F8`) and `FIT @ 0xD70000`, shifted the remaining 4 microcode entries forward in alignment while **completely preserving the trailing `MPDT` structure** (`0xE97210`) plus `0x000406F1 rev 0x0B00002E` (Broadwell-EP E5 v4), `0x000406F0`, `0x000306F0`, and `0x000306F1`; also confirmed `17088572 @ 0xA72888` inside `FV_MAIN` is an empty placeholder table (`0xFF` + `MPDT` only) and left it untouched.
5. **Stock `PciBus` Preserved + `ReBarDxe` Injected (`v5.2` Compatibility Scheme, Continued in `v5.3`)**
   - Diagnostics confirmed that the early `ZX-99EV3 V1.23` hardware base cannot boot with the `PciBus` transplanted from `X99-TF-V6.0` (causes an early POST `02` hang), so `v5.2` restores the stock `PciBus` (`3C1DE39F @ 0xB40A58`, `32,764 B`) and injects `ReBarDxe` (`A8EE1777`, `2,802 B`) into `FV_MAIN`;
   - `Above 4G Decoding` is enabled and `CSM Support` is disabled by default; paired with `ReBarState.exe` (`32`), Resizable BAR activates reliably in Windows.
6. **Hidden Overclocking & Power Management Menus Fully Unlocked (`v5.2` `IntelRCSetup` Parser Fix, Extended in `v5.3`)**
   - Unlocked hidden submenus: `OverClocking Feature` (`0x03F0`), `Page Policy` (`0x007D`), `Memory Training` (`0x007E`), and `XE Ratio Limit` (`0x0381`), fixing the `v5.1` bug where `Platform` FormPkg `0x163..0x168` was overwritten with `0xFF` and `0x007D`/`0x0381` expression stacks were broken (which caused the entire `IntelRCSetup` tab to disappear; now fully verified end-to-end with `ifrextractor`); stock already exposes `Memory Configuration → Memory Timings & Voltage Override` (`0x0081`), so no extra `EFI_IFR_REF` insertion or `$SPF` pointer shifting was needed.
   - `v5.3` unlocks 9 in-place `SuppressIf` constant conditions inside the `Platform` IFR (zero IFR length change, `$SPF` pointers remain valid): `XE Ratio Limit` 2–24 cores, `CPU - Advanced Power Management Tuning` (`PowerCTL_MSR` / `PP0_CURT_CFG_CTRL_MSR` and 4 more submenus; `Current Limitation (TDC)` accepts `2048` for unlimited ICC), `CPU C State Control` / `CPU T State Control`, `CPU C State` switch, `Enhanced Halt State (C1E)`, `CPU Thermal Management`, `CPU PM Tuning`, `Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim`, and `Uncore (SA Voltage)` / `SVID/FIVR`.
7. **Full 4-Store Default Synchronization (Including Shadow `Setup` Isolation & Explicit `0x5B` Sync)**
   - Synchronized `FV_NVRAM StdDefaults` (`FV[0]` + `FV[1]` mirror, precisely skipping the 6-byte shadow `Setup` so `IntelSetup` is zero-polluted, plus the active `FV[1] IntelSetup` tail node), `9221315B`, `FE612B72 ($SPF)`, and `Setup`/`Platform` IFR (including explicit `EFI_IFR_DEFAULT (0x5B)` for `CSM` / `Boot option filter` / `Storage` / `Video`):
     - Sweet-Spot Defaults Edition: `Above 4G Decoding = Enabled`, `CSM Support = Disabled`, `Boot option filter = UEFI only`, `Storage / Video / Other PCI OpROM = UEFI`, `ACPI Sleep State = Suspend Disabled`, `OverClocking Feature = Enabled`, `Overclocking Lock = Disable` (inverted logic raw=`1`), `CPU C State = Enable`, `Package C State limit = C2 state`, `CPU C3/C6 report = Disable`, `PCH DMI ASPM = Disabled`, `PCIe Root Port 1~8 L1 Substates = Disabled`, `MemTest = Disable`, `Command Timing = Auto`, and `Power Technology = Custom (raw=2)` (`v5.3`, synchronized across all four default stores: `Platform` IFR `OneOfOption Value=2 Default`, `FV[0]/FV[1] StdDefaults` plus the active `IntelSetup` tail node, `9221315B`, and `$SPF` `DefaultId=0`).
     - Stock-Defaults Edition (`EV3V123ZH_DEF_*`): Restores all 4 default stores to stock defaults (CSM enabled, Above 4G/ReBAR disabled, `Power Technology = Energy Efficient (raw=1)`, etc.; `FV[0..1]` `StdDefaults` match the base image) while keeping all modded features listed above intact.

</details>

<details>
<summary>📦 Click to expand: Directory File Manifest & MD5 / SHA-256 Checksums</summary>

```text
Koenao-X99-EV3-V1.23/
├─ EV3V123ZH_8M.bin                     # 8MB BIOS region image (preferred, preserves stock IFD/ME)
├─ EV3V123ZH_DEF_8M.bin                 # Stock-defaults 8MB BIOS region (legacy GPU compatibility)
├─ EV3V123ZH.ROM                        # 16MB full image (stock IFD/ME + modded BIOS region)
├─ EV3V123ZH_DEF.ROM                    # Stock-defaults 16MB full image (legacy GPU compatibility)
├─ FLASH_WINDOWS_EV3_V123_BIOS_ONLY.bat # Windows preferred: elevation + backup + 8MB BIOS-only flash
├─ FLASH_WINDOWS_EV3_V123_FULL.bat      # Windows fallback: elevation + backup + full 16MB flash
├─ X_EV3_V123.bat / X_EV3_V123_NOBACKUP.bat # DOS: full 16MB flash scripts
├─ WIN10_11_MCUPDATE_TOGGLE.bat            # Windows 10/11 Microsoft-signed microcode bypass script
├─ ReBarState.exe                       # ReBarDxe BAR size utility (run as Admin, enter 32)
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md                            # Chinese documentation
└─ bak/
   └─ ZX-99EV3_V1.23.bin                # Hardware-dumped 16MB base image (actually HUANANZHI X99-TF / GHX99014, 2019-10-28)
```

| File | Size | Description | MD5 | SHA-256 |
| :--- | :--- | :--- | :--- | :--- |
| [`bak/ZX-99EV3_V1.23.bin`](bak/ZX-99EV3_V1.23.bin) | `16,777,216` bytes (`16MB`) | Hardware-dumped 16MB base image (actually `HUANANZHI X99-TF` / `$FID: GHX99014`, `2019-10-28`, not KOENAO factory base) | `b394548826538050b18e185216d9962c` | `0339f4ff092b4fb4d90615061c5cf9bd69cc2261bc7bb0a62c2f346312c46e9c` |
| `EV3V123ZH.ROM` | `16,777,216` bytes (`16MB`) | Modded 16MB full image (`v5.3`, first 8MB IFD/ME byte-identical to stock) | `ad02838dc09b7efcf0b830d1f5574ee6` | `e2dbacc880a1bfeb7a2046dc5fc54a5286ebf52cce1d400f60ceafba931d471a` |
| `EV3V123ZH_DEF.ROM` | `16,777,216` bytes (`16MB`) | Stock-defaults 16MB full image (`v5.3`, first 8MB stock IFD/ME, keeps stock defaults, legacy GPU compatible) | `38a1b1fdbc697bedf1e491f10db11d47` | `650a50e7f8c96625472ef8b5a39646173ad86acb7781fbc815727c0eeecef669` |
| `EV3V123ZH_8M.bin` | `8,388,608` bytes (`8MB`) | Modded 8MB BIOS-only region (`v5.3`, `0x800000..0xFFFFFF`, recommended for Windows FPT `-bios`) | `fb10ffd105d681829f2c883385a4d397` | `477d1328895af2e8a00e3e7fddf07d08e408d9814b834d28a6ca2a1271fd6e89` |
| `EV3V123ZH_DEF_8M.bin` | `8,388,608` bytes (`8MB`) | Stock-defaults 8MB BIOS-only region (`v5.3`, keeps stock defaults, legacy/non-GOP GPU compatible) | `221f05c9bd7eb12f4b6e04afca5366a4` | `42d77db515464ccdbe12bbf1e64872ceb9eb9ec41d29f3a2f675fd98d2b6c34c` |

</details>
