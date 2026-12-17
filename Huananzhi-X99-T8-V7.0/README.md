# 华南金牌 HUANANZHI X99-T8 V7.0 单路（定制版 BIOS）

> **适用主板**：华南金牌 HUANANZHI X99-T8 V7.0 单路（LGA2011-3 DDR3，非 C612 8 系芯片组 `ME 9.1.40.1000` 家族 / `PCHSTRP0=0x0020D483`，Super I/O `NCT6796D`，`$FID = HN368206`，`2026-09-11`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/T8V70/Huananzhi-X99-T8-V7.0-flash-kit.zip) ｜ [English](README_EN.md)
> **本包提供 4 个版本（Windows / DOS 刷写脚本内 `[1/2/3/4]` 四选一）**：`[1]` 双语甜点版 `T8V70ZH_8M.bin` / `T8V70ZH.ROM` ｜ `[2]` 双语原版默认版 `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` ｜ `[3]` 纯英文甜点版 `T8V70EN_8M.bin` / `T8V70EN.ROM` ｜ `[4]` 纯英文原版默认版 `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`

基于开源仓库 `AbdullaevTeymur/x99-t8-v70bios` 的原厂底包 [`bak/T8V70stock.rom`](bak/T8V70stock.rom)（`$FID = HN368206`，`2026-09-11`，GitHub Issue #42 征集）深度定制，完整保留原厂前 8MB IFD/ME（`ME 9.1.40.1000` 家族）、原厂 SMBIOS/DMI 硬件标识与 Super I/O (`NCT6796D`) 支持；提供**中英对照与批注菜单**（`T8V70ZH*`）与**纯英文界面伴随版**（`T8V70EN*`，直接响应 Issue #42 纯英文诉求）、`A134C001` v5.1 单路全动态鸡血、IA/CLR/SA 三路负压、功耗墙解耦、S3 唤醒保活与原厂原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **中英对照与批注菜单 + 纯英文界面伴随版（Issue #42 专属）**：`T8V70ZH*` 基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入 `SimSun 16px` 点阵字库（**`912` 字形**），**0 缺字**、无空白点阵、术语黑名单 **0 命中**。`T8V70EN*` 保留原厂纯英文界面与字库，同样完整内置 `A134C001` v5.1、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步与 `SnowMod-T8V70-v5.1` 品牌印记。
- **单路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.1 主引擎（`IntelSetup = 0x17A4`，诊断变量 `HnT8v70A134Dig`），支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；**本板为单路主板**，不含任何 `*MpAll` 双路同步驱动。插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：原厂底包已内置原生 ReBAR `PciBus`，**保持原样未动、无需移植**；`Setup` 同时提供 **`Above 4G Decoding @ Setup[0x0037]`** 与 **`Re-Size BAR Support @ Setup[0x0038]`** 两个独立开关，甜点版默认同时开启并禁用 **`CSM Support @ Setup[0x0063]`**，**不需要运行 `ReBarState.exe`**。
- **隐藏菜单解锁 + S3 / 节能调优 + 4 重默认同步**：解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）与 `0x0381`（`XE Ratio Limit`），原厂已开放 **`Form 0x0081`**（`Memory Timings & Voltage Override`）；甜点版默认将 `ACPI Sleep State` 由原厂禁用改为 `S3`（`Setup[0x002A]: 0 → 2`，`_DEF` 保持原厂 `0`），`Storage / Video / Other PCI devices` 统一设为 `UEFI`（其中 `Other PCI devices @ Setup[0x006B]: 2 → 1`），并调优 C-State（`Package C State limit = C2 state`、关闭 `CPU C3/C6 report`）、禁用 `PCH DMI ASPM` / `PCIe RP L1 Substates` / `MemTest`；同时清理底包遗留脏 NVAR（`FV[0]` + 擦空 `FV[1]`）并完成 **4 重默认存储同步**。
- **Win10/11 微码安全旁路**：配套 `WIN10_11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件原位占位替代，避免直接删文件引发的开机修复循环。原厂底包已无 `0x306F2`，本固件保留 `0x306F1 (rev=0x80000013)`、`0x406F0 (rev=0x14)` 与 `0x406F1 (rev=0x0B00002E)` 并同步 `FIT`；**Win10/11 下使用 E5 v3 鸡血仍需运行该脚本旁路系统自带微码**。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板版本与内存类型（DDR3 单路，严禁跨刷）**：本固件**仅限华南金牌 HUANANZHI X99-T8 V7.0 单路（LGA2011-3 DDR3，非 C612 8 系芯片组 `ME 9.1.40.1000` 家族 / `PCHSTRP0=0x0020D483`，`NCT6796D`，`$FID = HN368206`，`2026-09-11`，16MB SPI Flash）**；**严禁与华南 `X99-T8 V2.0`（`G3X99916`）、`X99-T8 V6.0`（`HN368001`）、`X99-TF` 或双路 `X99-T8D` 混刷，跨刷必砖！** 本版本容器、PE 校验和、ReBAR 开关、IFR 表单与字库覆盖检查均已通过，但**暂未实机测试**，首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本会让你 `[1/2/3/4]` 四选一）**：
>    * 选 **`[1]` 双语甜点版**（`T8V70ZH_8M.bin` / `T8V70ZH.ROM`）：中英对照与批注中文界面；显卡支持纯 UEFI/GOP 且系统为 GPT 分区时选这个，**开箱即开原生 ReBAR**（默认开启 `Above 4G Decoding` 与 `Re-Size BAR Support`、关闭 `CSM`、开启 `S3`）。
>    * 选 **`[2]` 双语原版默认版**（`T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM`）：中英对照中文界面；**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，默认保留原厂 CSM 开启、原厂睡眠设置（`ACPI Sleep State` 保持原厂 `0`）与默认设置，**保证先安全亮机不黑屏**。
>    * 选 **`[3]` 纯英文甜点版**（`T8V70EN_8M.bin` / `T8V70EN.ROM`）：**纯英文界面与原厂英文点阵字库**（响应 Issue #42），功能与默认配置同 `[1]`（默认关闭 `CSM`、开启 `Above 4G Decoding` + `Re-Size BAR Support` 与 `S3`），同样完整内置 `A134C001` v5.1、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步与 `SnowMod-T8V70-v5.1` 品牌印记。
>    * 选 **`[4]` 纯英文原版默认版**（`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`）：纯英文界面，功能与默认配置同 `[2]`（保持原厂 CSM 开启、`Above 4G`/`ReBAR` 关闭与原厂睡眠设置），老显卡 / 无 GOP 显卡的纯英文用户首选。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\T8V70\`），优先运行 **`FLASH_WINDOWS_T8V70_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码（`_DEF`/CSM 场景必读）**：使用 `_DEF` 原版默认版（`T8V70ZH_DEF*` / `T8V70EN_DEF*`）或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码 (Above 4G Decoding)`**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码；中文界面依赖 `SimSun 16px` 点阵字库，乱码更明显）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM` 禁用 / `视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G Decoding` / `Re-Size BAR Support`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows / DOS，`[1/2/3/4]` 四选一）

