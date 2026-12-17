# 鹰捷 YINGJIE ZX-X99D3M V2.1（`9D3MR202` 定制版 BIOS）

> **适用主板**：鹰捷 YINGJIE `ZX-X99D3M V2.1`（`$FID = 9D3MR202`，2026-01-29 原厂底包，8 系拆机桥 ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D783` / DDR3 四通道，16 MB SPI Flash）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值与指令级静态审计，尚待实机上电反馈）
> **快速入口**：[📦 下载一键刷写套件 (Yingjie-ZX-X99D3M-V2.1-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Yingjie-ZX-X99D3M-V2.1/Yingjie-ZX-X99D3M-V2.1-flash-kit.zip) · [📄 原厂 16MB 底包备份](bak/yijieX99D3MBIOS.rom) · [🔗 需求来源 Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24)

基于 [Issue #24](https://github.com/snow930/SnowMod-X99BIOS/issues/24) 用户提供的鹰捷 `ZX-X99D3M V2.1` 原厂 16 MB 完整备份 [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom)（`$FID = 9D3MR202`，2026-01-29）深度定制。**保留原机四通道 DDR3 内存布线与 PCIe/显示通道初始化，免去跨刷科脑导致的通道丢失与 DP 无输出问题**，刷完即可在全中文界面里直接调核心/缓存/SA 三路降压与全核鸡血，并原生支持 ReBAR 开箱即用。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5.1）**：内置 `A134C001` v5-C 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁（附 `A134S3Pei` XIP 驱动），支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1 rev 0x0B000036` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `901` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原厂原生 ReBAR 开箱即用**：保留原厂原生 `PciBus` ReBAR 引擎（`Setup[0x36]` / `Setup[0x37]`）并默认开启，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）隐藏限制，并在 `内存设置`（`0x0004`）中插入 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 2,111 处指针同步。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版默认关闭 CSM、OpROM 统一为 UEFI、显示模式对齐 `800×600`、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`，并清理原厂实时备份内残留的 186 条脏 NVRAM；另提供 **`YJD3MZH_DEF`** 原版默认伴随版，兼容 **老显卡 / 无 GOP 显卡**。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 严格核对硬件批次**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、四重默认存储与 `audit-ffs` / `UEFIExtract` 静态审计，尚待实机反馈）。刷前请肉眼核对主板 PCB 丝印为 **鹰捷 `ZX-X99D3M V2.1`（`$FID = 9D3MR202`、2026-01-29、8 系芯片组 ME `9.1.37.1002`、DDR3 四通道、16 MB SPI Flash）**，**严禁与科脑 `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)` 等其他 `X99D3` 主板混刷**！
> 2. **已跨刷过其他板卡固件的回退说明**：如果您此前已跨刷了科脑 `XD3201` 等异厂固件，请确认使用本目录的 **`YJD3MZH_8M.bin`**（或直接用编程器整片写入 16 MB **`YJD3MZH.ROM`**），并在刷完后**断电清 CMOS**；若曾刷坏前 8 MB IFD/ME 或卡死无法进系统，禁止再运行 Windows 脚本，请直接使用编程器整片写入 16 MB **`YJD3MZH.ROM`**（无 GOP 老卡用 **`YJD3MZH_DEF.ROM`**）。
> 3. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点默认版（`YJD3MZH_8M.bin` / `YJD3MZH.ROM`，现代 UEFI 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`YJD3MZH_DEF_8M.bin` / `YJD3MZH_DEF.ROM`，老显卡 / 矿卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\YJD3M\`），右键 **`FLASH_WINDOWS_YJD3M_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
- **整片 16 MB / DOS 刷写**：Windows 整片刷写可用 `FLASH_WINDOWS_YJD3M_FULL.bat`；DOS 启动盘可用 `X_YJD3M.bat`（或已备份时用 `X_YJD3M_NOBACKUP.bat`）。

