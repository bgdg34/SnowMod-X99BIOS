# 精粤 JGINYUE X99M-PLUS D3 V5.1（定制版 BIOS）

> **适用主板**：精粤 JGINYUE X99M-PLUS D3 V5.1（单路 LGA2011-3 DDR3，非 C612 8 系桌面拆机桥 Intel ME `9.1.30.1008`，16MB SPI 芯片，`$FID = X9MP2014`，`2024-01-17`，`NCT5532D`；本板原厂无 S3 睡眠模块，不开启 S3 休眠）｜**验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/JYMPD3V5/Jingyue-X99M-PLUS-D3-V5.1-flash-kit.zip) ｜ [English Version](README_EN.md)

基于 GitHub Discussion #54 上传包 `X99M-PLUS.D3.V5.1.zip`（原厂文件 `JGINYUE_X99M原版.bin`，已归档为 [`bak/X9MP2014_D3.bin`](bak/X9MP2014_D3.bin)，`$FID = X9MP2014`，SMBIOS `JGINYUE / X99M-PLUS D3 / V5.3 / MB-202401172024`）深度定制，完整保留原厂前 8MB IFD/ME（Intel ME `9.1.30.1008`）、原厂图形开机 Logo、硬件驱动与原厂板卡型号，并采用 `FV_MAIN` 零挪动原地 `PAD (0xF0)` 封装。追求**免外挂工具、开箱即用**：刷入后即可在 BIOS 的中英对照与批注菜单中直接调节 IA/CLR/SA 三路独立负压与全核鸡血，并原生支持 Resizable BAR；本板原厂无 S3 睡眠模块，`ACPI Sleep State` 保持原厂禁用、不开启 S3 休眠。

---

## ✨ 刷完能带来什么？