**脚本版本选择对照表**：

| 选项 | 中英双语（`ZH`） | 纯英文（`EN`） | 默认配置 |
|---|---|---|---|
| `[1]` | `T8V70ZH_8M.bin` / `T8V70ZH.ROM` | — | 甜点版：`CSM` 关闭、`Above 4G Decoding` + `Re-Size BAR Support` 开启、`S3` 开启、C2/ASPM/MemTest 调优 |
| `[2]` | `T8V70ZH_DEF_8M.bin` / `T8V70ZH_DEF.ROM` | — | 原厂默认：`CSM` 开启、`Above 4G`/`ReBAR` 关闭、原厂睡眠设置，老显卡安全 |
| `[3]` | — | `T8V70EN_8M.bin` / `T8V70EN.ROM` | 纯英文界面 + 甜点版默认配置 |
| `[4]` | — | `T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM` | 纯英文界面 + 原厂默认配置 |

1. 将解压后的目录放到**纯英文短路径**下（例如 `C:\T8V70\`）。
2. 右键 **`FLASH_WINDOWS_T8V70_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启；脚本会只读体检当前硬件与引导模式，并按丝印提示核对 `$FID = HN368206`。若检测到当前系统为 Legacy/MBR，脚本会警告推荐 `_DEF` 版本，误选关闭 CSM 的版本还需二次确认）。
3. 输入 **`1` / `2` / `3` / `4`** 选择版本，核对主板信息后输入 **`Y`**；脚本会先自动备份原 8MB BIOS 为 `BACKUP_BIOS_PRE_T8V70.BIN`（校验 `8,388,608` 字节，并另存 `BACKUP_INITIAL_BIOS_8M.BIN`），再写入固件（FPT 提示确认时按 **`Y`**）并自动回读 SHA-256 比对校验。

