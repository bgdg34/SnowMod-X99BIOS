# 精粤 JGINYUE X99 TITANIUM D4 大板 V1.21（定制版 BIOS）

> **适用主板**：精粤 JGINYUE X99 TITANIUM D4 大板 V1.21（单路 LGA2011-3 DDR4，桌面 8 系芯片组 ME，`$FID = X99H8816`，`2023-12-06` 原厂还原底包，16 MB SPI Flash） ｜ **验证状态**：⚠️ 暂未实机测试
> **快速入口**：[📥 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/X99-TITANIUM-D4-V1.21/X99-TITANIUM-D4-V1.21-flash-kit.zip) ｜ [English](README_EN.md)

基于精粤官网 **X99 TITANIUM D4 大板 V1.21** 套件（`2024-05-08` 包内 `1.bios还原U盘自动刷` 原厂还原底包 [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin)，`$FID = X99H8816`，SMBIOS `Intel / JGINYUE X99 TITANIUM D4`，`12/06/2023`）深度定制，完整保留原厂 IFD/ME、SMBIOS/DMI 硬件标识与板载硬件驱动；提供中英对照与批注菜单、`A134C001` v5.1 全动态鸡血与三路负压、功耗墙解耦、S3 唤醒恢复与原厂原生 Resizable BAR。

---

## ✨ 刷完能带来什么？

- **专为玩家重构的中英对照与批注菜单**：基于原厂英文 `AMITSE`、`Setup` 与 `Platform` 汉化，右栏帮助置顶 `[Original English Name]` 英文原名对照与 **`[本固件]`** 实效批注；嵌入同源 `SimSun 16px` 点阵字库（`103` 窄 + `786` 宽，共 `889` 字形），**0 缺字**、无空白点阵。
- **全动态 E5 v3 鸡血 + IA/CLR/SA 三路负压 & 功耗墙解耦**：内置 `A134C001` v5.1 主引擎（适配本板 `0x17A4` `IntelSetup` 结构）与 `A134S3Pei` S3 唤醒恢复驱动，支持核心（IA）、环形总线（CLR）与系统代理（SA）三路 `5–110 mV` 独立负压，并解耦 `PpmInitialize` 覆写使 PL1/PL2（默认 `Auto` 按出厂熔丝 TDP 运行，手动上限 `300W/350W`）可按菜单生效；插 E5 v4 自动跳过倍频解锁并保留调压。
- **原厂原生 Resizable BAR 开箱即用（免工具）**：启用大板官方原厂 `PciBus`（`69,440 B`）原生 PCIe ExtCap `0x15` ReBAR 支持（`Setup[0x34] Above 4G` + `Setup[0x35] Re-Size BAR`）；甜点版默认开启 `Above 4G Decoding`、`Re-Size BAR Support` 与 `UEFI OpROM` 并关闭 `CSM`，无需运行 `ReBarState.exe`。
- **微码精简 + 隐藏菜单解锁与稳定调优**：仅移除 `17088572` 实微码区内的 `0x306F2`（保留 E5 v4 `0x0406F1` rev `0xB00002E` 与 `MPDT`，同步更新 `FIT`）；解锁 `OverClocking Feature`、`Page Policy`、`Memory Training`、`XE Ratio Limit` 与 `Memory Timings & Voltage Override`；甜点版默认开启超频、封装 `C2`、禁用 `C3`/`C6`/`DMI ASPM`/`PCIe RP L1 Substates`/`MemTest`。
- **Win10/11 微码安全旁路**：配套 `WIN10_11_MCUPDATE_TOGGLE.bat`，采用微软原厂 WHQL 签名文件占位替代。

---

## ⚠️ 刷前必看

> [!CAUTION]
> 1. **严格核对版本，严禁与共 `$FID` 的其他精粤板混刷**：`$FID = X99H8816` 为精粤部分 8 系/9 系桌面南桥公版共用代号。本固件仅适用 **精粤 X99 TITANIUM D4 大板 V1.21（DDR4，`12/06/2023` 原生 ReBAR 底包，16 MB SPI Flash）**，**严禁刷入 DDR3 的 `X99M-H D3` 或 `X99-TI D3/D4 PLUS`（`J99TI302`）**！本版已完成全部静态与容器/对齐/字库校验，**暂未在真实 X99 TITANIUM D4 大板 V1.21 实机测试**，请务必先做好备份。
> 2. **按显卡选择 `[1]` 或 `[2]`**：
>    - 现代支持 UEFI GOP 的显卡 + GPT 系统盘请选 **`[1]` 甜点默认版**（`TID4ZH_8M.bin`，默认关 CSM、开 Above 4G/原生 ReBAR）；
>    - 老显卡、无 GOP 亮机卡或 MBR 引导，请选 **`[2]` 原版默认版**（`TID4ZH_DEF_8M.bin`，保留全部魔改功能与菜单解锁但四重默认恢复原厂设置）。
> 3. **强烈推荐仅刷 8 MB BIOS 区**：优先运行 **`FLASH_WINDOWS_TID4_BIOS_ONLY.bat`**（自动备份原片至 `BACKUP_BIOS_PRE_TID4.BIN`、8MB 硬拦截与 `SHA256` 回读校验）。编程器夹子刷写时必须整片写入 16 MB `.ROM`（严禁夹写 `_8M.bin`）。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第 1 步：一键刷入（Windows）