* **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注（完整补齐 NCT5532D 智能风扇、串口重定向、TPM、硬盘安全与 AMITSE 快捷键说明）；内置 `SimSun 16px` 点阵字库（`921` 字形），全固件 0 缺字。
* **E5 v3 全核鸡血 + IA/CLR/SA 三路独立降压 (`SnowMod v5.1`)**：免外挂 EFI 驱动，内置 `A134C001` v5.1 引擎（搭配 `PpmInitialize` 3 点防覆写补丁确保功耗墙与频段不被覆写锁定），直接在 BIOS 中调节核心（IA）、缓存（CLR）、非核心/系统代理（SA）负压（`5–110 mV`）与功耗墙/倍频，默认 `0 mV` 零风险起步；插 E5 v4 也可直插使用；本板原厂无 S3 睡眠模块，`ACPI Sleep State` 保持禁用、不开启 S3 休眠唤醒。
* **原厂原生 ReBAR 开箱即用（免工具）**：保留原厂原生 `PciBus` ReBAR 引擎（已反汇编实证读取 `Setup[0x47]` / `Setup[0x48]`），甜点版默认开启 `大于 4G 地址解码` 与 `Resizable BAR 支持` 并关闭 `CSM`，清 CMOS 后直接生效，**不需要再运行 `ReBarState.exe`**。
* **解锁隐藏菜单 + 开箱稳定性优化**：解锁 `超频设置`、`页面策略`、`内存训练`、`XE 倍频限制`，默认调优 C-State（C2 封装限制、关闭 C3/C6）、关闭 PCIe ASPM/L1 节能与 MemTest 快速开机，降低降压待机冻屏及掉卡风险。
* **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本，完美适配 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板批次与南桥（严禁跨刷）**：本固件**仅限精粤 JGINYUE X99M-PLUS D3 V5.1 / V5.3（DDR3，非 C612 8 系桌面拆机桥 Intel ME `9.1.30.1008`，`$FID = X9MP2014`，`2024-01-17`，16MB SPI Flash，`NCT5532D`）**；`$FID = X9MP2014` 与 DDR4 版 `X99M-PLUS D4 V5.X` 共用，**严禁刷入 DDR4 版 `X99M-PLUS D4 V5.X`、其它 `X99M-PLUS D4`、早期 `X99M-PLUS D3 V4.x`（`X9MP2004` / `X9MP2009`）或 C612 版 `X99M-PLUS V1.0`（`X9MPS002`）！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`JYMPD3V5ZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**。
>    * 选 **`[2]` 原版默认版**（`JYMPD3V5ZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，只是默认保留原厂 CSM 开启，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\JYMPD3V5\`），优先运行 **`FLASH_WINDOWS_JYMPD3V5_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\JYMPD3V5\`）。
2. 右键 **`FLASH_WINDOWS_JYMPD3V5_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启）。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认版），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_JYMPD3V5.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示时按 **`Y`**）并自动回读比对校验。
   * 如需整片 16MB 刷写可用 `FLASH_WINDOWS_JYMPD3V5_FULL.bat`；DOS 环境可引导进 FreeDOS 运行 `X_JYMPD3V5.bat`；编程器救砖请整片写入 `JYMPD3V5ZH.ROM`（或 `JYMPD3V5ZH_DEF.ROM`）并断电清 CMOS。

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
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`JYMPD3V5ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_JYMPD3V5.BIN -bios`。
* **退回原厂 16MB 底包**：将 [`bak/X9MP2014_D3.bin`](bak/X9MP2014_D3.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f X9MP2014_D3.bin`（或编程器整片写入）。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于 GitHub Discussion #54 上传包 `X99M-PLUS.D3.V5.1.zip`（`JGINYUE_X99M原版.bin`，`$FID = X9MP2014`，SMBIOS `JGINYUE / X99M-PLUS D3 / V5.3 / MB-202401172024`）深度定制（已完成全部 FV/FFS 校验和、LZMA 头与内部 4B 节对齐、`UEFIExtract` 0 告警、SimSun 16px 零缺字点阵、四重默认存储同步、`audit-ffs`、`FV_MAIN` 零挪动封装与原厂 IFD/ME 逐字节一致性校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS / 零挪动封装）**
   * `JYMPD3V5ZH.ROM` 与 `JYMPD3V5ZH_DEF.ROM` 前 8MB（`0x00000000–0x007FFFFF`，IFD + Intel ME `9.1.30.1008`）与 [`bak/X9MP2014_D3.bin`](bak/X9MP2014_D3.bin) 逐字节一致；
   * `FV[1]` (`FV_MAIN`) 严格采用**零挪动原地 `PAD (0xF0)` 封装**（全部未改动原厂 FFS 0 字节位移），完整保留所有外层 `0x13 DXE_DEPEX` 与显示模式配置；
   * `AMITSE.efi` 硬编码顶底栏更新为 `SnowMod-X99BIOS`（保留 `%04x` / `%x.%02x.%04x` 格式符、同步 `DataDirectory[2].Size` 并重算 PE CheckSum），保留原厂图形开机 Splash Logo；
   * `SnowModBrandDxe` (`5A90D301`, `4,096 B`) 在 `ReadyToBoot` 更新 Type 0（`SnowMod-JYMPD3V5-v5.1` / `12/15/2026`）、Type 1、Type 2 Version（`V5.1 / SnowMod-v5.1`）与首条 Type 11 OEM 串，**完整保留 Type 2 原厂主板厂商与型号（`JGINYUE / X99M-PLUS D3 / V5.3`）**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，保留 `x-UEFI-AMI` 语言包逐字节原样，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与 `[Above 4G Decoding]` 防乱码警示；
   * 构建 **921 字形**（`103` 半角 + `818` 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库，经 `x99_bios_localize.py verify` 验证 **0 缺字、0 空白点阵、0 术语黑名单命中、格式符 100% 一致**。
3. **`A134C001` v5.1 + `PpmInitialize` 3 点补丁（本板不开启 S3）**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`** 字节：`OverClocking Feature = 0x161E`、`PL1/PL2 = 0x13B5/0x13BC`、`PL1 Tau = 0x13B8`、`Core Max OC Ratio = 0x1640`、`Core Voltage Offset/Prefix = 0x1644/0x1646`、`CLR Max OC Ratio = 0x167B`、`CLR Voltage Offset/Prefix = 0x167F/0x1681`、`Uncore (SA) = 0x1684/0x1686`、`SVID = 0x168D/0x168E`、`CLR Min Ratio = 0x17A7`）注入 `A134C001` v5.1 驱动（诊断变量 `Sm17CBA134D`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR `0x0A0040E8/EC` 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`）；
   * 对 `PpmInitialize (3FFCAE95)`（`sigA`，`15,040 B`）应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`（保留外层 `108 B DXE_DEPEX`）；
   * 本板原厂无 S3 睡眠模块，`ACPI Sleep State` 保持原厂禁用（`0x002A=0`），不开启 S3 休眠唤醒。
4. **隐藏超频菜单解锁**
   * 解除 Xeon E5 下 `OverClocking Feature (0x03F0)`、`Page Policy (0x007D)`、`Memory Training (0x007E)` 与 `XE Ratio Limit (0x0381)` 的 `SUPPRESS_IF` 隐藏限制。
5. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，严格锁定末尾 `MPDT`）**
   * 从微码区 `17088572` 中仅移除 Haswell-EP `0x000306F2 rev 0x3D`，紧凑前移保留 `0x0306F1 (0x80000013)`、`0x0406F0 (0x00000014)` 与 **E5 v4 `0x0406F1 rev 0x0B000038`**，将 `MPDT` 严格固定在原厂末尾 `ffs_end - 0x10`，同步更新 `FIT`（清零空槽并保留全部 `Type 0x02/0x07/0x08/0x0A` 非微码条目）。
6. **原厂原生 `PciBus` Resizable BAR 开箱启用（路径 A）**
   * 经 `capstone` 反汇编核验，本板原厂 `PciBus (3C1DE39F, 69,312 B)` 已原生内置 PCIe ExtCap `0x15` 引擎，分别读取 `Setup[0x47]`（`Above 4G Decoding`）与 `Setup[0x48]`（`Re-Size BAR Support`）；
   * 四重默认存储已同步将 `Above 4G Decoding`、`Re-Size BAR Support` 设为 `Enabled` 并禁用 `CSM`（含显式 `EFI_IFR_DEFAULT 0x5B` 与 `Storage/Video/Other PCI OpROM = UEFI`），清 CMOS 后无需 `ReBarState.exe`。
7. **四重默认存储全同步 + `_DEF` 原版默认伴随版**
   * 同步 `FV[0] StdDefaults`、`9221315B`、`FE612B72 ($SPF)`（含 `ndef > 0` 尾部 `DefaultId=0/1` 条目）与 `Setup/Platform IFR`（含 `ReBAR/CSM/Storage/Video` 显式 `EFI_IFR_DEFAULT 0x5B`）：`Above 4G Decoding = Enabled` (`0x0047=1`)、`Re-Size BAR Support = Enabled` (`0x0048=1`)、`CSM Support = Disabled` (`0x0074=0`)、`Storage/Video/Other PCI OpROM = UEFI` (`0x007A/0x007B=1`)、`OverClocking Feature = Enabled` (`0x161E=1`)、`Overclocking Lock = Disable`（反向逻辑 `RAW=1`，`0x13DC=1`）、`Package C State limit = C2` (`0x006C=1`)、`CPU C3/C6 = Disable` (`0x006D/0x006E=0`)、`PCH DMI ASPM = Disabled` (`0x01B5=0`)、`PCIe RP1~8 L1 Substates = Disabled` (`0x0281–0x0288=0`)、`MemTest = Disable` (`0x11EF=0`)、`IA/CLR/SA Offset Prefix = [-]` (`0x1646/0x1681/0x1686=1`)、`ACPI Sleep State` 保持原厂 `Disabled` (`0x002A=0`，本板不开启 S3)；
   * **`JYMPD3V5ZH_DEF_8M.bin` / `JYMPD3V5ZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将上述四重默认存储全量恢复为原厂默认设置。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99M-PLUS-D3-V5.1/
├─ JYMPD3V5ZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ JYMPD3V5ZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ JYMPD3V5ZH.ROM                          # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ JYMPD3V5ZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_JYMPD3V5_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_JYMPD3V5_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_JYMPD3V5.bat / X_JYMPD3V5_NOBACKUP.bat # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat               # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md                # 中英文说明文档
└─ bak/
   └─ X9MP2014_D3.bin                      # 原厂 16MB 底包（$FID = X9MP2014，2024-01-17）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JYMPD3V5ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `64f16ac3c5106e663b0430da039adda8` | `6517e2473cc9e8c6a2321d0ad30b6ec6ba35151496fa1c901f9a200a392a6b04` |
| **`JYMPD3V5ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `89546951feb994e83c79d5b9bfd1c8e0` | `abc8f4dd6fae79a9b5e1de4e9400979d96241d0023fcc70e647c87659621654c` |
| **`JYMPD3V5ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `2460b15f84a8bc275529aba876817cef` | `618cf88617ad0772114db5e17a5755b0f1ccbe7fd275074421965acf931d3b30` |
| **`JYMPD3V5ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `39dc4d629861b171146a428a3294efaf` | `8403ecd183cab64e349a6ac16625f58943b3c0fdf88fbb9b6317e828529d3fde` |
| [`bak/X9MP2014_D3.bin`](bak/X9MP2014_D3.bin) | `16,777,216` | 原厂 16MB 底包（`X9MP2014`，2024-01-17） | `c4ccfc0d73a3cd41106fb363f7f04139` | `6baddf6a433b04dd4d500bf84fae270f4c4ba9bc18d98883c6b97471bdea917f` |

</details>