> **备用方式**：完整 16MB 刷写可运行 **`FLASH_WINDOWS_T8V70_FULL.bat`**（同样内置 `[1/2/3/4]` 选择，备份为 `BACKUP_PRE_T8V70.BIN`）；DOS/FreeDOS 下运行 **`X_T8V70.bat`**（备份 `BACKUP.BIN`，内置 `[1/2/3/4]` 选择）或无备份脚本 **`X_T8V70_NOBACKUP.bat`**（仅已有完整 16MB 备份时使用）；编程器救砖请整片写入 `T8V70ZH.ROM` / `T8V70ZH_DEF.ROM` / `T8V70EN.ROM` / `T8V70EN_DEF.ROM` 并断电清 CMOS。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 本板为单路平台，在 BIOS 内设置一次即对当前 CPU 生效。进入 **`Intel 平台设置 → 超频设置`** 按需微调：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点版已默认） | 鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / CPU C3 报告 / CPU C6 报告` | `C2 状态` / `禁用` / `禁用`（甜点版已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |
| `功耗限制 → 长时/短时功耗限制` | `0`（Auto）或手动设值 | `0` 按 CPU 出厂熔丝 TDP 运行；手设上限 `300W / 350W` 且 `PL2 ≥ PL1` |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件甜点版已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.1 有效降压范围为 `5–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：Win10/11 微码开关与验证（仅 E5 v3 鸡血需要）