1. 将解压后的目录放到**纯英文短路径**下（例如 `D:\TID4\`）。
2. 右键 **`FLASH_WINDOWS_TID4_BIOS_ONLY.bat`** → **以管理员身份运行**（自动备份 `BACKUP_BIOS_PRE_TID4.BIN` 并校验 `8,388,608` 字节）。
3. 输入 **`1`**（甜点版 `TID4ZH_8M.bin`）或 **`2`**（原版默认版 `TID4ZH_DEF_8M.bin`），FPT 提示确认时按 **`Y`**。

> **备用方式**：完整 16 MB 刷写可运行 **`FLASH_WINDOWS_TID4_FULL.bat`**；DOS/FreeDOS 下运行 **`X_TID4.bat`**。

### 第 2 步：清 CMOS & 按需调降压

1. 刷写完成后关机断电清一次 CMOS，或进 BIOS 按 `F3` 加载优化默认值再按 `F4` 保存重启。
2. 进入 **`Intel 平台设置 → 超频设置`** 按需微调（默认 `0 mV` 起步）：
   - `超频功能总开关 = 启用`（甜点版已默认）、`核心/环形总线/非核心电压偏移` 建议从 `-50 mV` / `-35 mV` / `-20 mV` 起步，**`偏移符号` 必须选 `[-]`**；
   - `CPU C 状态控制` 已默认设为 `C2 状态` / `C3 禁用` / `C6 禁用`。

> [!CAUTION]
> **⚡ v5.1 供电与散热安全警告（必读）**：`v5.1` 默认 `PL1 / PL2` 与原厂一致为 **`Auto`**（即 **CPU 出厂熔丝 TDP** `1.0x / 1.2x`），`长期功耗时间窗口 (PL1 Tau)` **默认 `1s`**。**若单烤 FPU / AVX2 想跑出更高频率，需要在 BIOS 中同时手动修改功率（PL1 / PL2 瓦数）和拉长时间窗口（如设为 `56s`）**；**供电散热较弱或 MOS 管老化的 X99 主板，严禁盲目拉长时间窗口或关闭 SVID 通信长时间烤机，否则有烧供电风险！**

### 第 3 步：Win10/11 微码开关（仅 E5 v3 鸡血需要）

- E5 v4 / Linux 用户跳过；Windows 10/11（含 24H2/25H2）用户以管理员身份运行 **`WIN10_11_MCUPDATE_TOGGLE.bat`** 按 **`Y`** 启用微软签名旁路。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与校验值</summary>

1. **驱动与偏移适配（`A134C001` v5.1 + `A134S3Pei`）**：
   - `IntelSetup` `0x17A4` 字节（`OC_FEATURE=0x15F8`、`CORE_MV=0x161E`、`CLR_MV=0x1659`、`SA_MV=0x165E`），诊断变量 `Tid4A134Dig`；`FV[2]` 注入 32 位 XIP `A134S3Pei`；`PpmInitialize` (`3FFCAE95`, `15,008 B` `sigB`) 应用 3 点补丁并保留外层 `0x13 DXE_DEPEX`。
2. **微码清理与品牌印记**：
   - 从 `FV[2]` 实微码 `17088572` 移除 `0x306F2` rev `0x3D`（`0x8400` B），保留 E5 v4 `0x0406F1`（rev `0xB00002E`）与 `MPDT`，更新 `FIT`；`AMITSE` 顶底栏与开机热键（`<DEL> / <ESC>`）原位更新；注入 `SnowModBrandDxe`（`SnowMod-TID4-v5.1`，保留原厂 Type 2 `Intel / JGINYUE X99 TITANIUM D4`）。

| 文件 | 大小 (Bytes) | MD5 | SHA-256 |
|---|---:|---|---|
| **`TID4ZH_8M.bin`** | 8,388,608 | `8e09cf068508e6f383e0bbdb4ccbd1f5` | `19e9acde036314c50be7565345794cbfbd5d8b82f7dabc4d1fc5bf137e35ff94` |
| **`TID4ZH_DEF_8M.bin`** | 8,388,608 | `a0b68a600f232bcd7868c4b93c42b353` | `057bba068ed5f1d9ab7bbdde5cc657b389a6d8aa8544fb2cbda9cf19ae42522d` |
| **`TID4ZH.ROM`** | 16,777,216 | `9f99373305c53789d23764c0c748575b` | `d438639f87f32cd8432b8fe38fb109decd42e04829ac0f7502f286c3aa9d54cb` |
| **`TID4ZH_DEF.ROM`** | 16,777,216 | `3144c2e69ac3bc690d152d7b595a5d11` | `c1cb38d985b579076e15ccc1c63159730d979789d974870c0e3bb8b465bf9753` |
| [`bak/JGINYUE_X99M.bin`](bak/JGINYUE_X99M.bin) | 16,777,216 | `769c5792ff5e319c2c0bbe93803d9842` | `3baa38e3d705a8bbcf7ec036f269aea40fc894ea42d95e2ba1ff9b36fd15d9f5` |
| `fparts.txt` | 9,857 | `98e6115a9af61d0e3ccbd4d92bad7177` | `85692f7cfe2488c15329660461bc79991288ca917df36703d08e972ac11cf9f` |
| `fpt.exe` | 688,816 | `ba1f937958ddf06165b5323332b86414` | `96f4785b1488b9b2dbe7a33aa32fcadceb79ef7f28d0296bb183355fc002598b` |
| `fptw64.exe` | 1,325,016 | `7ca20261da7995b382c11a15b2171553` | `b7e942e903f5f6bba84c3e9294edc8cc097c1173ca249a41a4cca1ab9e15a697` |
| `idrvdll32e.DLL` | 61,952 | `daf7e1330087bf1093bd307a4bffd36f` | `65a34921ede066338d9717ddfa134b54294bb81509d40061d2f4bc441fc392c5` |
| `pmxdll32e.DLL` | 114,176 | `1891b27af49e866e290a0441c7dc00e9` | `1882c65036142fee6b89042e2b7bf383aaa8e151b65942f5b74c03ab5cc4e5f9` |

</details>
