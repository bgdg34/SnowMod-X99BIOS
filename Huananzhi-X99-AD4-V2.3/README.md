# 华南金牌 X99-AD4 V2.3（定制版 BIOS）

> **适用主板**：华南金牌 X99-AD4 V2.3（单路 LGA2011-3 DDR4，正统 C612 服务器南桥 `SPS 3.1.3.72`，16MB SPI 芯片，`$FID = X9AD4010`，`2023-11-21`，`NCT5532D`）｜**验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-AD4-V2.3/X99-AD4-V2.3-flash-kit.zip) ｜ [English Version](README_EN.md)

基于华南金牌官网 `X99-AD4 V2.3` 官方包 [`X99_AD4V2.32023-11-20.rar`](https://www.huananzhi.com/attach/Drive/X99-AD4Drive/X99_AD4V2.32023-11-20.rar)（`图形LOGO_X99_AD4 V2.3增加Resizable BAR_010_2023-11-21`，`$FID = X9AD4010`，SMBIOS `HUANANZHI / X99-AD4 / V2.3 / HNZ-202311212023`）深度定制，完整保留原厂前 8MB IFD/SPS (`3.1.3.72`)、原厂图形开机 Logo、硬件驱动与原厂板卡型号，并采用 `FV_MAIN` 零挪动原地 `PAD (0xF0)` 封装。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并原生支持 Resizable BAR 与 S3 休眠唤醒全状态恢复。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注（完整补齐 NCT5532D 智能风扇、串口重定向、TPM、硬盘安全与 AMITSE 快捷键说明）；内置 `SimSun 16px` 点阵字库（`927` 字形），全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 独立降压 + S3 休眠恢复 (`SnowMod v5.1`)**：免外挂 EFI 驱动，内置 `A134C001` v5.1 引擎（搭配 `PpmInitialize` 3 点防覆写补丁确保功耗墙与频段不被覆写锁定）以及 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动，直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，默认 `0 mV` 零风险起步；插 E5 v4 也可直插使用。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎（已反汇编实证读取 `Setup[0x48]` / `Setup[0x49]`），甜点版默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`（原厂已原生开放 `内存时序与电压手动调节`），默认调优 C-State（C2 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板批次与南桥（严禁跨刷）**：本固件**仅限华南金牌 X99-AD4 V2.3（DDR4，正统 C612 服务器南桥 `SPS 3.1.3.72`，`$FID = X9AD4010`，`2023-11-21`，16MB SPI Flash，`NCT5532D`）**；**严禁刷入 DDR3 版 `X99-AD3` / `X99-AD3 V3.0 (X9AD3010)`、8 系桌面拆机桥批次（B85/H81 ME 9.1.x）或其它华南 X99 型号！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`AD4V23ZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**。
>    * 选 **`[2]` 原版默认版**（`AD4V23ZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，只是默认保留原厂 CSM 开启，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\AD4V23\`），优先运行 **`FLASH_WINDOWS_AD4V23_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/SPS，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\AD4V23\`）。
2. 右键 **`FLASH_WINDOWS_AD4V23_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启）。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认版），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_AD4V23.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示时按 **`Y`**）并自动回读比对校验。
   * 如需整片 16MB 刷写可用 `FLASH_WINDOWS_AD4V23_FULL.bat`；DOS 环境可引导进 FreeDOS 运行 `X_AD4V23.bat`；编程器救砖请整片写入 `AD4V23ZH.ROM`（或 `AD4V23ZH_DEF.ROM`）并断电清 CMOS。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
2. 默认状态下负压为 **`0 mV`** 零风险起步。进入 **`Intel 平台设置 → 超频设置`** 按需调节：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（已默认） | 鸡血与调压总开关 |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或按需锁频 | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 运行前自动探测 `0x80000310`，若零售步进屏蔽则安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.1 有效降压范围为 `5–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路与验证

1. 进 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会进开机修复蓝屏循环）。
2. 本版已内置原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`，也可运行套件内的 `SNOWMOD_DIAG.bat` 生成一键体检报告打卡反馈。

---

## ❓ 常见问题与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`AD4V23ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_AD4V23.BIN -bios`。
* **退回原厂 16MB 底包**：将 [`bak/X9AD4010.bin`](bak/X9AD4010.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f X9AD4010.bin`（或编程器整片写入）。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于华南金牌官网 `X99-AD4 V2.3` 官方包 [`X99_AD4V2.32023-11-20.rar`](https://www.huananzhi.com/attach/Drive/X99-AD4Drive/X99_AD4V2.32023-11-20.rar)（`图形LOGO_X99_AD4 V2.3增加Resizable BAR_010_2023-11-21`，`$FID = X9AD4010`，SMBIOS `HUANANZHI / X99-AD4 / V2.3 / HNZ-202311212023`）深度定制（已完成全部 FV/FFS 校验和、LZMA 头与内部 4B 节对齐、`UEFIExtract` 0 告警、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs`、`FV_MAIN` 零挪动封装与原厂 IFD/SPS 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / SPS / SMBIOS / 零挪动封装）**
   * `AD4V23ZH.ROM` 与 `AD4V23ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel C612 `SPS 3.1.3.72`，`PCHSTRP0 = 0x41209783`）与 [`bak/X9AD4010.bin`](bak/X9AD4010.bin) 逐字节一致；
   * `FV[1]` (`FV_MAIN`) 严格采用**零挪动原地 `PAD (0xF0)` 封装**（全部未改动原厂 FFS 0 字节位移），完整保留所有外层 `0x13 DXE_DEPEX` 与 `GraphicsConsole`/`CsmVideo` `800×600` Mode 0；
   * `AMITSE.efi` 硬编码顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符、同步 `DataDirectory[2].Size` 并重算 PE CheckSum），保留原厂 `1200×900 8bpp` 图形开机 Splash Logo (`7BB28B99`)；
   * `SnowModBrandDxe` (`5A90D301`, `4,184 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-AD4V23-v5.1` / `12/15/2026`）、Type 1、Type 2 Version（`V2.3 / SnowMod-v5.1`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup`（154/154 帮助全覆盖）与 `Platform`（868/868 帮助全覆盖）三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 从零构建 **927 字形**（103 半角 + 824 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.1 + `A134S3Pei` S3 唤醒恢复 + `PpmInitialize` 3 点补丁**
   * 针对本板 `IntelSetup`（总长 **`0x17EC`** 字节：`OverClocking Feature = 0x163F`、`PL1/PL2 = 0x13D6/0x13DD`、`PL1 Tau = 0x13D9`、`Core Max OC Ratio = 0x1661`、`Core Voltage Offset/Prefix = 0x1665/0x1667`、`CLR Max OC Ratio = 0x169C`、`CLR Voltage Offset/Prefix = 0x16A0/0x16A2`、`Uncore (SA) = 0x16A5/0x16A7`、`SVID = 0x16AE/0x16AF`、`CLR Min Ratio = 0x17C8`）注入 `A134C001` v5.1 驱动（诊断变量 `Sm17ECA134D`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 在 `FV[2]` 拆分 `VTF` 前空闲 `PAD`（`@0xEB38B0`）注入 32 位 XIP PEI 驱动 `A134S3Pei`（`ImageBase = 0xFFEB3908`），实现 S3 休眠唤醒后全状态无感恢复；
   * 对 `PpmInitialize (3FFCAE95)`（`sigA`，`15,040 B`）应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`（保留外层 `108 B DXE_DEPEX`）。
4. **隐藏超频菜单解锁（原厂已开放内存时序）**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制；
   * 本板原厂 `Memory Timings & Voltage Override (0x0081)` 与 `$SPF` `CONTROL_INFO` 均已原生开放，无需插 15 字节 `EFI_IFR_REF` 或平移指针。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，严格锁定末尾 `MPDT`）**
   * 从 `FV[2]` `17088572` 中仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，将 `MPDT` 严格固定在原厂末尾 `ffs_end - 0x10`，同步更新 `FIT`（清零空槽并保留全部 `Type 0x02/0x07/0x08/0x0A` 非微码条目）。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 经 `capstone` 反汇编核验，本板原厂 `PciBus (3C1DE39F)` 已原生内置 PCIe ExtCap `0x15` 引擎，分别读取 `Setup[0x48]`（`Above 4G Decoding`）与 `Setup[0x49]`（`Re-Size BAR Support`）；
   * 四重默认存储已同步将 `Above 4G Decoding`、`Re-Size BAR Support` 设为 `Enabled` 并禁用 `CSM`（含显式 `EFI_IFR_DEFAULT 0x5B` 与 `Storage/Video/Other PCI OpROM = UEFI`），清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `ReBAR/CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled` (`0x0048=1`)、`Re-Size BAR Support = Enabled` (`0x0049=1`)、`CSM Support = Disabled` (`0x0075=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x007B/0x007C/0x007D=1`)、`ACPI Sleep State = S3 (Suspend to RAM)` (`0x002A=2`，原厂即启用)、`OverClocking Feature = Enabled` (`0x163F=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13FD=1`）、`Package C State limit = C2` (`0x006C=1`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`IA/CLR/SA Offset Prefix = [-]`；
   * **`AD4V23ZH_DEF_8M.bin` / `AD4V23ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-AD4-V2.3/
├─ AD4V23ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/SPS）
├─ AD4V23ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ AD4V23ZH.ROM                          # 16MB 完整镜像（原厂 IFD/SPS + 魔改 BIOS 区）
├─ AD4V23ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_AD4V23_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_AD4V23_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_AD4V23.bat / X_AD4V23_NOBACKUP.bat  # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # 中英文说明文档
└─ bak/
   └─ X9AD4010.bin                       # 原厂 16MB 底包（$FID = X9AD4010，2023-11-21）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`AD4V23ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `c9c6f06c538a6aa2d4fe9c706fd5ab10` | `3dabbe9efe71b5e680dbe82ca5cc3ef37d8b08087d185feb195d6e4696472761` |
| **`AD4V23ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `561fa0c6bb922f04275bf500f1765134` | `d1764f98be9b98bf5dbaec29eabdf23c17369e2db1f8a9d55d35d4bdd96fdb15` |
| **`AD4V23ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/SPS 与原厂逐字节一致） | `541034107985aa056c1f245c2c3962fa` | `c42c942dc8bbf7cb7bb06df59c9ae2573481e214d7d1a59bed2342dddc37f262` |
| **`AD4V23ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/SPS，保持原厂默认设置，老显卡兼容） | `ae9ea3bb545df70d687b855cfdd33ba3` | `7c820de9a07d71a3d06897ad07024c26a89c2ac801f24d8dafb920783e12d167` |
| [`bak/X9AD4010.bin`](bak/X9AD4010.bin) | `16,777,216` | 原厂 16MB 底包（`X9AD4010`，2023-11-21） | `0994b4510fd2fe89638b9dc70e7eae6f` | `2ab9bcb2198d1e2fd740f841491388bebd38b02b343cd85977579f768d23967f` |

</details>