1. 进 Windows 后右键以管理员身份运行 **`WIN10_11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win10/11 会进开机修复蓝屏循环）。本固件底包已无 `0x306F2`，但 **Win10/11 自带微码仍会阻止 E5 v3 全核鸡血，必须用此脚本旁路**。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版使用原厂原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 双语原版默认版（`T8V70ZH_DEF_8M.bin`）** 或 **`[4]` 纯英文原版默认版（`T8V70EN_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`（`CSM Support`）。

**Q：只要纯英文界面怎么办？中文版能切回英文吗？**  
A：本套件已直接内置纯英文界面伴随版：甜点版选 **`[3]`（`T8V70EN_8M.bin` / `T8V70EN.ROM`）**，原厂默认版选 **`[4]`（`T8V70EN_DEF_8M.bin` / `T8V70EN_DEF.ROM`）**。`T8V70EN*` 保留原厂纯英文界面与字库，同时 100% 保留 `A134C001` v5.1、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步与 `SnowMod-T8V70-v5.1` 品牌印记。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码`（`Above 4G Decoding @ Setup[0x0037]`）与 `Resizable BAR 支持`（`Re-Size BAR Support @ Setup[0x0038]`）是否均为启用、`CSM 兼容支持`（`CSM Support @ Setup[0x0063]`）是否为禁用（本版为原厂原生 ReBAR，无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前 8MB 备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_T8V70.BIN -bios`（如使用 `FLASH_WINDOWS_T8V70_FULL.bat` 备份，对应命令为 `fptw64.exe -f BACKUP_PRE_T8V70.BIN`）。
* **退回原厂 16MB 底包**：将 [`bak/T8V70stock.rom`](bak/T8V70stock.rom) 复制到当前目录后管理员终端执行 `fptw64.exe -f T8V70stock.rom`（或编程器整片写入）。
* **恢复 Win10/11 原版微码**：运行 **`WIN10_11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于开源仓库 `AbdullaevTeymur/x99-t8-v70bios` 的原厂底包 `bak/T8V70stock.rom`（`$FID = HN368206`，`2026-09-11`，GitHub Issue #42 征集）深度定制（已完成容器校验、SimpleFont 零缺字校验、术语黑名单校验、DXE 审计与整包检验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * 完整保留原厂前 8MB IFD 与 `ME 9.1.40.1000` 家族（非 C612 8 系芯片组，`PCHSTRP0=0x0020D483`）、原厂 SMBIOS/DMI 硬件标识与 Super I/O `NCT6796D` 支持；
   * `AMITSE.efi` 顶底栏与开机提示更新为 `SnowMod-X99BIOS`（`T8V70-v5.1`）；
   * 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`），品牌标签 `SnowMod-T8V70-v5.1`，在 `ReadyToBoot` 更新 SMBIOS Type 0/1/2 显示版本与 Type 11 OEM 串，**完整保留原厂 Type 2 主板厂商与型号**。
2. **中英对照与批注菜单 + `SimSun 16px` 点阵字库 + 纯英文伴随版**
   * `T8V70ZH*`：汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与防乱码警示；嵌入 **`912` 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，验证结果：`missing_glyphs=0`、无空白点阵、术语黑名单命中 `0`；
   * `T8V70EN*`：在汉化前从同一份魔改结构镜像导出，保留原厂纯英文界面与原生字库，同样包含下述全部驱动/ReBAR/菜单解锁/默认同步/品牌改动（无中文点阵字库）。
3. **单路 v5.1 驱动栈（`A134C001` v5.1 + `PpmInitialize` 补丁 + `A134S3Pei`）**
   * 内置 `A134C001` v5.1（GUID `A134C001-0001-4C34-9A00-000000000001`，`11,866 B`，适配本板 `IntelSetup = 0x17A4`，诊断变量 `HnT8v70A134Dig`，`0x13` 小端 `DXE_DEPEX`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；本板为单路，**无 `*MpAll` 双路同步驱动**；
   * 对 `PpmInitialize`（`sigB`）应用 3 点防覆写补丁并更新 PE `CheckSum`；
   * 注入 32 位 XIP PEI 驱动 `A134S3Pei`（写入 `@0x6AFBC0`，`base=0xFFEAFC18`），实现 S3 唤醒全状态恢复；
   * 插 E5 v4 时自动跳过倍频解锁并保留调压。
4. **原厂原生 `PciBus` Resizable BAR（零改动、免 `ReBarState.exe`）**
   * 原厂底包 `PciBus` 已内置原生 ReBAR，本固件**保持原厂 `PciBus` 逐字节未动**（无需移植、无 `ReBarDxe` / `ReBarState.exe`）；
   * `Setup` 同时提供 **`Above 4G Decoding @ Setup[0x0037]`** 与 **`Re-Size BAR Support @ Setup[0x0038]`**，甜点版默认同时启用并禁用 **`CSM Support @ Setup[0x0063]`**。
5. **隐藏菜单解锁、默认调优、脏 NVAR 清理与 4 重默认同步**
   * 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`；原厂已开放 **`Form 0x0081`**（`Memory Timings & Voltage Override`，无需插入 `0x0081` 或平移 `$SPF` 偏移）；
   * 甜点版默认：`ACPI Sleep State = S3`（`Setup[0x002A]: 0 → 2`，`_DEF` 保持原厂 `0`）、`Above 4G Decoding = Enabled`（`Setup[0x0037]: 0 → 1`）、`Re-Size BAR Support = Enabled`（`Setup[0x0038]: 0 → 1`）、`CSM Support = Disabled`（`Setup[0x0063]: 1 → 0`）、`Storage / Video / Other PCI devices = UEFI`（`Setup[0x0069]/[0x006A]/[0x006B]: 2 → 1`）、`OverClocking Feature = Enabled`（`Platform[0x15F8]`）、`Overclocking Lock = Disable`（`Platform[0x13B6]`）、`CPU C State = Enable`、`Package C State limit = C2 state`、`CPU C3/C6 report = Disable`、`PCH DMI ASPM = Disabled`、`L1 Substates = Disabled`（`Platform[0x0281..0x0288]`）、`MemTest = Disable`、`Command Timing = Auto`、`Bi-directional PROCHOT# = Bidirectional`、`Offset Prefix = "-"`；
   * 清理底包遗留脏 NVAR：清空 `FV[0]` 多余旧 NVAR（`0x01B81..0x3FFF0`）并将备份卷 `FV[1]`（`0x40000..0x80000`）整段擦空为 `0xFF`，只保留干净的 `StdDefaults` 激活节点；
   * 同步 **4 重默认存储**：`Setup/Platform` IFR 默认值、`9221315B` `StdDefaults` 模板、`FE612B72 ($SPF)` 默认值表与 `FV_NVRAM`（`FV[0]`）全部对齐；
   * **`T8V70*_DEF`** 保留全部魔改功能与界面/字库，仅将 4 重默认存储恢复为原厂默认设置（保持原厂 CSM 开启、`Above 4G`/`ReBAR` 关闭、`ACPI Sleep State = 0` 等）。
