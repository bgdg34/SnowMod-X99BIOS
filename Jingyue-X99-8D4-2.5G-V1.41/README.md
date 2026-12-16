# 精粤 JGINYUE X99-8D4/2.5G 双路大板 V1.41（定制版 BIOS）

> **适用主板**：精粤 JGINYUE X99-8D4/2.5G 双路大板 V1.41（双路 LGA2011-3，DDR4 8 槽，正统 Intel C612 服务器南桥 `SPS`，`PCHSTRP0=0x4120D783`，Super I/O `NCT5532D`，`$FID = J9984402`，`2024-09-19`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/JY8D4/Jingyue-X99-8D4-2.5G-V1.41-flash-kit.zip) ｜ [English](README_EN.md)

基于精粤官方网页 `id/225` 内的官方“量产BIOS” [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin)（`$FID = J9984402`，`2024-09-19`；比官方所谓“鸡血BIOS”更干净，作为底包重构，GitHub Issue #55 征集）深度定制，完整保留原厂前 8MB IFD / C612 `SPS`、原厂 SMBIOS/DMI 硬件标识与 Super I/O（`NCT5532D`）；提供中英对照与批注菜单、`A134C001` v5.1 + `Jy8d4MpAll` 双路全动态鸡血、IA/CLR/SA 三路负压、功耗墙解耦，以及原厂原生 `PciBus` Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（**`908` 字形**），**0 缺字**、术语黑名单 0 命中。
- **双路全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.1 主引擎（`IntelSetup = 0x17C5`，诊断变量 `Jy8d4A134Dig`）与双路同步伴生驱动 `Jy8d4MpAll`，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；**在 BIOS 中配置一次即可同步作用于两颗 CPU**；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：**未改动原厂 `PciBus`**（原厂原生 ReBAR），直接绑定至 **`大于 4G 地址解码`（`Above 4G Decoding @ Setup[0x0034]`）** 与 **`Resizable BAR 支持`（`Re-Size BAR Support @ Setup[0x0035]`）**；甜点版默认同时启用 `Above 4G Decoding` 与 `Re-Size BAR Support` 并禁用 `CSM Support @ Setup[0x0060]`，**不需要运行 `ReBarState.exe`**。
- **隐藏菜单解锁 + 原厂默认值保留**：解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）与 `0x0381`（`XE Ratio Limit`），原厂已开放 `Form 0x0081`（`Memory Timings & Voltage Override`）；甜点版默认同步 `Overclocking Lock = Disable`、`Storage/Video = UEFI`、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM` 与 `Offset Prefix = [-]`（`L1 Substates`/`MemTest` 原厂默认已禁用），`_DEF` 原版默认版保持 CSM 开启等原厂默认值；完整保留原厂 `ACPI Sleep State = Suspend Disabled`（`Setup[0x0022]=0`，原厂 `Setup` 无 S3 睡眠选项）。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代，避免直接删文件引发的开机修复循环。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板版本与内存类型（DDR4 8 槽双路大板，严禁跨刷）**：本固件**仅限精粤 JGINYUE X99-8D4/2.5G 双路大板 V1.41（双路 LGA2011-3，DDR4 8 槽，正统 Intel C612 服务器南桥 `SPS`，`PCHSTRP0=0x4120D783`，`NCT5532D`，`$FID = J9984402`，`2024-09-19`，16 MB SPI Flash）**；**严禁与 DDR3 版 `Jingyue-X99-8D3/2.5G`（`8D3`）或华南 `X99-F8D`/`X99-T8D` 等任何他板跨刷，跨刷必砖！** 本版本容器、PE 校验和、ReBAR 策略偏移、IFR 表单与字库覆盖检查均已通过，但**暂未实机测试**，首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16 MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16 MB 芯片）。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`JY8D4ZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**（默认关闭 `CSM`、同时开启 `Above 4G Decoding` 与 `Re-Size BAR Support`、开启 `OverClocking Feature`、`Overclocking Lock = Disable`、`Storage/Video = UEFI`、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`、`Offset Prefix = [-]`；`ACPI Sleep State` 保持原厂 `Suspend Disabled`）。
>    * 选 **`[2]` 原版默认版**（`JY8D4ZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能、菜单解锁与汉化字库都在，默认保持原厂 `CSM` 开启、`Storage/Video = Legacy`、`Above 4G Decoding`/`Re-Size BAR Support` 关闭、`OverClocking Feature = Disabled`、`Overclocking Lock = Enable`、封装 `C0/C1`、`C3`/`C6`/`DMI ASPM` 开启、`Offset Prefix = [+]` 与 `ACPI Sleep State = Suspend Disabled` 等原厂默认值，**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\JY8D4\`），优先运行 **`FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/SPS，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 `CSM` 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（`Above 4G Decoding`）或 `Resizable BAR 支持`（`Re-Size BAR Support`）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G Decoding` / `Re-Size BAR Support`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `C:\JY8D4\`）。
2. 右键 **`FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启；若脚本出现硬件交叉确认提示，请核对主板 PCB 丝印为精粤 X99-8D4/2.5G 双路大板 V1.41、DDR4 8 槽与 `$FID = J9984402` 后再继续）。
3. 输入 **`1`**（甜点版 `JY8D4ZH_8M.bin`）或 **`2`**（原版默认版 `JY8D4ZH_DEF_8M.bin`），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_JY8D4.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示确认时按 **`Y`**）并自动回读比对校验。

