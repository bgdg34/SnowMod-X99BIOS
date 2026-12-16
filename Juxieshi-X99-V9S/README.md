# 巨械师 MACHINIST X99-V9S（定制版 BIOS）

> **适用主板**：巨械师 MACHINIST X99-V9S（`G796K-V1.0`，单路 LGA2011-3 DDR4，非 C612 8 系芯片组 / `ME 9.1.40.1000` 家族，`PCHSTRP0=0x0020D483`，`$FID = G796K010`，`2025-09-05`，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/JXV9S/Juxieshi-X99-V9S-flash-kit.zip) ｜ [English](README_EN.md)

基于 `miyconst/Mi899` 收录的 `machinist-x99-v9s.rom` 原厂底包 [`bak/machinist-x99-v9s.rom`](bak/machinist-x99-v9s.rom)（`$FID = G796K010`，`2025-09-05`，GitHub Issue #57 征集）深度定制，完整保留原厂前 8MB IFD/ME 与 SMBIOS/DMI 硬件标识；提供中英对照与批注菜单、`A134C001` v5.1 全动态鸡血与 IA/CLR/SA 三路独立负压、功耗墙解耦、S3 唤醒保活、原厂原生 `PciBus` Resizable BAR 双开关与隐藏菜单解锁。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注（含 `Above 4G Decoding`、`CSM Support`、`ACPI Sleep State`、`OverClocking Feature` 等防乱码与调压说明）；嵌入 `SimSun 16px` 点阵字库 **`918` 字形**，**0 缺字**、术语黑名单 **0** 命中。
- **E5 v3 全核鸡血 + IA/CLR/SA 三路独立负压 & 功耗墙解耦**：内置 `A134C001` v5.1 主引擎（`IntelSetup = 0x17CA`，诊断变量 `JxV9sA134Dig`）与 `PpmInitialize` 3 点防覆写补丁，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。本板为**单路主板**，不含 `*MpAll` 双路同步驱动。
- **原厂原生 `PciBus` Resizable BAR 双开关（免工具）**：**未改动原厂 `PciBus` 二进制**，完整保留原厂原生 ReBAR 引擎，并提供 **`Above 4G Decoding @ Setup[0x0041]`** 与 **`Re-Size BAR Support @ Setup[0x0042]`** 双开关；甜点版默认同时启用两项并禁用 `CSM`，**不需要运行 `ReBarState.exe`**。
- **隐藏菜单解锁 + 原厂 `Form 0x0081` + 洁净 NVRAM**：解锁 `0x03F0`（`OverClocking Feature`）、`0x007D`/`0x007E`（`Page Policy` / `Memory Training`）与 `0x0381`（`XE Ratio Limit`）；原厂已开放 **`Form 0x0081`**（`Memory Timings & Voltage Override`）并全量同步 `$SPF` 偏移；清理底包遗留脏 NVAR，将双 NVRAM 卷收敛至干净单份 `StdDefaults` + 四重默认存储。甜点版保留原厂 `ACPI Sleep State = S3`、`CSM = Disabled`、`Storage/Video = UEFI`、Package `C2`、禁用 `C3`/`C6`/`DMI ASPM`、`OverClocking Feature = Enabled`、`Offset Prefix = [-]`；`_DEF` 版保留原厂 CSM 开启与 Legacy 默认。
- **Win11 24H2/25H2 微码安全旁路**：配套 `WIN11_MCUPDATE_TOGGLE.bat`，以微软原厂签名文件原位占位替代，避免直接删除 `System32\mcupdate_GenuineIntel.dll` 引发的开机修复循环。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **核对主板版本与内存类型（单路 DDR4，严禁跨刷）**：本固件**仅限巨械师 MACHINIST X99-V9S（`G796K-V1.0`，单路 LGA2011-3 DDR4，非 C612 8 系芯片组 / `ME 9.1.40.1000` 家族，`PCHSTRP0=0x0020D483`，`$FID = G796K010`，`2025-09-05`，16 MB SPI Flash）**；**严禁与巨械师 DDR3 版 `X99-K9-D3`（`X9XK9007`）、`X99-K9 V5.2`（`X9XK9008`）或其他品牌 X99 主板混刷，跨刷必砖！** 本版本容器、PE 校验和、IFR/`$SPF` 与字库覆盖检查均已通过，但**暂未实机测试**，首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（严禁把 `_8M.bin` 夹写进 16MB 芯片）。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    * 选 **`[1]` 甜点默认版**（`JXV9SZH_8M.bin`）：显卡支持纯 UEFI/GOP 且系统为 GPT 分区，选这个**开箱即开原生 ReBAR**（默认关闭 `CSM`、同时开启 `Above 4G Decoding` 与 `Re-Size BAR Support`、保留 `S3`）。
>    * 选 **`[2]` 原版默认版**（`JXV9SZH_DEF_8M.bin`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，默认保留原厂 CSM 开启、Storage/Video = Legacy 与全部原厂默认设置（`Above 4G`/`Re-Size BAR` 默认关闭、`OverClocking Feature` 默认关闭、`Offset Prefix` 默认 `[+]`；原厂 `ACPI Sleep State = S3` 保持不变），**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\JXV9S\`），优先运行 **`FLASH_WINDOWS_JXV9S_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂 IFD/ME，风险最低且自带回读校验。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `C:\JXV9S\`）。
2. 右键 **`FLASH_WINDOWS_JXV9S_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启；若脚本出现硬件交叉确认提示，请核对主板 PCB 丝印与 `$FID = G796K010` 后再继续）。
3. 输入 **`1`**（甜点版 `JXV9SZH_8M.bin`）或 **`2`**（原版默认版 `JXV9SZH_DEF_8M.bin`），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 为 `BACKUP_BIOS_PRE_JXV9S.BIN`（校验 `8,388,608` 字节），再写入固件（FPT 提示确认时按 **`Y`**）并自动回读比对校验。