### 第二步：清 CMOS 与新手调压推荐
1. 刷完重启请**断电清 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认 + **`F4`** 保存重启）。
2. 默认负压为 `0 mV` 零风险起步；如需降压降温，进入 **`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关 |
| `核心最大超频倍频` | `0`（自动满血）或按需限频 | `0` 自动解锁全核最高睿频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 支持 `5–110 mV` 负压，建议从 `-40 mV` 起步烤机 |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压保守一些以防 WHEA 报错（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，DDR3 四通道建议保守或留 `0` |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 填 `[+]` 不会生效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win10/11 微码安全旁路
- 运行 **`WIN10_11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名微码旁路（按 `R` 可随时还原，**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**）。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **原厂硬件基座 & SnowMod 品牌印记**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂 [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom) 逐字节一致；完整保留原机 `SioDxeInit`、`GenericSio`、板载网卡/声卡驱动与静态 SMBIOS (`DAF4BF89`)。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏 PE 与 `.rsrc` 更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-YJD3M-v5.1`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
   - `GraphicsConsole` (`43E7ABDD`) 与 `CsmVideo` (`29CF55F8`) Mode 0 统一从 `640×480` 补丁对齐为 `800×600`。
2. **`A134C001` v5-C + `PpmInitialize` 三点防覆写 + `A134S3Pei`**
   - 针对本板 `IntelSetup`（总长 `0x17CA`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A6`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7`、`PL2=0x13BB/0x13BC`）注入 `A134C001` v5-C（`VariableWrite AND CpuCsrAccess` 小端序 DEPEX）。
   - `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) 精确命中并修补 3 处 `1.0x/1.2x` 功耗墙覆写与 `ExitPmAuth` `0x0A0040EC[31]` 锁死（重算 PE CheckSum）。
   - 在 `FV[3]` VTF 前 `PAD` 槽位注入 32 位 XIP `A134S3Pei`（`ImageBase=0xFFEDE7F8`，不移动微码与 VTF；因原厂 IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，`Setup[0x2A]` 保持 `0`）。
3. **原生 ReBAR + IFR 解锁与 `$SPF` 偏移平移 + 四重默认值**
   - 原厂 `PciBus` (`3C1DE39F`) 已内置原生 ReBAR（读取 `Setup[0x36]` / `Setup[0x37]`），保持零改动。
   - 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，并在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF`（`QID=0x2852`）打开 **`0x0081`（内存时序与电压手动调节）**，同步将 `$SPF` (`FE612B72`) 中 2,111 个 Platform IFR 指针与长度表（`206978 -> 206993`）平移 `+15` 字节，补充 `CONTROL_INFO` 并修正 `Page 0x0081` 的 `PageParentID`。
   - 将原厂实时备份 `FV[0]` 中的 186 条旧 NVAR 链表重构为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]` 为全 `0xFF`，同步 `9221315B`（跳过 6 字节副 `Setup`）+ `$SPF`（含 `ReBAR` / `CSM` / `Storage` / `Video` 等 14 项含 `ndef` 显式表项）+ `Setup/Platform` IFR（含显式 `0x5B` `EFI_IFR_DEFAULT`、反向 `Overclocking Lock = 1` 与 `OpROM = UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x43`，保留 `0x0406F0`、`0x0406F1 rev 0x0B000036`（E5 v4）、`0x0306F0`、`0x0306F1` 与 `MPDT`，同步更新 `FIT`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Yingjie-ZX-X99D3M-V2.1/
├─ YJD3MZH_8M.bin                      # 甜点版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ YJD3MZH_DEF_8M.bin                  # 原版默认版 8MB 纯 BIOS 区（老显卡/矿卡兼容）
├─ YJD3MZH.ROM                         # 甜点版 16MB 完整镜像
├─ YJD3MZH_DEF.ROM                     # 原版默认版 16MB 完整镜像
├─ FLASH_WINDOWS_YJD3M_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ FLASH_WINDOWS_YJD3M_FULL.bat        # Windows 备用：16MB 整片刷写
├─ X_YJD3M.bat / X_YJD3M_NOBACKUP.bat  # DOS 刷写脚本
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ yijieX99D3MBIOS.rom              # 原厂 16MB 备份底包（$FID = 9D3MR202，2026-01-29）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`YJD3MZH.ROM`** | `16,777,216` | 甜点版 16MB 完整镜像 | `0a41235f4fec1bc4ea4fa35b33ede381` | `1bd2938fe77560ed6bfd48a166095dd845ab2679c3bda7d18f6c120f15f88440` |
| **`YJD3MZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS Region | `9e86647ee046bac563c69935148ae2c6` | `452ff483cf4fb83f51910588d2c57159948cd178706597594a7e0635cb6825ff` |
| **`YJD3MZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（老显卡兼容） | `5053c5ca6f75f2f7f1650d7bff58fac6` | `0aa7f55473e68d4d7989c66c057ac647d0b0eb387711806c6544c3b95b64991e` |
| **`YJD3MZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（老显卡兼容） | `eba83efc78decf90b27484d4e63605dc` | `d5fa4d22227feeee63bc5e46e128a4166ff31ce533d55f918222b60be9dba9a8` |
| [`bak/yijieX99D3MBIOS.rom`](bak/yijieX99D3MBIOS.rom) | `16,777,216` | 原厂 16MB 备份底包（`9D3MR202`） | `ed610f48362115eeca91c6aab09a6b7f` | `203c9d029749b93d3f0b66c2f2c2d99272b243e64ef49797595d36e1f7b44506` |

</details>
