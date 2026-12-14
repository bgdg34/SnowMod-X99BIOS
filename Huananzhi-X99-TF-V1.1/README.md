# 华南金牌 HUANANZHI X99-TF V1.1（原厂 ME + `V3R v5.1` 兼容定制版 BIOS）

> **适用主板**：华南金牌 HUANANZHI `X99-TF V1.1` 早期批次（原厂 `$FID = GHX99014`，2020-05-25，ME `9.1.37.1002` / `PCHSTRP0 = 0x0020D403` / DDR3+DDR4 双模 / `NCT5532D` SIO，16 MB SPI Flash）
> **验证状态**：⚠️ 待实机复测（**前 8 MB 与 V1.1 原厂底包逐字节一致，后 8 MB 采用经长期实机验证的 `X99-TF V3R (v5.1)` 成熟 BIOS**，规避原 2020-05 老底包跨代 `PciBus` 卡 `A6` 问题）
> **快速入口**：[📦 下载一键刷写套件 (Huananzhi-X99-TF-V1.1-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TF-V1.1/Huananzhi-X99-TF-V1.1-flash-kit.zip) · [📄 原厂底包备份](bak/HNX99TF_200525_original_E5C88C6F.bin) ｜ [English](README_EN.md)

采用 **“V1.1 原厂前 8 MB IFD/ME + 经长期实机验证的 `X99-TF V3R (v5.1)` 后 8 MB BIOS”** 混合兼容架构：完整保留 [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) 原厂 IFD/PCH Strap（`PCHSTRP0 = 0x0020D403`、`PCHSTRP16 = 0x00050000`）与 ME `9.1.37.1002`，后 8 MB BIOS 区域直接采用同源硬件底座（8 系拆机桥 + `NCT5532D` SIO + DDR3/DDR4 双模）的 `V3R v5.1` 成熟固件，带来 2021 版 Realtek UEFI UNDI（防卡 `9A`）、新版 14.3 KB `Nvme` + `NvmeDynamicSetup`、实机验证的原生 ReBAR 与 `A134C001 v5.1`（含 `PL1/PL2/Tau` 与 `SVID=禁用` 解除 145W 功耗墙）。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5.1）**：内置 `A134C001` v5-C 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁（附 `A134S3Pei` S3 睡眠恢复），支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），支持 IFR `PL1/PL2`、`PL1 Tau` 时间窗口与 `SVID 调压通信支持 = 禁用`（解除 `pcode` 145W 熔丝墙）；同时保留 E5 v4 `0x0406F1 rev 0x0B000038` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；内置 `958` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原生 ReBAR 开箱即用 + 新版存储/网卡驱动**：直接继承 `V3R` 已实机验证的 V6.0 原生 `PciBus` ReBAR 引擎（独立 `显存智取支持 (ReBAR)` 开关，默认开启，**无需运行 `ReBarState.exe`**），并升级 2021 版 Realtek UEFI UNDI 网卡驱动与新版 `Nvme` / `NvmeDynamicSetup` / `AtaPassThru`。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）与 `XE 倍频限制`（`0x0381`）隐藏/灰显限制；原厂已开放 `页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `内存时序与电压手动调节`（`0x0081`）。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版默认关闭 CSM、OpROM 统一为 UEFI、启用 S3 睡眠唤醒恢复（`ACPI Sleep State = S3`）、封装 C 状态设为 `C2`、禁用 `C3/C6` 与 `PCH DMI ASPM`；另提供 **`TF_V11ZH_DEF`** 原版默认伴随版，兼容 **老显卡 / 无 GOP 显卡**。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **适用批次与禁止混刷提醒**：本固件专为 **华南金牌 `X99-TF V1.1`（原厂 `$FID = GHX99014`，ME `9.1.37.1002`，`PCHSTRP0 = 0x0020D403`；已刷过 `V3R / G3X99916` 的 V1.1 主板亦可直接升级）** 适配！**严禁刷入 `X99-TF V6.0 (HN368001)` 或科脑 `EV3` 主板**！刷完后务必断电清 CMOS（清除旧 NVRAM 残留）。
> 2. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点默认版（`TF_V11ZH_8M.bin` / `TF_V11ZH.ROM`，现代 UEFI 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`TF_V11ZH_DEF_8M.bin` / `TF_V11ZH_DEF.ROM`，老显卡 / 矿卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\TF_V11\`），右键 **`FLASH_WINDOWS_TF_V11_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`。
- **整片 16 MB / DOS 刷写**：Windows 整片刷写可用 `FLASH_WINDOWS_TF_V11_FULL.bat`；DOS 启动盘可用 `X_TF_V11.bat`（或已备份时用 `X_TF_V11_NOBACKUP.bat`）。**如刷后卡码/黑屏，禁止运行 Windows 刷写工具，请用编程器夹子整片写入 16 MB `TF_V11ZH.ROM`（老卡用 `TF_V11ZH_DEF.ROM`），严禁把 `_8M.bin` 夹写进 16 MB 芯片。**

### 第二步：清 CMOS 与新手调压推荐
1. 刷完重启请**断电清 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认 + **`F4`** 保存重启）。
2. 默认负压为 `0 mV` 零风险起步；如需降压降温，进入 **`Intel 平台设置 → 超频设置`**：

| 设置项（`Intel 平台设置 → 超频设置`） | 怎么填（新手推荐） | 大白话说明 |
|---|---|---|
| `超频功能总开关` | `启用`（已默认开启） | 鸡血与调压总开关 |
| `核心最大超频倍频` | `0`（自动满血）或按需限频 | `0` 自动解锁全核最高睿频 |
| `核心电压偏移` / `偏移符号` | `40` ~ `60` / **`[-]`** | 支持 `5–110 mV` 负压，建议从 `-40 mV` 起步烤机 |
| `环形总线电压偏移` / `偏移符号` | `30` ~ `45` / **`[-]`** | 缓存降压保守一些以防 WHEA 报错（`5–110 mV`） |
| `Uncore (SA) 电压偏移` / `偏移符号` | `0` 或 `20` ~ `30` / **`[-]`** | 系统代理独立负压，建议保守或留 `0` |
| `电源与性能 → CPU 电源管理控制 → PL1/PL2 & 长期功耗时间窗口` | 默认 `Auto` / `1s`；按需改 `200W+` / `56s` | 突破 145W 短时爆发需同时调高功率瓦数并把时间窗口改为 `56` |
| `电源与性能 → FIVR → SVID 调压通信支持` | `启用`（默认）或 `禁用` | 仅当供电散热充足、需持续解除零售至强 `pcode` 145W 熔丝墙时设为 `禁用`（直发 `0x8000079A`） |

> [!WARNING]
> **调压时 `偏移符号` 必须选 `[-]`（负号）！** 填 `[+]` 不会生效。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**，满载频率与功耗会显著上升（升温极快）；**供电散热较弱、无风道直吹或 MOS 管已老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！** 建议风冷或老旧/入门主板保持默认 `1s` 窗口与 `SVID = 启用`，或手动限低功耗。

### 第三步：开启 Win11 微码安全旁路
- 运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名微码旁路（按 `R` 可随时还原，**切勿直接删除 `System32\mcupdate_GenuineIntel.dll`**）。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

1. **混合兼容架构（V1.1 原厂前 8 MB + V3R 成熟后 8 MB）**
   - 前 8 MB IFD/ME（`0x000000..0x7FFFFF`）与原厂 [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) 逐字节一致（完整保留 V1.1 ME `9.1.37.1002`、`PCHSTRP0=0x0020D403`、`PCHSTRP16=0x00050000` 与完全一致的 IFD 分区边界 `BIOS=0x800000..0xFFFFFF`）。
   - 后 8 MB BIOS 区域（`0x800000..0xFFFFFF`）与经长期实机验证的 [`Huananzhi-X99-TF-V3.0-ReBAR-Native/TFZH_V3R_8M.bin`](../Huananzhi-X99-TF-V3.0-ReBAR-Native/TFZH_V3R_8M.bin)（`_DEF` 对应 `TFZH_V3R_DEF_8M.bin`）逐字节一致，完整保留 `NCT5532D` 温控链路、2021 版 Realtek UEFI UNDI、新版 14.3 KB `Nvme` + `NvmeDynamicSetup`、`SnowMod-X99BIOS` 顶底栏与 `SnowModBrandDxe`（`SnowMod-TF-V3R-v5.1`）。
2. **`A134C001` v5-C + `PpmInitialize` 三点防覆写 + `A134S3Pei`**
   - 针对 `IntelSetup`（`0x17CB`：`OverClocking Feature=0x161E`、`Core Max OC=0x1640`、`Core Offset/Prefix=0x1644/0x1646`、`CLR Max OC=0x167B`、`CLR Offset/Prefix=0x167F/0x1681`、`CLR Min=0x17A7`、`SA Offset/Prefix=0x1684/0x1686`、`PL1=0x13B5/0x13B7/Tau=0x13B8`、`PL2=0x13BB/0x13BC`、`SVID=0x168D/0x168E`）注入 `A134C001` v5-C（诊断变量 `TFV3RA134Dg`，支持 `SVID=禁用` 直发 `0x8000079A` 解除 `pcode` 145W 熔丝墙）。
   - `PpmInitialize` (`3FFCAE95`) 3 处防覆写补丁 + `FV[2]` 注入 `A134S3Pei`（`ImageBase=0xFFE93768`），甜点版默认 `ACPI Sleep State = S3 (2)`。
3. **实机验证原生 ReBAR + IFR 解锁与四重默认值**
   - 直接采用 `V3R` 已实机验证的 V6.0 原生 `PciBus`（`3C1DE39F`，`Setup` `0x53` 完整精确重定位 + 独立 `Re-Size BAR Support` 开关），同步 `FV[0]`、`9221315B`、`$SPF (FE612B72)` 与 `Setup/Platform` IFR 四重默认存储。
4. **精准微码布局**
   - 不含 `0x000306F2`（E5 v3 POST 阶段天然保持 `MSR 0x8B = 0`），保留 `0x0306F1 rev 0x80000013`、`0x0406F0 rev 0x14` 与较新 **E5 v4 `0x0406F1 rev 0x0B000038`**、`MPDT` 与 `FIT`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V1.1/
├─ TF_V11ZH_8M.bin                      # 甜点版 8MB 纯 BIOS 区（Windows -bios 首选）
├─ TF_V11ZH_DEF_8M.bin                  # 原版默认版 8MB 纯 BIOS 区（老显卡/矿卡兼容）
├─ TF_V11ZH.ROM                         # 甜点版 16MB 完整镜像
├─ TF_V11ZH_DEF.ROM                     # 原版默认版 16MB 完整镜像
├─ FLASH_WINDOWS_TF_V11_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ FLASH_WINDOWS_TF_V11_FULL.bat        # Windows 备用：16MB 整片刷写
├─ X_TF_V11.bat / X_TF_V11_NOBACKUP.bat  # DOS 刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat           # Win11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ HNX99TF_200525_original_E5C88C6F.bin                       # 原厂 16MB 备份底包（$FID = GHX99014）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TF_V11ZH.ROM`** | `16,777,216` | 甜点版 16MB 完整镜像（V1.1 原厂 ME + V3R v5.1 BIOS） | `15202dc5374640d7a4ab8e2e42112763` | `38fbd0416464e53078bc4acd43ef835e43bcf73cf74a3ab8f3b508fb3f7725b3` |
| **`TF_V11ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS 区（V3R v5.1） | `d90ce8f48082a1aad7d8c6a30fa548d2` | `9885daa11e6f1e8d5864ae29c5d3dc074c7c6701780fa762afccd52ca566ffc2` |
| **`TF_V11ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（V1.1 原厂 ME + V3R `_DEF`） | `e7b41db6626bd1c5ce944124af204999` | `0c89c030931ac9ae3999418a870778b729683a1c5c7b56013a4466cbcbafb6e0` |
| **`TF_V11ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（V3R `_DEF`，老显卡兼容） | `f4f1a92fe5a892ed73cbb072c813999e` | `0b36cce97f49756ea9706b5c0f4100e5e8217ac697e8e08dbdfab5ea4971229e` |
| [`bak/HNX99TF_200525_original_E5C88C6F.bin`](bak/HNX99TF_200525_original_E5C88C6F.bin) | `16,777,216` | 原厂 16MB 备份底包（`GHX99014`） | `64d9745d13d8a9197f8f63ec6c607f3c` | `7e9d25443d5955e990f5f24cd1e7288d82e6655eb9c0f9f8c1ec5851de6a1c5d` |

</details>