> **备用方式**：完整 16 MB 刷写可运行 **`FLASH_WINDOWS_JXV9S_FULL.bat`**（自动备份 `BACKUP_PRE_JXV9S.BIN`）；DOS/FreeDOS 下运行 **`X_JXV9S.bat`**（无备份脚本为 `X_JXV9S_NOBACKUP.bat`）；编程器救砖请整片写入 `JXV9SZH.ROM`（或 `JXV9SZH_DEF.ROM`）并断电清 CMOS。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 本板为单路平台，设置一次即作用于唯一 CPU。进入 **`Intel 平台设置 → 超频设置`** 按需微调（`_DEF` 版请先把 `OverClocking Feature` 改为 `启用`，并把四个 `Offset Prefix` 改为 `[-]`，再调负压）：

| 菜单位置（`Intel 平台设置 → 超频设置`） | 新手推荐值 | 大白话作用 |
|---|---|---|
| `超频设置 → 超频功能总开关` | `启用`（甜点版已默认；`_DEF` 请手动启用） | 鸡血与调压总开关；禁用后驱动不改任何 MSR |
| `处理器核心 (Core) → 核心最大超频倍频` | `0`（自动满血）或 `36` | `0` 自动解锁全核最高睿频；想降温降噪可手动填倍频封顶 |
| `处理器核心 (Core) → 核心电压偏移 / 偏移符号` | `50` ~ `65` / **`[-]`** | 从 `-50 mV` 起步烤机测试（`5 mV` 步进，范围 `5–110 mV`） |
| `环形总线 (CLR/Ring) → 环形总线最大倍频` | `28` / `29`（默认 `0` = 自动） | 大内存高负载下退 1~2 档可提升缓存与 IMC 稳定性 |
| `环形总线 (CLR/Ring) → 环形总线电压偏移 / 偏移符号` | `35` ~ `45` / **`[-]`** | 大内存建议别拉太低，避免报 WHEA 报错（`5–110 mV`） |
| `非核心/系统代理 (Uncore) → 非核心 (SA) 电压偏移` | `0` ~ `30` / **`[-]`** | 零售版 Xeon 若不支持 Domain 3 会自动安全跳过（`5–110 mV`） |
| `CPU C 状态控制 → 封装 C 状态限制 / C3 / C6 报告` | `C2 状态` / `禁用` / `禁用`（甜点版已默认） | 防止大幅降压下轻重负载切换瞬间掉压冻屏 |
| `功耗限制 → 长时/短时功耗限制` | `0`（Auto）或手动设值 | `0` 按 CPU 出厂熔丝 TDP 运行；手设上限 `300W / 350W` 且 `PL2 ≥ PL1` |

> [!WARNING]
> **调压前必看：`偏移符号` 必须选 `[-]`（负号）！** 甜点版已预设为 `[-]`；`_DEF` 版原厂默认是 `[+]`，请务必先改为 `[-]`，切勿使用 `[+]`（引擎会安全跳过正压）；`A134C001` v5.1 有效降压范围为 `5–110 mV`（`5 mV` 步进）。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第 3 步：Win11 微码开关与验证（仅 E5 v3 鸡血需要）