6. **精准微码基线（原厂已无 `0x306F2`，保留 E5 v4，同步 `FIT`，锁定 `MPDT`）**
   * 原厂底包已无 `0x306F2`（`removed=0`），本固件原样保留 `0x306F1 (rev=0x80000013)`、`0x406F0 (rev=0x14)` 与 `0x406F1 (rev=0x0B00002E)`；
   * 同步 `FIT` 中 `Type 0x01` 微码条目（共 3 条）并保持末尾 `MPDT` 锁定；
   * 因 Win10/11 系统自带微码仍会限制 Haswell-EP 全核睿频，E5 v3 鸡血需配合 `WIN10_11_MCUPDATE_TOGGLE.bat` 旁路系统微码；E5 v4 可直插使用。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-T8-V7.0/
├─ T8V70ZH_8M.bin                     # [1] 8MB BIOS 区镜像（双语甜点版首选，不动原厂 IFD/ME）
├─ T8V70ZH_DEF_8M.bin                 # [2] 原版默认版 8MB BIOS 区镜像（双语，保持原厂默认，老显卡兼容）
├─ T8V70ZH.ROM                        # [1] 16MB 完整镜像（原厂前 8MB IFD/ME + 双语甜点版 BIOS 区）
├─ T8V70ZH_DEF.ROM                    # [2] 原版默认版 16MB 完整镜像（双语，保持原厂默认）
├─ T8V70EN_8M.bin                     # [3] 8MB BIOS 区镜像（纯英文甜点版，响应 Issue #42）
├─ T8V70EN_DEF_8M.bin                 # [4] 原版默认版 8MB BIOS 区镜像（纯英文，保持原厂默认）
├─ T8V70EN.ROM                        # [3] 16MB 完整镜像（纯英文甜点版）
├─ T8V70EN_DEF.ROM                    # [4] 原版默认版 16MB 完整镜像（纯英文，保持原厂默认）
├─ FLASH_WINDOWS_T8V70_BIOS_ONLY.bat  # Windows 首选：提权 + 备份 BACKUP_BIOS_PRE_T8V70.BIN + 仅刷 8MB BIOS 区 + 回读校验（[1/2/3/4]）
├─ FLASH_WINDOWS_T8V70_FULL.bat       # Windows 备用：提权 + 备份 + 16MB 整片刷写（[1/2/3/4]）
├─ X_T8V70.bat / X_T8V70_NOBACKUP.bat # DOS：16MB 整片刷写脚本（[1/2/3/4]）
├─ WIN10_11_MCUPDATE_TOGGLE.bat          # Windows 10/11 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md           # 中英文说明文档
└─ bak/
   └─ T8V70stock.rom                  # 原厂 16MB 底包（$FID = HN368206，2026-09-11）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`T8V70ZH_8M.bin`** | `8,388,608` | `[1]` 魔改 8MB 纯 BIOS 区（中英双语甜点版，Windows `-bios` 首选） | `6DE0B7DA8F1DDEA739755E16CB3E9506` | `C11810578C978CBAB3D41D796F368D9505A7711CB81FC48F5248C76A92781BCE` |
