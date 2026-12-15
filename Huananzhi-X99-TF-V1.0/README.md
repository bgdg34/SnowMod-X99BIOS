# 华南金牌 HUANANZHI X99-TF V1.0（`G3X99016` 定制版 BIOS）

> **适用主板**：华南金牌 HUANANZHI `X99-TF V1.0`（`$FID = G3X99016`，DDR4/DDR3（以实机插槽为准），非 C612 8 系桌面拆机桥 `ME 9.1.40.1000`，`2021-10-01`，`NCT5532D`）｜**验证状态**：⚠️ 暂未实机测试（欢迎刷入实测打卡反馈！）  
> **快速入口**：[📦 下载一键刷写套件](https://github.com/snow930/SnowMod-X99BIOS/releases/download/TFV10/Huananzhi-X99-TF-V1.0-flash-kit.zip) ｜ [English Version](README_EN.md)

基于 QQ 群华南 `X99-TF V1.0` 实机提取包 [`bak/tfjix30.bin`](bak/tfjix30.bin)（`$FID = G3X99016`，`2021-10-01`，DDR4/DDR3（以实机插槽为准），非 C612 8 系桌面拆机桥 `ME 9.1.40.1000`，`NCT5532D`）深度定制。彻底清除原机第三方 `XFMod`（`98171327`）并干净回填 `PAD`，修复 2021 年残缺的 `FIT[3]` / `FIT[4]`（`0xFFE8ADB0`，`FIT[4]` 清零为 `0xFF`），补齐 `Form 0x0081` 内存时序菜单与 `$SPF` 同步，并移植原生 ReBAR `PciBus`、启用 S3 唤醒恢复与 v5.1 三路独立负压鸡血。

---

## ✨ 刷完能带来什么？

- ⚡ **E5 v3 全核鸡血 + 三路独立降压 + S3 唤醒恢复（v5.1）**：内置 `A134C001` v5.1 鸡血/调压引擎（诊断变量 `Sm17CBA134D`）以及 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动，支持 **核心（IA）/ 缓存（CLR）/ 非核心系统代理（SA）** 三路独立 `[-]` 负压（`5–110 mV`），同步功耗墙与倍频调节；甜点版默认启用 S3 休眠唤醒恢复（`Setup[0x0A]=2`），`_DEF` 恢复原厂默认设置。
- 🌐 **专为玩家重构的中英对照与批注菜单**：左栏精简专业中文，右栏首行置顶 `[Original English Name]` 英文原名对照，关键项补充 `[本固件]` 实效批注；从零构建 **`898` 字形**（`103` 半角 + `795` 宽字形）`SimSun 16px` 点阵字库，0 缺字、0 术语黑名单命中，并定制 `SnowMod-X99BIOS` 顶底栏与 SMBIOS 品牌印记。
- 🚀 **原生 ReBAR 开箱即用（免外挂工具）**：移植自 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 的原生 ReBAR `PciBus` 驱动（`Setup=0x53`，绑定 `Above 4G Decoding = Setup[0x1E]`）；甜点版默认开启 `Above 4G` 与 `ReBAR` 并关闭 `CSM`，清 CMOS 后直接生效，**无需运行 `ReBarState.exe`**。
- 🧹 **基底净化与 FIT 修复**：将原机第三方 `XFMod`（`98171327`）干净清除并回填 `PAD`，修复 `2021` 年残缺的 `FIT[3]` / `FIT[4]`（`0xFFE8ADB0`，`FIT[4]` 清零 `0xFF`）；解锁隐藏超频/页面策略/内存训练/XE 倍频菜单，补齐 `Form 0x0081`（内存时序与电压手动调节）并同步 `$SPF` 的 `IfrInfo` / `CONTROL_INFO` / `PageParentID`。
- 🛡️ **开箱甜点调优 + 双版选择**：甜点版同步 `CPU C2` 封装限制、禁用 `C3/C6` 与 PCIe ASPM/L1、关闭快速开机自检中的内存测试项目；另提供 **`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`** 原版默认伴随版（保留原厂默认设置与 CSM 开启），兼容 **老显卡 / 无 GOP 显卡**。
- 🧬 **微码策略**：原厂 `tfjix30.bin` 中已移除 `0x0306F2`，本版完整保留 `0x0306F1`、`0x0406F0` 与 E5 v4 `0x0406F1`，兼顾 E5 v3 鸡血与 E5 v4 直插。
- 🛡️ **配套 Win11 防蓝屏微码开关**：附带微软签名级微码旁路脚本 `WIN11_MCUPDATE_TOGGLE.bat`，兼容 Win11 24H2 / 25H2。

---

## ⚠️ 刷前必看（4 条红线）

> [!CAUTION]
> 1. **未实机测试提醒 & 严格核对主板批次（严禁跨刷）**：本固件 **⚠️ 暂未实机测试**（已完成 FV/FFS 校验和、LZMA 流、字库、`$SPF`/NVRAM 默认值、`UEFIExtract` 与 `audit-ffs` 静态审计，尚待实机反馈）。**仅限华南金牌 HUANANZHI `X99-TF V1.0`（`$FID = G3X99016`，非 C612 8 系桌面拆机桥 `ME 9.1.40.1000`，DDR4/DDR3（以实机插槽为准））**；**严禁与华南 `X99-TF V2.0` / `X99-TF V3.0`（`C612` 南桥或不同板卡版本）混刷！** 首次刷写务必保留原厂备份；如刷后卡码/黑屏，请直接使用编程器整片写回 16MB 完整 `.ROM` 或原机备份（**严禁把 `_8M.bin` 夹写进 16MB 芯片**）。
> 2. **刷写前先选对版本（脚本会让你二选一）**：
>    - 选 **`[1]` 甜点默认版**（`TFV10ZH_8M.bin` / `TFV10ZH.ROM`）：显卡支持纯 UEFI/GOP 且系统盘为 GPT 分区，选这个**开箱即开原生 ReBAR 并启用 S3 唤醒恢复**。
>    - 选 **`[2]` 原版默认版**（`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`）：**老显卡、矿卡、无 GOP 显卡，或不确定自己显卡/系统支不支持纯 UEFI**，强烈选这个！全部魔改功能都在，仅将默认值恢复为原厂默认（保留原厂 CSM 开启与默认睡眠设置），**保证先安全亮机不黑屏**，进 BIOS 后再按需调整。
> 3. **优先只刷 8MB BIOS 区**：解压到**纯英文短路径**（例如 `C:\TFV10\`），优先运行 **`FLASH_WINDOWS_TFV10_BIOS_ONLY.bat`** 仅刷后 8MB，不动原厂前 8MB IFD/ME，风险最低且自带回读校验；如需整片 16MB 刷写可用 `FLASH_WINDOWS_TFV10_FULL.bat`，DOS 环境可引导进 FreeDOS 运行 `X_TFV10.bat`。
> 4. **避免中文 BIOS 乱码**：使用 `_DEF` 原版默认版或开启 CSM 时，**切勿在 `视频 (Video) = 传统模式 (Legacy)` 状态下直接开启 `大于 4G 地址解码`（Above 4G Decoding）**（会导致传统 VBE 初始化失败、回退 80×25 纯文本模式而满屏乱码）。现代 UEFI 显卡如需开启 4G/ReBAR，请直接刷甜点版并断电清 CMOS，或在 BIOS 内严格按顺序操作：**先将 `CSM → 视频` 改为 `UEFI` 保存重启 → 再禁用 `CSM` → 最后开启 `Above 4G` / `ReBAR`**；无 GOP 老卡/矿卡保持 `_DEF` 默认关闭 4G 即可。若已出现乱码，断电清 CMOS 即可恢复。

---

## 🚀 三步刷写与上手

### 第一步：一键刷入固件

1. 将目录解压到**纯英文短路径**（如 `C:\TFV10\`）。
2. 右键 **`FLASH_WINDOWS_TFV10_BIOS_ONLY.bat`** → **以管理员身份运行**（若 Windows 报驱动拦截，请先在 Windows 安全中心关闭“内核隔离 → 内存完整性”并重启）。
3. 按提示输入 **`1`**（甜点版）或 **`2`**（原版默认版），核对主板信息后输入 **`Y`**；脚本会先自动备份原 BIOS 并校验大小，再写入 8MB BIOS 区（FPT 提示时按 **`Y`**）并自动回读比对校验。
   * 如需整片 16MB 刷写可用 **`FLASH_WINDOWS_TFV10_FULL.bat`**；DOS 环境可引导进 FreeDOS 运行 **`X_TFV10.bat`**（不保留备份可用 `X_TFV10_NOBACKUP.bat`）；编程器救砖请整片写入 **`TFV10ZH.ROM`**（或 **`TFV10ZH_DEF.ROM`**）并断电清 CMOS。

### 第二步：清 CMOS 并按需调节降压

1. 刷完重启后**断电清一次 CMOS**（或进 BIOS 按 **`F3`** 加载优化默认值再按 **`F4`** 保存重启）。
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
2. 本版已内置移植的原生 ReBAR `PciBus`，**无需运行 `ReBarState.exe`**。重启电脑后在 CPU-Z / HWiNFO / GPU-Z 中确认全核鸡血、负压与 `Resizable BAR = Enabled`。

---

## ❓ 常见问题与回退

**Q：刷完开机黑屏或老显卡无画面显示怎么办？**  
A：甜点版默认关闭了 CSM（纯 UEFI）。如果您使用的是不支持 UEFI GOP 的老旧显卡/矿卡，请改刷 **`[2]` 原版默认版（`TFV10ZH_DEF_8M.bin` / `TFV10ZH_DEF.ROM`）**，或临时用带 GOP 的显卡进入 BIOS 开启 `CSM 兼容支持`。

**Q：进系统后 GPU-Z 显示 `Resizable BAR` 仍是 `Disabled` 怎么排查？**  
A：请依次检查：
1. 刷完后是否已清 CMOS 或按 `F3` 加载优化默认值并按 `F4` 保存；
2. BIOS 中 `大于 4G 地址解码` 与 `Resizable BAR 支持` 是否为启用、`CSM` 是否为禁用（本版无需运行 `ReBarState.exe`）；
3. 系统盘是否为 GPT 分区 + UEFI 启动模式，以及显卡硬件和驱动本身是否支持 ReBAR。

**Q：怎么回退到刷机前或官方原厂底包？**  
A：
* **退回刷机前备份**（最推荐）：在纯英文目录中用管理员终端执行 `fptw64.exe -f <脚本生成的原机备份文件> -bios`。
* **退回原厂 16MB 底包**：将 [`bak/tfjix30.bin`](bak/tfjix30.bin) 复制到当前目录后，管理员终端执行 `fptw64.exe -f tfjix30.bin`（或编程器整片写入）。
* **恢复 Win11 原版微码**：运行 **`WIN11_MCUPDATE_TOGGLE.bat`** 按 **`R`** 即可一键还原。

---

## 🔧 技术细节、文件清单与校验值（进阶参考）

<details>
<summary>⚙️ 点击展开：底层架构与魔改技术详情</summary>

基于 QQ 群华南 `X99-TF V1.0` 实机提取包 [`bak/tfjix30.bin`](bak/tfjix30.bin)（`$FID = G3X99016`，`2021-10-01`，DDR4/DDR3（以实机插槽为准），非 C612 8 系桌面拆机桥 `ME 9.1.40.1000`，`NCT5532D`）深度定制（已完成全部 FV/FFS 校验和、LZMA 流与内部节对齐、`UEFIExtract`、SimSun 16px 零缺字点阵、四重默认存储同步与 `audit-ffs` 静态审计）：

1. **原机提取包净化、残缺 FIT 修复与品牌印记**
   * 原厂基底为 16MB 完整镜像 `bak/tfjix30.bin`（`$FID = G3X99016`，`2021-10-01`，`ME 9.1.40.1000`）；
   * 将原机第三方 `XFMod`（`98171327`）干净剥离并回填为 `PAD`；修复 2021 年残缺的 `FIT[3]` / `FIT[4]`（`0xFFE8ADB0`，`FIT[4]` 清零为 `0xFF`）；
   * `AMITSE` 顶/底栏更新为 `SnowMod-X99BIOS`（重算 PE CheckSum），注入 `SnowModBrandDxe`（`SnowMod-TFV10-v5.1`）更新品牌与 SMBIOS 信息（产品名 `X99-TF V1.0 (SnowMod-X99BIOS)`，版本 `V1.0 / SnowMod-v5.1`）。
2. **`A134C001` v5.1 + `A134S3Pei` S3 唤醒恢复 + `IntelSetup` 适配**
   * 针对本板 `IntelSetup`（总长 **`0x17CB`**，诊断变量 `Sm17CBA134D`）注入 `A134C001` v5.1，支持全核睿频解锁与 IA / CLR / SA 三路独立 `[-]` 负压（`5–110 mV`），并同步 PL1/PL2 与 PCU CSR 功耗墙；
   * 注入 32 位 XIP `A134S3Pei` 驱动，甜点版启用 S3 休眠唤醒恢复（`Setup[0x0A]=2`），`_DEF` 恢复原厂默认设置；`has_s3_option=true`。
3. **移植原生 ReBAR `PciBus` + `Form 0x0081` 解锁与 `$SPF` 同步**
   * 移植 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 的原生 ReBAR `PciBus`（`Setup=0x53`，绑定 `Above 4G Decoding @ Setup[0x1E]`）；四重默认存储同步启用 `Above 4G` / `ReBAR`、禁用 `CSM`、OpROM 统一为 UEFI，清 CMOS 后无需 `ReBarState.exe`；
   * 解锁隐藏超频/页面策略/内存训练/XE 倍频菜单；补齐 `Form 0x0081`（内存时序与电压手动调节）并同步 `$SPF` 的 `IfrInfo`、`CONTROL_INFO` 与 `PageParentID`；
   * 同步 `FV[0] StdDefaults`、`9221315B`、`$SPF` 与 `Setup/Platform IFR` 四重默认存储；甜点版同步 `CPU C2` 限制、禁用 `C3/C6` 与 PCIe ASPM/L1，`_DEF` 恢复原厂默认设置。
4. **中英对照菜单与 SimSun 16px 点阵字库**
   * 完整汉化 `AMITSE`、`Setup`、`Platform` 菜单，保留 `x-UEFI-AMI` 语言包原样；右栏帮助首行保留 `[Original English Name]` 并补充 `[本固件]` 批注与 `[Above 4G Decoding]` 防乱码提示；
   * 从零构建 **`898` 字形**（`103` 半角 + `795` 宽字形）`SimSun 16px` 1bpp `SimpleFont` 点阵字库；验证结果：`Modified FV[1] (0x880000..0xd90000): 206 FFS checksums & 197 LZMA streams OK`，`SimpleFont coverage: 898 glyphs (103 narrow + 795 wide), missing_glyphs=0`，术语黑名单命中 `0`，格式符 100% 保留，所有非目标区域与原厂逐字节一致。
5. **微码策略**
   * 原厂 `tfjix30.bin` 中已移除 `0x0306F2`，本版完整保留 `0x0306F1 (rev=0x80000013)`、`0x0406F0 (rev=0x14)` 与 E5 v4 `0x0406F1 (rev=0xB000038)`，兼容 E5 v3 鸡血与 E5 v4 直插。

</details>

<details>
<summary>📦 点击展开：目录文件清单与 MD5 / SHA-256 校验值</summary>

```text
Huananzhi-X99-TF-V1.0/
├─ TFV10ZH.ROM                            # 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区）
├─ TFV10ZH_8M.bin                         # 甜点版 8MB 纯 BIOS 区（不动前 8MB IFD/ME）
├─ TFV10ZH_DEF.ROM                        # 原版默认版 16MB 完整镜像（保留原厂默认，老显卡兼容）
├─ TFV10ZH_DEF_8M.bin                     # 原版默认版 8MB 纯 BIOS 区（保留原厂默认，老显卡兼容）
├─ FLASH_WINDOWS_TFV10_BIOS_ONLY.bat      # Windows 首选：提权 + 备份 + 仅刷 8MB BIOS 区 + 回读校验
├─ FLASH_WINDOWS_TFV10_FULL.bat           # Windows 备用：提权 + 备份 + 16MB 整片刷写
├─ X_TFV10.bat / X_TFV10_NOBACKUP.bat     # DOS：16MB 整片刷写脚本
├─ WIN11_MCUPDATE_TOGGLE.bat              # Win11 24H2/25H2 微软签名微码旁路开关
├─ fpt.exe / fptw64.exe / fparts.txt / idrvdll32e.DLL / pmxdll32e.DLL
├─ README.md / README_EN.md               # 中英文说明文档
└─ bak/
   └─ tfjix30.bin                          # OEM 原厂 16MB 底包（$FID = G3X99016，2021-10-01）
```

| 文件 | 大小 (Bytes) | 说明 | MD5 | SHA-256 |
|---|---:|---|---|---|
| **`TFV10ZH_8M.bin`** | `8,388,608` | 甜点版 8MB 纯 BIOS 区（Windows `-bios` 首选） | `E46D0EF00C00D767440043B346825410` | `F2BF5BB8520DFA60FB5A3FC208E4396578CD10F61F63CB68FEB5B8E9D1C25301` |
| **`TFV10ZH_DEF_8M.bin`** | `8,388,608` | 原版默认版 8MB 纯 BIOS 区（保留原厂默认设置，老显卡/无 GOP 兼容） | `DB5DEDBFBBD7C595F51BFDB0A9C54EA3` | `44BF406B005F928CF41A05F6C273597CA1474644DD2ABF7F7BEE0EB924599AF2` |
| **`TFV10ZH.ROM`** | `16,777,216` | 魔改 16MB 完整镜像（原厂 IFD/ME + 魔改 BIOS 区） | `EFF8F841D7DFF1AA2304BE97C8D02F2B` | `18ABF0271CBA86A39097A0A831A6AAF83BA10BAFB93C4000B868AF8B0E93172B` |
| **`TFV10ZH_DEF.ROM`** | `16,777,216` | 原版默认版 16MB 完整镜像（保留原厂默认设置，老显卡兼容） | `785922509E203CC89217202C99AEC477` | `019E4F33C2BC76804DE97E792479B6762472EE042DDE0E7E8A33F6B6970D585E` |
| [`bak/tfjix30.bin`](bak/tfjix30.bin) | `16,777,216` | 原厂 16MB 底包（`$FID = G3X99016`，`2021-10-01`） | `9ABE039FA76410561C410122F502F2E4` | `BCBD7594CA66F4D18D26A1D2980F238ACAFEDB8E2ED646DCBAA0E5D2297EE7AC` |

</details>