1. 进 Windows 后右键以管理员身份运行 **`WIN11_MCUPDATE_TOGGLE.bat`**，按 **`Y`** 启用微软签名微码旁路（**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**，否则 Win11 24H2/25H2 会进开机修复蓝屏循环）。若使用 E5 v4 或 Linux / ESXi 宿主机可跳过本步。
2. 本版使用原厂原生 `PciBus` ReBAR，**无需运行 `ReBarState.exe`**。重启电脑后，在 CPU-Z / HWiNFO / GPU-Z 中即可确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`JXV9SZH_DEF_8M.bin`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 **`大于 4G 地址解码`（`Above 4G Decoding @ Setup[0x0041]`）** 与 **`Resizable BAR 支持`（`Re-Size BAR Support @ Setup[0x0042]`）** 是否**同时启用**、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f BACKUP_BIOS_PRE_JXV9S.BIN -bios`。
* **退回原厂 16MB 底包**：将 [`bak/machinist-x99-v9s.rom`](bak/machinist-x99-v9s.rom) 复制到当前目录后管理员终端执行 `fptw64.exe -f machinist-x99-v9s.rom`（或编程器整片写入）。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于 `miyconst/Mi899` 收录的 `machinist-x99-v9s.rom` 原厂底包 `bak/machinist-x99-v9s.rom`（`$FID = G796K010`，`2025-09-05`，GitHub Issue #57 征集）深度定制（已完成容器、PE 校验和、IFR/`$SPF` 同步、字库覆盖与四重默认存储校验）：

1. **原厂基底与 `SnowMod-X99BIOS` 品牌印记（IFD / ME / SMBIOS）**
   * 完整保留原厂前 8MB IFD 与 `ME 9.1.40.1000` 家族（`PCHSTRP0 = 0x0020D483`）及原厂 SMBIOS/DMI 硬件标识；
   * `AMITSE.efi` 顶底栏更新为 `SnowMod-X99BIOS`（2 处 PE 字符串命中，已重算 PE CheckSum）；
   * 注入 `SnowModBrandDxe`（GUID `5A90D301-99B1-4C53-A100-536E6F774D6F`，`4,184 B`），品牌标识 `SnowMod-JXV9S-v5.1`，**完整保留原厂 Type 2 主板厂商与型号**。
2. **中英对照与批注菜单 + SimSun 16px 点阵字库**
   * 汉化 `AMITSE`、`Setup` 与 `Platform` 三大模块，右栏帮助首行保留 `[Original English Name]` 对照并补充 `[本固件]` 实效说明与防乱码警示；
   * 嵌入 **`918` 字形** `SimSun 16px` 1bpp `SimpleFont` 点阵字库，验证结果：**0 缺字**、术语黑名单 **0** 命中。
3. **单路 v5.1 驱动栈（`A134C001` v5.1 + `PpmInitialize` 3 点补丁 + `A134S3Pei`）**
   * 内置 `A134C001` v5.1（GUID `A134C001-0001-4C34-9A00-000000000001`，`11,866 B`，`0x13 DXE_DEPEX`，适配本板 `IntelSetup = 0x17CA`，诊断变量 `JxV9sA134Dig`），支持全动态睿频解锁、Auto 熔丝 TDP + PCU CSR 同步与 IA / CLR / SA 三路 `[-]` 独立负压（`5–110 mV`，`5 mV` 步进）；本板为单路主板，**不含 `*MpAll` 双路同步内容**；
   * 对 `PpmInitialize`（`sigB`）应用 3 点防覆写补丁并更新 PE OptionalHeader `CheckSum`；
   * 在 `FV[3]` 注入 32 位 XIP PEI 驱动 `A134S3Pei`（`@0x6DE590`，XIP base `0xFFEDE5E8`），实现 S3 唤醒全状态恢复。
4. **原厂原生 `PciBus` Resizable BAR（零二进制改动）**
   * 完整保留原厂原生 ReBAR `PciBus`（GUID `3C1DE39F-D207-408A-AACC-731CFB7F1DD7`，`0x811D` 字节，Setup 策略偏移已核验），**未改动原厂 `PciBus` 二进制，无需 `ReBarState.exe`**；
   * 提供独立双开关：`Above 4G Decoding @ Setup[0x0041]` 与 `Re-Size BAR Support @ Setup[0x0042]`；甜点版默认同时启用并禁用 `CSM`，`_DEF` 保持原厂默认关闭。
5. **隐藏菜单解锁、`$SPF` 同步、洁净 NVRAM 与默认值**
   * 解锁隐藏菜单：`0x03F0`（`OverClocking Feature`，Platform Gate `0x16A23: 0x00 → 0xFF`）、`0x007D`/`0x007E`（`Page Policy` / `Memory Training`，Gate `0x38ABC: 0x46 → 0x47`）与 `0x0381`（`XE Ratio Limit`，Gate `0x3B8B9: 0x46 → 0x47`）；原厂已开放 `Form 0x0081`（`Memory Timings & Voltage Override`）并全量同步 `$SPF` 偏移；
   * 清理底包遗留脏 NVAR：清空 `FV[0]` 旧 NVAR 区（`0x01AA8..0x3FFF0`），并将备份 NVRAM 卷 `FV[1]`（`0x40000..0x80000`）写为全 `0xFF`，收敛为干净单份 `StdDefaults`；
   * 四重默认存储（NVRAM `StdDefaults`、`9221315B` 默认模板、`$SPF` 与 `Setup/Platform` IFR）同步：甜点版保留原厂 `ACPI Sleep State = S3`、`CSM = Disabled`、`Storage/Video = UEFI`、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`、`OverClocking Feature = Enabled`、`Offset Prefix = [-]`；
   * **`JXV9SZH_DEF_8M.bin` / `JXV9SZH_DEF.ROM`**：完整保留全部魔改功能与汉化字库，仅将默认存储恢复为原厂默认设置（原厂 CSM 开启、`Storage/Video = Legacy`、`Above 4G`/`Re-Size BAR` 默认关闭、`OverClocking Feature` 默认关闭、`Offset Prefix` 默认 `[+]`；原厂 `ACPI Sleep State = S3` 保持不变）。