> **备用方式**：完整 16 MB 刷写可运行 **`FLASH_WINDOWS_JY8D4_FULL.bat`**（自动备份为 `BACKUP_PRE_JY8D4.BIN`；若遇 `Error 280` 表示 ME 区锁定，属正常硬件保护，请改用 `FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat`）；DOS/FreeDOS 下运行 **`X_JY8D4.bat`**（无备份脚本为 `X_JY8D4_NOBACKUP.bat`）；编程器救砖请整片写入 `JY8D4ZH.ROM`（或 `JY8D4ZH_DEF.ROM`）并断电清 CMOS。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 双路平台只需设定一次，`Jy8d4MpAll` 会自动将 Socket 0 的 MSR 与 PCU CSR `Tau` 同步至 Socket 1，两颗 CPU 同步生效。注意本板原厂 `Setup` 无 S3 睡眠选项，`ACPI Sleep State` 仅支持原厂 `Suspend Disabled`（`Setup[0x0022]=0`），甜点版与 `_DEF` 均保持该默认值。进入 **`Intel 平台设置 → 超频设置`** 按需微调：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点版已默认） | 鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（甜点版已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |
| `功耗限制 → 长时/短时功耗限制` | `0`（Auto）或手动设值 | `0` 按 CPU 出厂熔丝 TDP 运行；手设上限 `300W / 350W` 且 `PL2 ≥ PL1`；`PL1 Tau` 默认 `1s` |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号，本固件甜点版已预设）！** 切勿改成 `[+]`（引擎会安全跳过正压）；`A134C001` v5.1 有效降压范围为 `5–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数，本版手动上限 `300W / 350W`）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：Win11 微码开关与验证（仅 E5 v3 鸡血需要）

1. 进 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版使用原厂原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题、WOL 排查与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`JY8D4ZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码`（`Above 4G Decoding @ Setup[0x0034]`）与 `Resizable BAR 支持`（`Re-Size BAR Support @ Setup[0x0035]`）是否均为启用、`CSM` 是否为禁用（本版使用原厂原生 `PciBus`，绑定上述两个 `Setup` 开关，无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：为什么 BIOS 里没有 S3 睡眠选项？**  
A：本板原厂 `Setup` 无 S3 睡眠选项，`ACPI Sleep State`（`Setup[0x0022]`）仅有原厂 `Suspend Disabled`（`0`），甜点版与 `_DEF` 均保持原厂默认；PEI XIP 驱动 `A134S3Pei` 已写入 `FV[2]`（`@0x6BFE60`）用于 S3 唤醒全状态恢复，但菜单不提供 S3 切换项。

**Q：网络唤醒 (WOL) 不生效怎么排查？**  
A：本板在 `Intel 平台设置 → PCH 配置 (PCH Configuration) → PCH 设备 (PCH Devices) → 网络 (Networking)` 下提供 `Wake on LAN`（`IntelSetup[0xE4]`，原厂默认 `Disabled`）与 `PCH Internal LAN`（`IntelSetup[0xE1]`，原厂默认 `Enabled`），甜点版与 `_DEF` 均未改动其原厂默认值。请检查：
1. BIOS 中确认 `PCH Internal LAN = Enabled`，并将 `Wake on LAN` 手动设为 `Enabled`；
2. 操作系统/驱动侧需启用 WOL（Windows 网卡属性勾选“魔术封包唤醒”，Linux 执行 `ethtool -s eth0 wol g`），并在 S5 关机后确认网口指示灯仍常亮/闪烁；若关机后网口灯彻底熄灭，说明系统关机流程切断了网卡 PHY 供电。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_JY8D4.BIN -bios`（若使用完整 16 MB 脚本，备份文件为 `BACKUP_PRE_JY8D4.BIN`，执行 `fptw64.exe -f BACKUP_PRE_JY8D4.BIN`）。
* **退回原厂 16 MB 底包**：将 [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) 复制到当前目录后管理员终端执行 `fptw64.exe -f J9984402_stock.bin`（或编程器整片写入）。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于精粤官方网页 `id/225` 内的官方“量产BIOS” [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin)（`$FID = J9984402`，`2024-09-19`；比官方所谓“鸡血BIOS”更干净，作为底包重构，GitHub Issue #55 征集）深度定制（已完成容器校验、SimpleFont 零缺字校验与术语黑名单校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / SPS / SMBIOS）**
   * 完整保留原厂前 8MB IFD 与 Intel C612 `SPS`、原厂 SMBIOS/DMI 硬件标识与 Super I/O `NCT5532D`；
   * 原厂 `AMITSE` 无硬编码 PE 横幅字符串，`AMITSE` HII #2/#3 在 Stage 6 统一更新为 `SnowMod-X99BIOS`；
   * 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`，`4,696 B`），品牌标签 `SnowMod-JY8D4-v5.1`，**完整保留原厂 Type 2 主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与防乱码警示；
   * 嵌入 **908 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，验证结果：**0 缺字**、术语黑名单 **0 命中**。
3. **双路 v5.1 驱动栈（`A134C001` v5.1 + `Jy8d4MpAll` + `A134S3Pei`）**
   * 内置 `A134C001` v5.1（GUID `A134C001-0001-4C34-9A00-000000000001`，`11,866 B`，适配本板 `IntelSetup = 0x17C5`，诊断变量 `Jy8d4A134Dig`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进）；插 E5 v4 自动跳过倍频解锁并保留调压；
   * 双路同步伴生驱动 `Jy8d4MpAll`（GUID `425CA10D-E3B7-0A4F-9C3D-5E7A1B2C4D6E`，`8,286 B`）在 DXE 期将 Socket 0 的 MSR 与 PCU CSR `Tau` 镜像同步至 Socket 1，**单次 BIOS 配置即同步作用于两颗 CPU**；
   * 对 `PpmInitialize`（`sigB`）应用 3 点防覆写补丁并更新 PE 校验和；
   * 在 `FV[2]` 注入 PEI XIP 驱动 `A134S3Pei`（写入 `@0x6BFE60`）用于 S3 唤醒全状态恢复；**注意本板原厂 `Setup` 无 S3 睡眠选项，仅支持原厂 `Suspend Disabled`（`Setup[0x0022]=0`）**。
4. **原厂原生 `PciBus` Resizable BAR（未改动原厂 `PciBus`）**
   * 保留原厂原生 ReBAR `PciBus`（未改动，GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`），直接绑定 `Above 4G Decoding @ Setup[0x0034]` 与 `Re-Size BAR Support @ Setup[0x0035]`；
   * 甜点版默认同时启用 `Above 4G Decoding`、`Re-Size BAR Support` 并禁用 `CSM Support @ Setup[0x0060]`，清 CMOS 后无需 `ReBarState.exe`。
