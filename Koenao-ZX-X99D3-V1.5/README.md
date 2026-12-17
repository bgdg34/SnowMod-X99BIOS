# 科脑 KOENAO ZX-X99D3 V1.5（`KLX99117` 8MB 纯 BIOS 定制版）

> **适用主板**：科脑 KOENAO `ZX-X99D3 V1.5`（`$FID = KLX99117`，DDR3 四通道，**8 MB 纯 BIOS Region 底包**）
> **验证状态**：⚠️ 暂未实机测试（已完成完整固件结构、校验和、字库、`$SPF`/NVAR 四重默认值、`UEFIExtract` 与 `audit-ffs` 静态审计，尚待实机上电反馈）
> **快速入口**：[📦 下载一键刷写套件 (Koenao-ZX-X99D3-V1.5-flash-kit.zip)](https://github.com/snow930/SnowMod-X99BIOS/releases/download/Koenao-ZX-X99D3-V1.5/Koenao-ZX-X99D3-V1.5-flash-kit.zip) · [📄 原厂底包备份](bak/afuwin.rom) ｜ [English](README_EN.md)

基于科脑 `ZX-X99D3 V1.5` 原厂 8 MB 纯 BIOS Region 底包 [`bak/afuwin.rom`](bak/afuwin.rom)（`$FID = KLX99117`）深度定制。清理原机实时转储内残留的 1,606 条脏 NVRAM 记录，补回隐藏的内存时序菜单与 `800×600` 显示模式对齐，完整保留原厂原生 ReBAR 与 v5.1 三路负压鸡血。

> [!IMPORTANT]
> **8 MB 纯 BIOS Region 底包说明**：本板原厂底包仅为 8 MB 纯 BIOS Region（不含前 8 MB IFD/ME），因此本套件**仅提供 8 MB 镜像（`ZXD3V15ZH_8M.bin` / `ZXD3V15ZH_DEF_8M.bin`）与 `-bios` 刷写脚本**，完整保留主板原有 IFD/ME。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压（v5.1）**：内置 `A134C001` v5-C 鸡血引擎并应用 `PpmInitialize` 三点防覆写补丁（附 `A134S3Pei` XIP 驱动），支持 **核心（IA）/ 缓存（CLR）/ 系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），并同步 IFR PL1/PL2 与 PCU CSR 功耗墙；同时保留 E5 v4 `0x0406F1` 微码。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 `887` 字形 `SimSun 16px` 点阵字库，0 缺字、0 术语黑名单词，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原生 ReBAR 开箱即用**：经反汇编验证，原厂 `PciBus`（`69,216 B`）已内置原生 ReBAR（读取 `Setup[0x1D]` / `Setup[0x1E]`），保持零改动并在甜点版四重默认中同时启用，清 CMOS 后自动生效，**无需运行 `ReBarState.exe`**。
- 🔓 **解锁隐藏超频与内存菜单**：解除 `超频设置`（`0x03F0`）、`页面策略`（`0x007D`）、`内存训练`（`0x007E`）与 `XE 倍频限制`（`0x0381`）限制，并在 `内存设置`（`0x0004`）中插入 **`内存时序与电压手动调节`（`0x0081`）** 入口及 `$SPF` 全指针同步。
- 🛡️ **开箱甜点调优 + 双版选择**：将 `GraphicsConsole` 与 `CsmVideo` Mode 0 从 `640×480` 对齐为 `800×600`；清理 `FV[0]/FV[1]` 脏 NVRAM 为纯净单 `StdDefaults`；甜点版默认关闭 CSM、OpROM 统一为 UEFI、设 `C2` 禁用 `C3/C6` 与 `ASPM`；另提供 **`ZXD3V15ZH_DEF`** 原版默认伴随版，兼容 **老显卡 / 无 GOP 显卡**。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **未实机测试提醒 & 严格核对硬件批次**：本固件 **⚠️ 暂未实机测试**（已完成全部校验和、LZMA 流、点阵字库、四重默认存储与 `UEFIExtract` / `audit-ffs` 静态审计，尚待实机反馈）。刷前请确认主板为 **科脑 `ZX-X99D3 V1.5`（`$FID = KLX99117`，DDR3）**！本套件仅含 8 MB BIOS 区镜像（`ZXD3V15ZH_8M.bin` / `ZXD3V15ZH_DEF_8M.bin`），**严禁与 `ZX-X99D3 V2.0 (JX9D3205 / X99D3201)` 或鹰捷 `ZX-X99D3M V2.1 (9D3MR202)` 混刷**！
> 2. **刷写时选 `[1]` 还是 `[2]`？**：
>    - **`[1]` 甜点默认版（`ZXD3V15ZH_8M.bin`，现代 UEFI 显卡推荐）**：默认关闭 CSM、开启 Above 4G 与原生 ReBAR，并启用鸡血/C-State/ASPM 调优。
>    - **`[2]` 原版默认版（`ZXD3V15ZH_DEF_8M.bin`，老显卡 / 矿卡兼容）**：保留全部魔改功能及中英对照菜单，仅将四重默认存储恢复为原厂默认（开启 CSM、关闭 Above 4G/ReBAR），**专为关闭 CSM 黑屏的老显卡 / 无 GOP 显卡准备**。
> 3. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入 BIOS
- **Windows 推荐（仅刷 8 MB BIOS 区）**：解压到纯英文短路径（如 `C:\ZXD3V15\`），右键 **`FLASH_WINDOWS_ZXD3V15_BIOS_ONLY.bat`** → **以管理员身份运行**，按提示选择 `1` 或 `2` 并确认 `Y`；DOS 启动盘环境可用 `X_ZXD3V15_BIOS_ONLY.bat`（`-bios`）。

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

1. **8 MB 纯 BIOS 基座、显示模式对齐与 SnowMod 品牌印记**
   - 原厂底包为 8 MB 纯 BIOS Region（[`bak/afuwin.rom`](bak/afuwin.rom)，`$FID = KLX99117`）；完整保留原机静态 SMBIOS (`DAF4BF89`)、SIO 驱动与原厂原生 `PciBus` (`3C1DE39F`)。
   - `GraphicsConsole` (`43E7ABDD` @ `0x1FCC`) 与 `CsmVideo` (`29CF55F8` @ `0xADC`) Mode 0 从非标准 `640×480` 补丁对齐为 `800×600`。
   - `AMITSE.efi` (`B1DA0ADF`) 顶/底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum）；注入 `SnowModBrandDxe` (`5A90D301`, `SnowMod-ZXD3V15-v5.1`) 更新 SMBIOS Type 0/1/2 Str 3/11（保留 Type 2 Str 1/2）。
2. **`A134C001` v5-C + `PpmInitialize` 三点防覆写 + `A134S3Pei`**
   - 针对本板 `IntelSetup`（总长 `0x17CA`）注入 `A134C001` v5-C（`VariableWrite AND CpuCsrAccess` 小端序 DEPEX）。
   - `PpmInitialize` (`3FFCAE95`, `sigB` 15,008 B) 精确命中并修补 3 处防覆写与锁死点（重算 PE CheckSum）；在 `FV[2]` VTF 前注入 `A134S3Pei`（`ImageBase=0xFFEC9398`；因原厂 `Setup` IFR `ACPI Sleep State` 仅开放 `Suspend Disabled`，`Setup[0x0A]` 保持 `0`）。
3. **原厂原生 ReBAR + IFR 解锁与 `$SPF` 同步 + 脏 NVRAM 清理**
   - 保留原厂原生 ReBAR `PciBus`（`Setup[0x1D]` / `Setup[0x1E]`）并默认开启。
   - 解锁 `0x03F0`、`0x007D`、`0x007E`、`0x0381`，在 `Form 0x0004` 插入 15 字节 `EFI_IFR_REF`（`QID=0x2852`）打开 **`0x0081`**（自动扩容 `Platform` `.rsrc` 并平移 `.reloc`），同步 `$SPF` `IfrInfo`、`CONTROL_INFO` 与 `PageParentID`。
   - 将原机实时转储 `FV[0]` (590 NVAR) + `FV[1]` (1016 NVAR) 重建为纯净单 `StdDefaults` 激活 `FV[0]` 并擦除 `FV[1]` 为全 `0xFF`，同步四重默认存储（含反向 `Overclocking Lock = 1` 与 `OpROM=UEFI`）。
4. **精准微码清理**
   - 移除 `0x000306F2 rev 0x43`，保留 `0x0306F0`、`0x0306F1`、`0x0406F0` 与 **E5 v4 `0x0406F1 rev 0x0B000036`**、`MPDT` 与 `FIT`。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Koenao-ZX-X99D3-V1.5/
├─ ZXD3V15ZH_8M.bin                      # 甜点版 8MB 纯 BIOS 区（Windows/DOS -bios 刷写）
├─ ZXD3V15ZH_DEF_8M.bin                  # 原版默认版 8MB 纯 BIOS 区（老显卡/矿卡兼容）
├─ FLASH_WINDOWS_ZXD3V15_BIOS_ONLY.bat   # Windows 首选：提权 + 备份 + 8MB 校验 + -bios 刷写 + 回读校验
├─ X_ZXD3V15_BIOS_ONLY.bat               # DOS：备份 + fpt -f ZXD3V15ZH_8M.bin -bios
├─ WIN10_11_MCUPDATE_TOGGLE.bat           # Win10/11 微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md
└─ bak/
   └─ afuwin.rom                       # 原厂 8MB 纯 BIOS Region 底包（$FID = KLX99117）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`ZXD3V15ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS Region | `f38acf7856e94d544a003e21c0a30842` | `4fdb7728da2358e1e32e0365dd85d854f5707d39b3536add3359da8ada5d0e99` |
| **`ZXD3V15ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（老显卡兼容） | `7c7e301d37af108656992e4b80f57963` | `23bd811e67f50beb89626490e6cca90b4eb30cdebe5149898a6963695bed53b3` |
| [`bak/afuwin.rom`](bak/afuwin.rom) | `8,388,608` | 原厂 8MB 纯 BIOS 底包（`KLX99117`） | `e6755117c0bbc53cd78b2bf4d0d39e29` | `0a2648b508b18e7052a57a997ddcec4d330323fabe4895081a4b79037b12f11c` |

</details>