6. **精准微码清理（兼容 E5 v3 鸡血与 E5 v4 直插，锁定 `MPDT` / `FIT`）**
   * 底包微码：`0x0306F0 (rev=0xFFFF0017)`、`0x0306F1 (rev=0x14)`、`0x0306F2 (rev=0x43)`、`0x0406F0 (rev=0x14)`、`0x0406F1 (rev=0x0B000036)`；
   * 魔改后移除 Haswell-EP `0x0306F2 (rev=0x43)`，保留 `0x306F0`、`0x306F1`、`0x406F0` 与 E5 v4 `0x406F1`，同步更新 `FIT`（4 条 Type `0x01`）并严格锁定末尾 `MPDT @+0x27000`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Juxieshi-X99-V9S/
├─ JXV9SZH_8M.bin                       # 8MB BIOS 区镜像（推荐首选，不动原厂 IFD/ME）
├─ JXV9SZH_DEF_8M.bin                   # 原版默认版 8MB BIOS 区（保持原厂默认，老显卡兼容）
├─ JXV9SZH.ROM                          # 16MB 完整镜像（原厂前 8MB IFD/ME + 魔改 BIOS 区）
├─ JXV9SZH_DEF.ROM                      # 原版默认版 16MB 完整镜像（保持原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_JXV9S_BIOS_ONLY.bat    # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_JXV9S_FULL.bat         # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_JXV9S.bat / X_JXV9S_NOBACKUP.bat   # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat            # Windows 11 24H2/25H2 微软签名微码旁路脚本
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md             # 中英文说明文档
└─ bak/
   └─ machinist-x99-v9s.rom             # 原厂 16MB 底包（$FID = G796K010，2025-09-05）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`JXV9SZH_8M.bin`** | `8,388,608` | 魔改 8MB 纯 BIOS 区（`0x800000–0xFFFFFF`，Windows `-bios` 首选） | `7A5B33F37559C82D852A6899B7A96229` | `1B4D9DCF84E2DEB3B9BE9BAC160A87475248E91CD81E87E1C5AF77EF74FC1554` |
| **`JXV9SZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保持原厂默认设置，老显卡/无 GOP 兼容） | `F8198FB60D37FBB2CFDB90702048407B` | `13B33821DE77DD52F9AAF96F8D11818394B2ADE634A8C4233D049B56E42E455E` |
| **`JXV9SZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（前 8MB IFD/ME 与原厂逐字节一致） | `136C64BBB52E52C677E8AE28751422E4` | `0319788913C05F940140883E1821E23B585DA3653C15681AFCF85D64E8BF08AB` |
| **`JXV9SZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（前 8MB 原厂 IFD/ME，保持原厂默认设置，老显卡兼容） | `539B07DAA45872E5D06F4E9B09F86902` | `5BCF506902F98CAA28995DC14A7CF8625BC573F88B534ADE2911D9B4CC489DA2` |
| [`bak/machinist-x99-v9s.rom`](bak/machinist-x99-v9s.rom) | `16,777,216` | 原厂 16MB 底包（`$FID = G796K010`，`2025-09-05`） | `E2C7F94F6E5C88958CD08CD8638D05B1` | `977740164B55FA5A748A3734EF44D45C975206126668CBE2FC6186021BB2A103` |

</details>