5. **隐藏菜单解锁、默认值同步与原版默认版**
   * 解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`（`Page Policy`）、`0x007E`（`Memory Training`）、`0x0381`（`XE Ratio Limit`）；原厂已开放 `Form 0x0081`（`Memory Timings & Voltage Override`）；
   * 甜点版默认：`Above 4G Decoding = Enabled`、`Re-Size BAR Support = Enabled`、`CSM Support = Disabled`、`Storage = UEFI`、`Video = UEFI`、`OverClocking Feature = Enabled`、`Overclocking Lock = Disable`、`Package C State limit = C2`、`CPU C3/C6 report = Disable`、`PCH DMI ASPM = Disabled`、四组 `Offset Prefix = [-]`；`L1 Substates` 与 `MemTest` 原厂默认已禁用；
   * `_DEF` 原版默认版：完整保留全部魔改功能、菜单解锁与汉化字库，仅默认值恢复原厂（`CSM Support = Enabled`、`Storage/Video = Legacy`、`Above 4G Decoding = Disabled`、`Re-Size BAR Support = Disabled`、`OverClocking Feature = Disabled`、`Overclocking Lock = Enable`、`Package C0/C1`、`CPU C3/C6 = Enable`、`PCH DMI ASPM = Enabled`、`Offset Prefix = [+]`、`ACPI Sleep State = Suspend Disabled`）；
   * 甜点版与 `_DEF` 均保留原厂 `ACPI Sleep State = Suspend Disabled`（`Setup[0x0022]=0`）。
6. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，锁定 `MPDT` / `FIT`）**
   * 底包微码：`0x0306F0 (rev=0xFFFF0017)`、`0x0306F1 (rev=0x00000014)`、`0x0306F2 (rev=0x0000003D)`、`0x0406F0 (rev=0x00000014)`、`0x0406F1 (rev=0x0B00002E)`；
   * 魔改后仅移除 Haswell-EP `0x0306F2 (rev=0x3D)`，保留 `0x0306F0`、`0x0306F1`、`0x0406F0` 与 E5 v4 `0x0406F1 (rev=0x0B00002E)`，同步 `FIT`（4 条 Type `0x01`）并严格锁定 `MPDT @+0x26400`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Jingyue-X99-8D4-2.5G-V1.41/
├─ JY8D4ZH_8M.bin                        # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/SPS）
├─ JY8D4ZH_DEF_8M.bin                    # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ JY8D4ZH.ROM                           # 16MB 完整镜像（原厂 IFD/SPS + 魔改 BIOS 区）
├─ JY8D4ZH_DEF.ROM                       # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_JY8D4_BIOS_ONLY.bat     # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_JY8D4_FULL.bat          # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_JY8D4.bat / X_JY8D4_NOBACKUP.bat    # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat             # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md              # 中英文说明文档
└─ bak/
   └─ J9984402_stock.bin                 # 原厂 16MB 底包（$FID = J9984402，2024-09-19）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JY8D4ZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `1A90520887EAA362F8E440A860CF00AB` | `6A6E2C4BCBC1C0D48EE907E56154D5B78C29107EC61416AC62779924415AA5B3` |
| **`JY8D4ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `59364FD38A02D00ABC211310FF26D8C3` | `D11A0C5B378F57B39C0F438DA299817B2D166F2D5990D45E39705A46E46616FC` |
| **`JY8D4ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/SPS 与原厂逐字节一致） | `A861D7FB1BC764DBF2A1F17CB8541D33` | `3710179C383E529BA9613B5AB590712E96908CF06822E521EE687EDDD9772E6D` |
| **`JY8D4ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/SPS，保持原厂默认设置，老显卡兼容） | `FACCCDF31AD1B215B8D04ACC4644A6A6` | `9D80C5EB8EFAA2B0BD195FB0F356D490BF10936FB2411359E444C7A326DF553B` |
| [`bak/J9984402_stock.bin`](bak/J9984402_stock.bin) | `16,777,216` | 原厂 16MB 底包（`$FID = J9984402`，`2024-09-19`） | `4E6AB830854FF08C45F9C53751CDC998` | `0A2072B1B8526EE3FDB59F35D94B76848FED48566CB265F8872BE62B282ED9D4` |

</details>