| **`T8V70ZH_DEF_8M.bin`** | `8,388,608` | `[2]` 原版默认版 8MB 纯 BIOS 区（中英双语，保持原厂默认设置，老显卡/无 GOP 兼容） | `CCD4D273C1F628F419761DBC8C636FB3` | `2FD3ADA4D3D5F0F5A20BA8A215C13FD24413103156D4433D0331553B2B2E7442` |
| **`T8V70ZH.ROM`** | `16,777,216` | `[1]` 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致，中英双语甜点版） | `429964BCDF39A9AB244E29952D917168` | `77002FCF911AD5A0859DDADB4D8B08A83B5E62C6F93DA89E138A1B8AA728F093` |
| **`T8V70ZH_DEF.ROM`** | `16,777,216` | `[2]` 原版默认版 16MB 完整镜像（中英双语，保持原厂默认设置） | `EFEB0437B463B58C4063E973E97DF0C3` | `B2C3BDB720B638388E3636A83401EA08A9C48142905913C5DE6984E0772E9007` |
| **`T8V70EN_8M.bin`** | `8,388,608` | `[3]` 魔改 8MB 纯 BIOS 区（纯英文甜点版，保留原厂英文界面与字库） | `21A131BD263F708332A448A730522AFA` | `C6C8588A19033604828604111D64C069724D837ECAF9A829C7F2274908FCA475` |
| **`T8V70EN_DEF_8M.bin`** | `8,388,608` | `[4]` 原版默认版 8MB 纯 BIOS 区（纯英文，保持原厂默认设置，老显卡/无 GOP 兼容） | `0EC25F4ECFAEDDABAA6D4DB5E1F6A520` | `7E0D4D8792E16A7E773DB2109F9F87709988CB4EC14DEC2CCA7C074F2DAA67EE` |
| **`T8V70EN.ROM`** | `16,777,216` | `[3]` 魔改 16MB 完整镜像（前 8MB 原厂 IFD/ME，纯英文甜点版） | `83B24E02F03B3A4F6AD6F6229115F43F` | `CB6FA47801E89A80BFD14AEFA12F2081B066514C7E384CBF51109DDB9924BB10` |
| **`T8V70EN_DEF.ROM`** | `16,777,216` | `[4]` 原版默认版 16MB 完整镜像（纯英文，保持原厂默认设置） | `F3E7575A1C1D86FB28B94C8E319C2CAC` | `6B041D17878A3562AD36600119BE22378A480C6A6975B2A39CA241708F460819` |
| [`bak/T8V70stock.rom`](bak/T8V70stock.rom) | `16,777,216` | 原厂 16MB 底包（`$FID = HN368206`，`2026-09-11`） | `CFB932D4A8A22BA523F7131CDEEEBBE9` | `2237282BAE93DE80408223B8E5D7F100488F242F22B47C9F2FF7C57380E4CE84` |

</details>
