# 更新记录（Changelog）

> English version: [CHANGELOG_EN.md](CHANGELOG_EN.md) ｜ 官网门户：[更新公告 ↗](https://snow930.github.io/changelog/) ｜ 固件基线：[全仓收敛审计矩阵](docs/CONVERGENCE_MATRIX.md)

由于本仓库各主板的一键刷写套件（`*-flash-kit.zip`）会在对应 Release Tag 下就地更新，本文件按时间倒序记录各阶段的**新增主板**、**核心固件修复与改进**、**验证状态变化**，以及**老用户是否需要重刷**的建议。

---

## 2026-12-16

### 🆕 批量新增 3 款主板适配（Issue #42 / #55 / #57，全仓扩至 69 款）

* **新增主板（均为 `SnowMod v5.1`、`A134C001 v5.1`、`PpmInitialize` 3 点补丁、`A134S3Pei`、原厂原生 `PciBus` ReBAR、隐藏菜单解锁、4 重默认同步、`SimSun 16px` 0 缺字汉化（`T8V70EN*` 保留原厂纯英文界面与字库）与 `_DEF` 原版默认伴随版）**：
  * **[华南金牌 X99-T8 V7.0](Huananzhi-X99-T8-V7.0/README.md)**（Issue #42，`$FID = HN368206` · `2026-09-11` DDR3 · 非 C612 8 系桥 `ME 9.1.40.1000` 家族 · `NCT6796D` · 清理 `FV[0]`/`FV[1]` 脏 NVAR · 甜点版启用 `S3` 与 `Other PCI devices = UEFI` · **同包额外提供纯英文界面伴随版 `T8V70EN*` / `[1/2/3/4]` 交互四选一**）；
  * **[精粤 X99-8D4/2.5G 双路大板 V1.41](Jingyue-X99-8D4-2.5G-V1.41/README.md)**（Issue #55，`$FID = J9984402` · `2024-09-19` DDR4 8 槽双路 · 正统 C612 服务器南桥 `SPS` · `NCT5532D` · 基于官方“量产BIOS”清洁重构 · `0x306F2` 精简 + `MPDT`/`FIT` 维护 · `Jy8d4MpAll` 双路同步 · 原厂 `Setup` 无 S3 选项）；
  * **[巨械师 X99-V9S](Juxieshi-X99-V9S/README.md)**（Issue #57，`$FID = G796K010` · `2025-09-05` DDR4 · 非 C612 8 系桥 `ME 9.1.40.1000` 家族 · 清理 `FV[0]`/`FV[1]` 脏 NVAR · `0x306F2` 精简 + `MPDT`/`FIT` 维护 · S3 保活）。

## 2026-12-15

### 🐛 劲鲨 `Jingsha-X99-D8I-PLUS` `v5.4`：补全 FV1 NVRAM 默认值链尾同步

* **劲鲨 `Jingsha-X99-D8I-PLUS` `v5.4`**（[说明](Jingsha-X99-D8I-PLUS/README.md)）：修复 v5.3 的 NVRAM 默认值同步缺口——`FV[1]` 的 `Setup`（5 B）/ `IntelSetup`（25 B）链尾仍是原厂值（`CSM=Enabled`、`Above4G=Disabled`、`Video=Legacy`），而 `FV[0]` 与两份 `StdDefaults` 已是甜点值，导致「恢复默认能出启动项、改设置保存重启后又消失」；`v5.4` 已把 `FV[1]` 两个链尾同步为各自 `StdDefaults`（`_DEF` 版为原厂默认）并同步 `SnowMod-JSD8I-v5.4` 版本串 / 日期 `12/15/2026`，16MB+8MB 共 4 个镜像重建。**旧 v5.3 用户建议重刷 v5.4 并清 CMOS。**（待实机反馈）

### 🆕 批量新增 2 款华南双路 C612 主板适配（全仓扩至 66 款）

* **新增主板（均为 `SnowMod v5.1`、`A134C001 v5.1` + `*MpAll` 双路全同步、`PpmInitialize` 3 点补丁、`A134S3Pei`、移植 `X99-F8D V2.0` 原生 `PciBus` ReBAR、`0x306F2` 微码精简与 `FIT`/`MPDT` 维护、补回 `Form 0x0081` + `$SPF` 同步、保留 WOL、内置 `SimSun 16px` 921 字形 0 缺字汉化与 `_DEF` 伴随版）**：
  * **[华南金牌 X99-F8D PLUS V1.2 双路](Huananzhi-X99-F8D-PLUS-V1.2/README.md)**（`$FID = X9F8P003` · `2022-12-10` DDR4 · C612 `SPS 3.1.3.72` · 双 Realtek 千兆网卡 · `F8dp12MpAll` · 原厂已启用 S3）；
  * **[华南金牌 X99-T8D V2.4 双路](Huananzhi-X99-T8D-V2.4/README.md)**（`$FID = X9T8D003` · `2022-07-12` DDR3 · C612 `SPS 3.1.3.72` · 扩容 `Platform` `.rsrc` 补回 `0x0081` · 甜点版默认启用 S3 · `T8d24MpAll`）。

### 🆕 批量新增 4 款移植原生 ReBAR 单路主板适配（全仓扩至 64 款）

* **新增主板（均为 `SnowMod v5.1`、`capstone` 反汇编重定位移植 `X99-TF V3R` 原生 `PciBus` ReBAR、`0x306F2` 微码精简与 `MPDT`/`FIT` 维护、`PpmInitialize` 3 点补丁、`A134S3Pei`、`SimSun 16px` 0 缺字汉化与 `_DEF` 原版默认伴随版）**：
  * **[火神革命 X99-S680](HSGM-X99-S680/README.md)**（`$FID = FLX99011` · `2022-05-07` DDR3 · 非 C612 ME `9.1.37.1002` · 清理脏 NVAR、`Setup=0x72` 原生 ReBAR + S3 保活）；
  * **[科脑 ZX-X99D3T V1.01](Koenao-ZX-X99D3T-V1.01/README.md)**（`$FID = X993T001` · `2020-07-02` DDR3 · 非 C612 ME `9.1.37.1002` · 清理脏 NVAR、`640×480 → 800×600` 对齐、补回 `0x0081`、原厂无 S3）；
  * **[科脑 ZX-X99D3 V1.2](Koenao-ZX-X99D3-V1.2/README.md)**（`$FID = KLX99109` · `2020-12-23` DDR3 · **仅 8MB 纯 BIOS 区 `-bios` 刷写** · 清理脏 NVAR、`800×600` 对齐、扩容 `Platform` `.rsrc` 补回 `0x0081`、原厂无 S3）；
  * **[华南金牌 X99-TF V1.0](Huananzhi-X99-TF-V1.0/README.md)**（`$FID = G3X99016` · `2021-10-01` · QQ 群 `tfjix30.bin` · 清理第三方 `XFMod` 并修复 2021 年残缺 `FIT[3]`/`FIT[4]`、补回 `0x0081`、S3 保活）。

### 🆕 批量新增 6 款原生 ReBAR 单路主板适配（全仓扩至 60 款）

* **新增主板（均为 `SnowMod v5.1` 原厂原生 `PciBus` ReBAR、`0x306F2` 微码精简 + `MPDT`/`FIT` 维护、`PpmInitialize` 3 点补丁、`FV_MAIN` 零挪动 `PAD` 封装、`SimSun 16px` 0 缺字汉化与 `_DEF` 原版默认伴随版）**：
  * **[精粤 X99M-PLUS D3 V5.1](Jingyue-X99M-PLUS-D3-V5.1/README.md)**（`$FID = X9MP2014` · `2024-01-17` DDR3 · 非 C612 ME `9.1.30.1008` · 与 DDR4 版 `D4-V5.X` 共享 `$FID`，独立目录并保留 D3 SMBIOS/严禁混刷警示；原厂无 S3 模块）；
  * **[昂迅 X99-DS4 V1.6](Angxun-X99-DS4-V1.6/README.md)**（`$FID = X9DS4006` · `2025-11-17` DDR4 · ME `9.1.30.1008` + `A134S3Pei`）；
  * **[昂迅 X99-DS3 V4.0](Angxun-X99-DS3-V4.0/README.md)**（`$FID = X9DS3009` · `2026-06-30` DDR3 · ME `9.1.30.1008` + `A134S3Pei`）；
  * **[精粤 X99M-PLUS V1.0](Jingyue-X99M-PLUS-V1.0/README.md)**（`$FID = X9MPS002` · `2023-11-27` · C612 服务器南桥 `SPS 3.1.3.72` + `A134S3Pei`）；
  * **[巨械师 X99-K9-D3 V1.0](Juxieshi-X99-K9-D3/README.md)**（`$FID = X9XK9007` · `2023-12-25` DDR3 · C612 `SPS 3.1.3.72` + `A134S3Pei`）；
  * **[华南金牌 X99-4MT PLUS V1.0](Huananzhi-X99-4MT-PLUS-V1.0/README.md)**（`$FID = X94TP001` · `2024-12-26` DDR3 · C612 `SPS 3.1.3.72` + `A134S3Pei`）。

### ✅ 社区实测同步：华南金牌 `Huananzhi-X99-BD3` 晋级 `✅ 社区已实测`

* **华南金牌 `Huananzhi-X99-BD3` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-BD3/README.md)）：GitHub 玩家 [zhenghwen04](https://github.com/snow930/SnowMod-X99BIOS/discussions/28) 实测打卡（`2666v3` + DDR3 1600 16GB×4 + GTX 1080，Win10 专业版 UEFI，甜点默认版）：正常点亮，全核 3.5 GHz，IA -70 mV / CLR -20 mV / SA 0 mV；GPU-Z Resizable BAR 未开启（GTX 1080 属显卡自身不支持）。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### 🐛 科脑 `Koenao-X99-EV3-V1.23` `v5.3` 隐藏电源管理菜单全解锁 & 甜点默认 `电源技术 = 自定义`（Issue #2 后续）

* **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)）：
  * **`Platform` IFR 9 处原位解锁（零 IFR 长度变化，`$SPF` 指针保持有效）**：解锁 `XE 倍频限制` 全部 1–24 核倍频限制、`CPU - 高级电源管理调优` 6 个子菜单（含 `配置 PowerCTL_MSR` 与 `配置 PP0_CURT_CFG_CTRL_MSR`，MSR `0x601` 电流限制输入 `2048` 即不限制 ICC）、`CPU C 状态控制` / `CPU T 状态控制`、`CPU C 状态` 开关与 `增强停机状态 (C1E)`、`CPU 温控管理`、`CPU 电源管理调优`、`Filter Pll` / `Adjust Pll` / `Change PllTrim` / `TJ-Max offset` / `SfrTrim`、`Uncore (SA 电压)` 与 `SVID/FIVR`；
  * **甜点版四重默认存储同步 `电源技术 = 自定义 (2)`**：`IntelSetup[0x135A]` 在 `Platform` IFR（`OneOfOption Value=2 Default`）、`FV[0]/FV[1] StdDefaults` 及活跃 `FV[1] IntelSetup` 尾节点、`9221315B` 与 `AMITSE $SPF`（`DefaultId=0`）四处同步为 `2`（`MfgDefault` 保持 `1`）；`EV3V123ZH_DEF` 保持原厂默认 `1`（节能）；
  * **版本递增至 `SnowMod-EV3-V123-v5.3`**（`12/15/2026`）：重算 `Platform` / `SnowModBrandDxe` PE CheckSum，重封 `Platform`、`9221315B` 与 `$SPF` LZMA 节（精确解压长度 + `Attributes & 0x01`，保留 `Platform` 外层 `0x13 DXE_DEPEX` 与 `$SPF` 内层 `0x18 + 0x15` 封装）；`$SPF` 扩容采用 `FV[2]` 零挪动原地 `PAD (0xF0)` + 尾部追加，未移动任何原厂 FFS 模块；同步更新 4 个镜像哈希与中英文文档；
  * **旧版 `v5.2` 用户建议重刷并清 CMOS**（`EV3V123ZH_DEF*` 同步获得菜单解锁与 `v5.3` 品牌版本）。

### 🆕 新增主板适配：华南金牌 `Huananzhi-X99-AD4-V2.3`（`$FID = X9AD4010`）

* **华南金牌 `Huananzhi-X99-AD4-V2.3`**（[说明](Huananzhi-X99-AD4-V2.3/README.md)）：
  * 基于官网包 `X99_AD4V2.32023-11-20.rar` 内 `X9AD4010.bin`（`2023-11-21`，正统 Intel C612 服务器南桥 `SPS 3.1.3.72` / `PCHSTRP0 = 0x41209783` / DDR4 / `NCT5532D`，16MB SPI Flash）；
  * 精准移除 Haswell-EP `0x306F2` 微码并保留 E5 v4 `0x0406F1 rev 0x0B000038`，严格将 `MPDT` 锁定于原厂微码 FFS 末尾 `ffs_end - 0x10` 并同步 `FIT`；
  * 集成 `SnowMod v5.1`：`A134C001` v5.1（`IntelSetup = 0x17EC`，诊断变量 `Sm17ECA134D`）+ `FV[2]` 32 位 XIP `A134S3Pei` S3 唤醒恢复驱动 + `PpmInitialize` (`sigA`) 3 点防覆写补丁；
  * 保留原厂原生 `PciBus` ReBAR 引擎（反汇编实证读取 `Setup[0x48]` / `Setup[0x49]`），解锁隐藏超频/内存/XE 倍频菜单（`Form 0x0081` 原厂已原生开放），完成四重默认存储同步并配套生成 `_DEF` 原版默认伴随版；
  * 采用 `FV_MAIN` 零挪动原地 `PAD (0xF0)` 封装，完整双语汉化 + `SimSun 16px` 927 字形 0 缺字字库 + `SnowModBrandDxe` (`SnowMod-AD4V23-v5.1`)，通过 `x99_rom_inspect` / `x99_bios_localize` / `audit_dxe_driver` / `UEFIExtract` 0 告警全量终检；全仓收录扩至 **11 品牌 / 54 款主板**。

### ✅ 社区实测同步：精粤 `Jingyue-X99-8D3-2.5G` & 华南金牌 `Huananzhi-X99-TF-V6.0` 晋级 `✅ 社区已实测`（并修正 7 款详情行残留）

* **精粤 `Jingyue-X99-8D3-2.5G` 晋级 `✅ 社区已实测`**（[说明](Jingyue-X99-8D3-2.5G/README.md)）：B 站玩家 `拖延派再快点` 反馈已刷入（3060m 无法开启 ReBAR，580 正常）。
* **华南金牌 `Huananzhi-X99-TF-V6.0` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-TF-V6.0/README.md)）：B 站玩家 `義束红杏涩过墙` 反馈 v6 板子使用没毛病。
* 修正 7 款已 `✅ 社区已实测` 主板详情下载行残留的 `⚠️ 暂未实机测试` 文案：精粤 X99M PLUS D3、科脑 X99-D3M4、精粤 X99M GAMING D3/ARGB、科脑 X99-D4M4、科脑 ZX-X99D3 V2.0、华南 X99-T8 GAMING V6.0、科脑 X99-EV3。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

### ✅ 社区实测同步：黑金刚 `Kingbox-X99-Ultra-D3` & 巨械师 `Juxieshi-F-X9D-D4` 晋级 `✅ 社区已实测`

* **黑金刚 `Kingbox-X99-Ultra-D3` 晋级 `✅ 社区已实测`**（[说明](Kingbox-X99-Ultra-D3/README.md)）：社区玩家实机验证通过。
* **巨械师 `Juxieshi-F-X9D-D4` 晋级 `✅ 社区已实测`**（[说明](Juxieshi-F-X9D-D4/README.md)）：社区玩家实机验证通过。
* 本次仅更新验证状态，**不涉及 BIOS 镜像改动**，已刷机用户无需重刷。

## 2026-12-14

### 🐛 劲鲨 `Jingsha-X99-D8I-PLUS` `v5.3` 修复卡 POST `79` 晋级实测 & 全仓 3 板 `MPDT` 尾标修复

* **劲鲨 `Jingsha-X99-D8I-PLUS`（`X99-D8I+ / X99-D8I`）**（[说明](Jingsha-X99-D8I-PLUS/README.md)）：
  * **解决卡 POST `79`**：通过原厂底包正交 A/B 实机排查，定位旧版镜像因 `FV[2]` 压缩前移挪动未改动原厂模块以及微码区 `MPDT` 尾标偏离 FFS 末尾（`0xeaa260 → 0xe9ba60`）导致开机卡 `79`；
  * **零挪动重构 + `v5.3` 实机点亮**：基于 `bak/Jingsha_X99-D8I-PLUS_orig.rom` 改用 **`FV[2]` 零挪动原地 `PAD (0xF0)` 封装**、将 `MPDT` 严格留回原厂末尾 `0xeaa260`（`end - 0x10`）并补齐 `AMITSE` PE 头 `DataDirectory[2].Size`（`0x2258 → 0xA609`）；完整原生 `PciBus` ReBAR（联动 `Above 4G @ Setup+0x1E`）+ `A134C001 v5.1` + `A134S3Pei` + `PpmInitialize` 3 点补丁 + `SimSun 16px` 汉化实机点亮正常，正式晋级 **`✅ 社区已实测`**；
  * **版本递增至 `SnowMod-JSD8I-v5.3`**：同步重建甜点版 `D8IZH` 与原版默认伴随版 `D8IZH_DEF`（16MB/8MB 共 4 个镜像）并修正 README 中 `Above 4G` 偏移笔误（`0x1D → 0x1E`）；**旧版卡码用户须用编程器整片写入新版 16 MB `.ROM` 并断电清 CMOS**。
* **全仓 54 板微码区 `MPDT` 尾标审计与 3 款未测主板同步修复**：
  * **昂迅 `Angxun-X99-P8D3`**（[说明](Angxun-X99-P8D3/README.md)）、**华南金牌 `Huananzhi-X99-F8-V5.0`**（[说明](Huananzhi-X99-F8-V5.0/README.md)）与 **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md)）：将微码区 `17088572` 内前移的 `MPDT` 尾标统一还原至原厂 FFS 末尾 `ffs_end - 0x10`（`0xea6930 → 0xeaed30` / `0xe93700 → 0xe9bb00` / `0xe97210 → 0xe9f610`），同步更新甜点 + `_DEF`（16MB/8MB 共 12 个镜像）及 README 哈希，全仓 54 板 `MPDT` 偏移异常归零并通过 `x99_rom_inspect.py verify` 与 `UEFIExtract` 0 告警终检。

### 🐛 华南 `X99-TF V1.1` 转用 V3R 兼容架构 & 全仓 5 款主板 `PciBus` 重定位缺陷修复

* **华南金牌 `Huananzhi-X99-TF-V1.1`**（[说明](Huananzhi-X99-TF-V1.1/README.md)）：
  * 解决初版 2020-05 底包（`GHX99014`）移植原生 `PciBus` 漏重定位 `0x0e778`（`Link Training Timeout` 被缩水为 `1 uS`）导致实机卡 POST `A6` 的问题；
  * 改用 **「V1.1 原厂前 8 MB IFD/ME (`9.1.37.1002` / `PCHSTRP0=0x0020D403`) + 经实机验证的 `X99-TF V3R (v5.1)` 后 8 MB BIOS」** 混合兼容方案（甜点 + `_DEF` 16MB/8MB 共 4 个镜像），同步获得 2021 版 Realtek UEFI UNDI、新版 14.3 KB `Nvme` + `NvmeDynamicSetup`、原生 ReBAR 与 `A134C001 v5.1`（含 `PL1/PL2/Tau` 与 `SVID=禁用` 解除 145W 熔丝墙），并修正刷写脚本 `DangerVersionRegex` 移除对 `V3R/G3X99916` 的误拦。
* **全仓 54 板移植原生 `PciBus` 审计与 5 款主板批量修复**：
  * **爱国者 `Aigo-X99L-D3`**（[说明](Aigo-X99L-D3/README.md)）与 **华南金牌 `Huananzhi-X99-8M-T-V1.3`**（[说明](Huananzhi-X99-8M-T-V1.3/README.md)）：补齐 `PciBus` `0x0e778` 处 16 位读指令 `Link Training Timeout (uS)` 重定位（`0x2e → 0x26` / `0x57`）并修正 `SR-IOV`（`0x18` / `0x48`）与 `BME DMA`（`0x49`）偏移；
  * **精煞 `Jingsha-X99-8D3`**（[说明](Jingsha-X99-8D3/README.md)）、**精煞 `Jingsha-X99-V1.0`**（[说明](Jingsha-X99-V1.0/README.md)）与 **精粤 `Jingyue-X99M-H-D3`**（[说明](Jingyue-X99M-H-D3/README.md)）：修复 `PciBus` `GetVariable("Setup")` 缓冲长度未重定位（`0x56 → 0x70` / `0x53 → 0x6c`）导致返回 `EFI_BUFFER_TOO_SMALL` 而回退硬编码默认策略的问题；
  * 以上 6 块主板全部变体（甜点 + `_DEF`，16MB + 8MB）均已通过全仓 54 板 `PciBus` 偏移审计归零、`x99_rom_inspect.py verify` 与 `UEFIExtract` 0 告警终检，**旧版用户建议重刷并清 CMOS**。

### 🐛 科脑 `Koenao-X99-EV3-V1.23` `v5.2` 固件修复（卡 POST `02` 与 `IntelRCSetup` 选项卡缺失 · Issue #2）

* **科脑 `Koenao-X99-EV3-V1.23`**（[说明](Koenao-X99-EV3-V1.23/README.md) · [Issue #2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)）：
  * **解决卡 POST `02`**：根据用户 `lemp1e` 对诊断包 `EV3V123ZH_DIAG_ORIGPCIBUS_DEF.ROM` 的实机验证结果，将移植自 `X99-TF-V6.0` 的 `PciBus` 还原为原厂 `PciBus`（`3C1DE39F`，PE32 MD5 `d5d6c8a76e292b80cf8b9d304e527dd0`），改为注入 `ReBarDxe`（`A8EE1777`）并随包附带 `ReBarState.exe`（与 `fparts.txt` `FM25W128` 同步）；
  * **修复 `IntelRCSetup` 选项卡消失与超频菜单缺失**：修正 `Platform` (`ABBCE13D`) FormPkg 开头 `0x163..0x168` 被误覆写为 `0xFF`（破坏 `OverClocking Feature` 锁控制指令导致 HII 解析中断）及 `Page Policy (0x007D)` / `XE Ratio Limit (0x0381)` 表达式栈问题，并补齐 `AMITSE` `DataDirectory[2].Size`，经 `ifrextractor` 全表单通过校验；
  * **版本递增至 `SnowMod-EV3-V123-v5.2`**：同步重建甜点版 `EV3V123ZH` 与原版默认伴随版 `EV3V123ZH_DEF`（16MB/8MB 共 4 个镜像），**旧版 `EV3-V1.23` 用户须重刷并清 CMOS**。

### ✅ 社区实测同步 & 微码开关脚本标题栏修正

* **华南金牌 `Huananzhi-X99-F8D-PLUS-V1.3` 晋级 `✅ 社区已实测`**（[说明](Huananzhi-X99-F8D-PLUS-V1.3/README.md) · [Issue #34](https://github.com/snow930/SnowMod-X99BIOS/issues/34#issuecomment-7691423453)）：
  * GitHub 玩家 `GaleFu` 实机验证通过：双路正常点亮 ✅、E5 v3 鸡血解锁 38x ✅、原生 ReBAR 版 ✅、温度正常 ✅（默认 `PL = Auto` 下满载 ~30x 属 CPU 出厂熔丝功耗墙正常行为）。
* **黑金刚 `Kingbox-X99-Ultra-D4` 晋级 `✅ 社区已实测`**（[说明](Kingbox-X99-Ultra-D4/README.md)）：
  * B 站评论玩家 `蓝雨地` 实机验证通过（反馈黑金刚 X99 Ultra D4 使用正常无问题）。
* **修正 `WIN10_11_MCUPDATE_TOGGLE.bat` 标题栏与 Banner 错写**：
  * 修正 `Huananzhi-X99-F8D-PLUS-V1.3` 脚本错写为 `X99-F8 V5.0 (G3X99916)` 的问题（更正为 `HUANANZHI X99-F8D PLUS V1.3 (X9F8P009)`），并同步排查修正仓库内另外 14 款主板（`F8D-V2.0`、`Angxun-X99-XD4`、`Jingyue-X99-TITANIUM-D4-V1.21`、`Aigo-X99L-D3`、`Angxun-X99-A3-V1.2`、`Huananzhi-X99-8M-T-V1.3`、`Huananzhi-X99-TF-V1.1`、`Huananzhi-X99-TF-V6.0`、`Jingsha-X99-V1.0`、`Koenao-X99-EV3-V2.0`、`Koenao-ZX-X99D3-V1.5`、`Koenao-ZX-X99D3-V2.0`、`Koenao-ZX-X99D3-V2.0-X99D3201`、`Yingjie-ZX-X99D3M-V2.1`）同脚本的标题栏/Banner 文本。**BIOS 镜像二进制文件未作任何改动，已刷机用户无需重刷。**

### ✨ 批量新增适配 4 款主板（仓库主板总数 50 → 54）

* **华南金牌 `Huananzhi-X99-TF-V1.1`**（[说明](Huananzhi-X99-TF-V1.1/README.md)）：
  * 基于 `X99-TF V1.1` 早期 16 MB 底包 `bak/HNX99TF_200525_original_E5C88C6F.bin`（`$FID = GHX99014`、`2020-05-25`、8 系 ME `9.1.37.1002`、`PCHSTRP0 = 0x0020D403`，⚠️ **严禁与 `X99-TF V3.0 (G3X99916)`、`X99-TF V6.0 (HN368001)` 或共 `$FID` 的科脑 `EV3 V1.23` 混刷**）；
  * 移除 `0x306F2 rev 0x3D`（保留 E5 v4 `0x0406F1 rev 0x0B00002E` 与 `FIT`/`MPDT`），集成 `SnowMod v5.1`（`A134C001` v5-C `0x17CB` + `A134S3Pei` S3 保活 + `PpmInitialize` `sigB` 3 点补丁）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x72`，绑定 `Setup[0x3A]`）、解锁 `0x03F0`/`0x0381`、四重默认同步（`TF_V11ZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`894` 字形）。
* **华南金牌 `Huananzhi-X99-8M-T-V1.3`**（[说明](Huananzhi-X99-8M-T-V1.3/README.md)）：
  * 基于官方 `X99-8M-T V1.3 22-12-1 图形LOGO ALC897` 16 MB 底包 `bak/8MTV13.bin`（`$FID = X98MT005`、`12/01/2022`、ME `9.1.30.1008`、DDR3、`NCT5532D + ALC897`）；
  * 移除 `0x306F2 rev 0x3D`（保留 E5 v4 `0x0406F1 rev 0x0B000038` 与 `FIT`/`MPDT`），集成 `SnowMod v5.1`（`A134C001` v5-C `0x17CB` + `A134S3Pei` + `PpmInitialize` `sigB` 3 点补丁）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x7D`，绑定 `Setup[0x47]`）、解除 `0x03F0` 双门并补回 `Form 0x0081` 时序菜单（`$SPF` 同步）、四重默认同步（`8MTZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`907` 字形）。
* **科脑 `Koenao-ZX-X99D3-V1.5`**（[说明](Koenao-ZX-X99D3-V1.5/README.md)）：
  * 基于科脑 `ZX-X99D3 V1.5` **8 MB 纯 BIOS Region** 底包 `bak/afuwin.rom`（`$FID = KLX99117`、DDR3，仅提供 8M 镜像与 `-bios` 刷写脚本，⚠️ **严禁与 `ZX-X99D3 V2.0` 或鹰捷 `ZX-X99D3M V2.1` 混刷**）；
  * 清理原机实时转储残留的 1,606 条脏 NVAR 为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，将 `GraphicsConsole`/`CsmVideo` Mode 0 从 `640×480` 对齐为 `800×600`，移除 `0x306F2 rev 0x43`（保留 `0x0406F1 rev 0x0B000036`），集成 `SnowMod v5.1`（`0x17CA`）、保留原厂原生 `PciBus` ReBAR、补回 `Form 0x0081` 时序菜单（自动扩容 `.rsrc` 并同步 `$SPF`）、四重默认同步（`ZXD3V15ZH_8M` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`887` 字形）。
* **爱国者 `Aigo-X99L-D3`**（[说明](Aigo-X99L-D3/README.md)）：
  * 基于爱国者 `aigo X99L D3 V1.0` 16 MB 底包 `bak/AGX99111_stock.rom`（`$FID = AGX99111`、8 系 ME `9.1.37.1002`、DDR3，⚠️ **严禁与 C612 南桥 `X99-D3MAX` 混刷**）；
  * 清理原厂实时转储残留的 494 条脏 NVAR 为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，移除 `0x306F2 rev 0x43`（保留 `0x0406F1 rev 0x0B000036`），集成 `SnowMod v5.1`（`0x17CA`）、同源移植原生 `PciBus` ReBAR（`SetupSize=0x4F`，绑定 `Setup[0x17]`）、补回 `Form 0x0081` 时序菜单（自动扩容 `.rsrc` 并同步 `$SPF`）、四重默认同步（`X99LD3ZH` + `_DEF`）与 `SimSun 16px` 0 缺字汉化（`887` 字形）。

### ✨ 新增适配鹰捷 `Yingjie-ZX-X99D3M-V2.1`（仓库主板总数 49 → 50，覆盖品牌 10 → 11）

* **鹰捷 `Yingjie-ZX-X99D3M-V2.1`**（[说明](Yingjie-ZX-X99D3M-V2.1/README.md) · Issue #24）：
  * 基于用户提供的鹰捷 `ZX-X99D3M V2.1` 原厂 16 MB 完整备份 `bak/yijieX99D3MBIOS.rom`（`$FID = 9D3MR202`、`2026-01-29`、8 系芯片组 ME `9.1.37.1002`、`PCHSTRP0 = 0x0020D783`、DDR3 四通道，⚠️ **严禁与科脑 `ZX-X99D3 V2.0 (X99D3201 / JX9D3205)` 混刷**）；
  * 清理原厂实时转储中残留的 186 条脏 NVRAM 链表为纯净单 `StdDefaults` 激活卷并擦除 `FV[1]`，移除 `0x306F2 rev 0x43` 微码并同步维护 `FIT`/`MPDT`（保留 E5 v4 `0x0406F1 rev 0x0B000036`）；
  * 集成 `SnowMod v5.1`（`A134C001` v5-C `IntelSetup=0x17CA` + `A134S3Pei` + `PpmInitialize` `sigB` 3 点补丁）、原厂原生 `PciBus` ReBAR（免 `ReBarState.exe`）、`GraphicsConsole`/`CsmVideo` Mode 0 对齐 `800×600`、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 时序菜单（`$SPF` 同步 2,111 处偏移）、四重默认同步（甜点版 `YJD3MZH` + 兼容 `_DEF`）、`SimSun 16px` 0 缺字汉化（`901` 字形）与 SnowMod 顶底栏/SMBIOS 品牌印记；随附 `FM25W128` 支持与 Windows/DOS 一键刷写套件。

### ✨ 新增适配火神革命 `HSGM-X99-YF3`（仓库主板总数 48 → 49）

* **火神革命 `HSGM-X99-YF3`**（[说明](HSGM-X99-YF3/README.md)）：
  * 基于原厂英文 16 MB 底包 `X99YF3.bin`（`$FID = G3X99911`、`2021-06-28`、SMBIOS `HSGM / X99`，⚠️ **仅限火神革命 X99-YF3，勿与其他品牌或非 G3X99911 主板混刷**）；
  * 清理原厂实时转储脏 NVRAM 链表为纯净单 `StdDefaults`，移除 `0x306F2` 微码并维护 `FIT`/`MPDT`（保留 E5 v4 `0x0406F1 rev 0x0B000038`）；
  * 集成 `SnowMod v5.1`（`A134C001` v5-C `IntelSetup=0x17CB` + `A134S3Pei` S3 唤醒恢复 + `PpmInitialize` 3 点补丁）、同源移植原生 `PciBus` ReBAR（绑定 `Setup+0x1E`、免 `ReBarState.exe`）、解锁 `0x03F0`/`0x007D`/`0x007E`/`0x0381` 并补回 `Form 0x0081` 内存时序菜单（`$SPF` 同步 2,112 处偏移）、四重默认同步（甜点版 `YF3ZH` + 兼容 `_DEF`）、`SimSun 16px` 0 缺字汉化（`900` 字形）与 SnowMod 顶底栏/SMBIOS 品牌印记；随附 `FM25W128` 支持与 Windows/DOS 一键刷写套件。

### ✨ 新增适配 3 款主板（仓库主板总数 45 → 48）

* **华南金牌 `Huananzhi-X99-F8D-PLUS-V1.3`**（[说明](Huananzhi-X99-F8D-PLUS-V1.3/README.md) · Issue #34）：
  * 基于官方 `F8DPV13.bin`（`$FID = X9F8P009`、`2023-12-12`、C612 SPS `3.72.0.0`、双路 RTL8125BG 2.5GbE，⚠️ **严禁与 X99-F8D V2.0 / V3.x 混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 + 双路同步伴生驱动 `F8dpMpAll` + `A134S3Pei` S3 唤醒恢复 + `PpmInitialize` 3 处解耦补丁）、原生 ReBAR（69,312 B `PciBus`）、`0x306F2` 微码清理（保留 E5 v4 `0x0406F1` 与 `FIT`/`MPDT`）、隐藏菜单全解锁、四重默认值同步（甜点版 `F8DPZH` + 兼容 `_DEF`）与中英对照双语菜单（SimSun 16px 点阵 `913` 字形、0 缺字）。
* **昂迅 `Angxun-X99-XD4`**（[说明](Angxun-X99-XD4/README.md) · Issue #40）：
  * 基于官方 `X9XD4001.bin`（`$FID = X9XD4001`、`2025-01-04`、C612 SPS `3.72.0.0`、单路 DDR4，⚠️ **严禁与 XD3 / DD41 混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 + `A134S3Pei` + `PpmInitialize` 3 处补丁）、原厂原生 ReBAR（69,376 B `PciBus`）、`0x306F2` 微码清理、隐藏菜单全解锁、甜点版 `XD4ZH` + 兼容 `_DEF` 与 SimSun 16px 双语菜单（`912` 字形、0 缺字）。
* **精粤 `Jingyue-X99-TITANIUM-D4-V1.21`**（[说明](Jingyue-X99-TITANIUM-D4-V1.21/README.md) · Issue #45）：
  * 基于精粤官方 2024-05-08 大板 V1.21 包 `JGINYUE_X99M.bin`（`$FID = X99H8816`、`2023-12-06` 桌面 8 系 ME 原生 ReBAR 底包，⚠️ **严禁与 DDR3 / 其他同 FID 主板混刷**）；
  * 集成 `SnowMod v5.1`（`A134C001` v5.1 `IntelSetup 0x17A4` + `A134S3Pei` + `PpmInitialize` `sigB` 3 处补丁）、原厂原生 ReBAR（69,440 B `PciBus`）、`0x306F2` 微码清理（保留 E5 v4 `0x0406F1` `0xB00002E`）、隐藏菜单全解锁、甜点版 `TID4ZH` + 兼容 `_DEF` 与 SimSun 16px 双语菜单（`889` 字形、0 缺字）。
* 3 款主板均同步内置包含 `FM25W128` 等颗粒定义的 `fparts.txt`、Windows/DOS 一键刷写脚本与 `WIN10_11_MCUPDATE_TOGGLE.bat`，并已加入 CI Release 构建工作流。

> **老用户重刷建议**：以上 3 款为全新适配主板（当前状态为 `⚠️ 未实机测试`），刷前请先备份原厂固件并优先使用 `*_BIOS_ONLY.bat` 仅刷写 8 MB BIOS 区域。

---

## 2026-12-13

### 🔧 全仓 16 款主板补齐 `$SPF` 静态缓存中的 `内存时序与电压手动调节`（`Form 0x0081`）入口并升级 `-v5.2`

- **覆盖范围（共 16 款主板 / 34 个固件镜像）**：
  - **华南**：`Huananzhi-X99-AD3`、`Huananzhi-X99-F8D-V2.0`
  - **精粤**：`Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS`、`Jingyue-X99M-PLUS-D3-V4.0`、`Jingyue-X99M-PLUS-D3-V4.1`、`Jingyue-X99M-PLUS-D4-V4.1`
  - **劲鲨**：`Jingsha-X99-8D3`、`Jingsha-X99-D8I-PLUS`、`Jingsha-X99-V1.0`
  - **科脑**：`Koenao-X99-D3M4`、`Koenao-X99-EV3`、`Koenao-X99-EV3-V2.0`、`Koenao-X99D4M4`、`Koenao-ZX-X99D3-V2.0`、`Koenao-ZX-X99D3-V2.0-X99D3201`
  - **`HSGM-X99-PF7`**：`PF7ZH` / `PF7ZH_DEF` / `PF7ZH_NATIVE` / `PF7ZH_NATIVE_DEF`
- **问题根因与底层修复**：
  - 当 `$SPF`（`FE612B72`）`IfrInfo` 记录的 `Platform` FormSet 长度与 `Platform`（`ABBCE13D`）一致时，`AMITSE`（`B1DA0ADF`）会直接命中静态缓存快速路径渲染菜单而不再重解析 IFR。上述 15 款主板此前在 `Platform` IFR 已挂载 `Form 0x0081` 入口且同步了 `IfrInfo` 长度，但 `$SPF` 的 `Page Form 0x0004`（`内存配置`）缺少对应的 `CONTROL_INFO`，且 `Page Form 0x0081` 的 `PageParentID` 仍指向 `Page Form 0x0001`，导致进入 `内存配置` 后不显示 `内存时序与电压手动调节`（此前社区反馈中部分 `ZX-X99D3 V2.0`、`X99D4M4` 与精粤 `TI D3/D4 PLUS` 未见时序调节即源于此）。
  - **15 款受 `$SPF` 缓存影响的主板**：在 `$SPF` 的 `Page Form 0x0004` 中按 IFR 顺序插入 `Form 0x0081` `CONTROL_INFO`（`0x40 B`），并将 `Page Form 0x0081` 的 `PageParentID` 修正为 `Page Form 0x0004`；其中 `Jingsha-X99-8D3` 与 `Jingsha-X99-V1.0` 同步消除 `0x0C7B -> 0x2852` `QuestionId` 冲突，`Jingsha-X99-8D3` 同步修正 `Form 0x1C` 失效 `ControlPtr`（`0x32833 -> 0x32842`），`Koenao-X99-D3M4` 同步挂载已有 `0x2163D` `REF`（`QID=0x2FFF`）。
  - **`HSGM-X99-PF7`**：在 `Platform` IFR 补入 `Form 0x0081` 的 15 字节 `EFI_IFR_REF`（保持外层 `DXE_DEPEX` 完整）、平移后续 `$SPF` `ControlPtr` 并更新 `IfrInfo`（`207024 -> 207039`），同时补齐 `$SPF` `CONTROL_INFO` 与 `PageParentID`。
  - **品牌标识与验证门禁**：上述 16 款主板（含 `F8D-V2.0` / `EV3-V2.0` `src/SnowModBrandDxe.efi`）统一升级 `SnowModBrandDxe` 至 **`-v5.2` (`12/13/2026`)**；仓库 `audit_convergence.py`、`converge_roms.py` 与 `x99_rom_inspect.py` 同步收紧 `$SPF` 菜单树、父页面、QID 唯一性与指针一致性门禁。
- **给老用户的建议**：已刷过上述主板旧版魔改 BIOS 但未看到时序/电压子菜单的用户，直接用对应套件中的 `*_BIOS_ONLY.bat` 刷新 8MB BIOS 区域即可（无需重写 ME）；进入 BIOS **`内存配置` → `内存时序与电压手动调节`** 后，将 **`DIMM 配置文件`（`DIMM profile`）** 从 `禁用`（`Disabled`）切为 `MANUAL` 即可展开全部时序与电压选项，`CPU-Z` 中 BIOS 日期/版本显示 `12/13/2026` / `-v5.2` 即为新版。

### 🛠️ 板卡专项修复：精粤 X99M-H D3 刷后不点亮 & 巨械师 X99-K9 批次防跨刷
- **[精粤 X99M-H D3](Jingyue-X99M-H-D3/README.md)（刷后通电不点亮）**：`PciBus`（`3C1DE39F`）解压流内第 2 个内部节（`0x10f44..0x10f56`）未按 4 字节对齐，补齐 2 字节填充后重新封装 LZMA FFS；同时还原原厂 `0xFFD000..0xFFD00F` 字节、将 `FIT[4]` 空条目标准化为 `0xFF`，`UEFIExtract` 解析告警清零。重新导出甜点版 / `_DEF` × 16MB / 8MB 共 4 个镜像并更新校验值，修正刷写脚本残留的 `HUANANZHI X99-QD4` 型号文案。已不点亮的板请用编程器整片写入 16MB `.ROM` 后断电清 CMOS。
- **[巨械师 X99-K9](Juxieshi-X99-K9/README.md)（刷后无反应 / 黑屏）**：本固件仅适用 **V5.2（C612 南桥 / SPS 3.1.3.72 / `X9XK9008` / 2025-05-05 / 16MB SPI）**，同名 B85/H81/Q87 桌面南桥或 V1/V2 老批次严禁跨刷；已写入 README 与两个刷写脚本（`$NoticeLines` + `PcbCheckNote`），清除残留 `HUANANZHI X99-QD4` 文案，并注明编程器夹子只能整片写 16MB `.ROM`（严禁夹写 `_8M.bin`）。
- **全仓清理刷写脚本模板残留**：另有 10 款主板（`Aigo-X99-D3MAX`、`Angxun-X99-P3`、`Angxun-X99M-DM3-V3.2`、`Huananzhi-X99-AD3-V3.0`、`Huananzhi-X99-CD4-GAMING`、`Huananzhi-X99-T8-V2.0`、`Jingsha-X99-V1.0`、`Jingyue-X99M-GAMING-D4`、`Jingyue-X99M-PLUS-D4-V4.1`、`Juxieshi-F-X9D-D4`）的 `FLASH_WINDOWS_*_BIOS_ONLY.bat` 英文提示残留 `Built for HUANANZHI X99-QD4 V1.0 (H81X9903)`，已统一改为各板真实型号与 `$FID`。

### ✅ 社区实测同步（B 站 BV1mQCqz5ExC 7 款新晋已实测）& `fparts.txt` 补齐 `FM25W128`
- **新增 7 款主板晋级 `✅ 社区已实测`（B 站视频 [BV1mQCqz5ExC](https://www.bilibili.com/video/BV1mQCqz5ExC) 评论区统计）**：
  - **[精粤 X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**（[肆肆幺零](https://space.bilibili.com/393610056)：关闭内核隔离并补加 `FM25W128` 解决 Error 103 后刷入成功，`E5-2696 v3` `IA -70 / CLR -50` AIDA64 全核 `3.5GHz` 稳定）；
  - **[精粤 X99M-PLUS D3 V3.1 / V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**（Destroy毁海：V3.1/V4.0 `X9MP2004` 六相供电四通道 DDR3 可正常超内存；本心依旧在：V3.1 正常刷入并跑 FPU）；
  - **[华南金牌 X99-T8 GAMING V6.0](Huananzhi-X99-T8-V6.0/README.md)**（z栎樗z：套件刷入成功，除主板故障灯/数码管不亮外其余功能全部正常）；
  - **[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**（米咻丶、新时代的废弃物、起笔就很愁 共 3 人反馈刷入正常，ReBAR 已启用）；
  - **[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)**（大西瓜没你甜：8M 甜点版 `JX9D3205` 刷入正常使用；另注明个别批次反馈未见内存时序调节或 BIOS 乱码）；
  - **[科脑 X99D4M4](Koenao-X99D4M4/README.md)**（激棍浩克：Windows 工具刷入运行正常；另注明部分配置反馈黑屏/无时序调节，无 GOP 显卡请用 `_DEF`）；
  - **[科脑 X99-EV3](Koenao-X99-EV3/README.md)**（梅麗阿泰斯：老版 `ZX-99EV3 V1.31` 刷入 `X99-EV3 V1.51` 运行正常）。
- **已实测主板复测打卡（3 款）**：
  - **[昂迅 X99-XD3](Angxun-X99-XD3/README.md)**（魔力小鱼人、我的一切呢、柳橙飞 共 3 人反馈刷入成功，其中 `E5-2698B v3` `IA -60 / Ring -30` 正常使用）；
  - **[精粤 X99-TI D3 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)**（评论不存在ljbz：内存超频/时序正常，SA 降压已生效）；
  - **[华南金牌 X99-AD3](Huananzhi-X99-AD3/README.md)**（修理锅的钢：十相供电版已进入 Win11，HD7850/P104 受显卡限制未开 ReBAR）及 [X99-TF V3.0](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)（DPP8425：40HX 矿卡外其余功能正常）。
- **全仓补齐 13 个 `fparts.txt` 的 `FM25W128` 等 16MB 芯片定义**：向此前未包含 `FM25W128` 的 13 个主板目录 `fparts.txt`（含 `Jingyue-X99M-GAMING-D3-ARGB`、`Koenao-X99-D3M4`、`Huananzhi-X99-TF-V3.0`、`Huananzhi-X99-AD3` 等）统一补充 `FM25W128, 0xA12818, 0x8000000, 0x1000, 0x20, 64, 0` 等 16MB SPI 芯片条目，避免 FPT 刷写报 `Error 103`。

### 🔧 昂迅 `Angxun-X99M-DM3-V3.2`（H81 芯片组）恢复原厂 `PpmInitialize`、新增单变量排查包与刷写提示修正
- **恢复原厂未改动 `PpmInitialize (3FFCAE95)`（对齐 `X99-QD4` H81 / `Koenao-X99D4M4`）**：针对实机反馈刷后重启黑屏，将 [`Angxun-X99M-DM3-V3.2`](Angxun-X99M-DM3-V3.2/README.md) 加入 `ORIG_PPM_BOARDS` 白名单，移除 `PpmInitialize` 三点补丁并恢复与 `bak/X9DM3008.bin` 逐字节一致的原厂 `PpmInitialize`（保留 `A134C001` v5.1、`A134S3Pei`、原生 ReBAR、隐藏超频菜单解锁与双语字库），`SnowModBrandDxe` 递增至 **`SnowMod-AXDM311-v5.1`**（`12/13/2026`）。
- **新增无 `A134S3Pei` 单变量对比排查镜像（`diag/`）**：基于 `AXDM3ZH_DEF` 生成 [`diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`](Angxun-X99M-DM3-V3.2/diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM) / `_8M.bin`（仅移除 `FV[2]` 内的 `A134S3Pei`，其余区域与 `AXDM3ZH_DEF` 100% 一致），供已黑屏用户使用**编程器**二分定位问题。
- **修正脚本与文档同步**：修正 `FLASH_WINDOWS_AXDM3_BIOS_ONLY.bat` 内第 45 行残留的 `HUANANZHI X99-QD4` 英文提示，同步更新 `common/boards.json`、`docs/CONVERGENCE_MATRIX.md` 与 GitHub Release `X99M-DM3-V3.2`。
- **更新建议**：未遇到异常的用户无需重复折腾；若此前刷后重启黑屏，请使用**编程器**整片写入新版 `AXDM3ZH_DEF.ROM`（或 `AXDM3ZH.ROM`，现代 UEFI 显卡用）后断电清 CMOS，若仍异常再对比刷入 `diag/AXDM3ZH_DIAG_NOS3PEI_DEF.ROM`。

---

## 2026-12-12

### ⚡ 全仓 45 款主板统一升级 `v5.1`：S3 唤醒保活、PL1 `Tau` / `SVID` 控制、全系收敛 `v5.1` 与 `PL1/PL2 = Auto`
- **默认 `PL1 / PL2` 恢复与原厂一致的 `Auto`（按 CPU 出厂熔丝 TDP 运行）**：[`common/src/A134C001.c`](common/src/A134C001.c) 与 [`common/src/A134S3Pei.c`](common/src/A134S3Pei.c) 不再在 `Auto`（`0`）时强写 `205W / 230W`，改为读取 `MSR 0x614[14:0]` 按 CPU 出厂熔丝 TDP（`1.0x / 1.2x`）运行；仅当用户在 BIOS 中手动指定瓦数时写入并钳位（`≤300W / ≤350W` 且 `PL2 ≥ PL1`）。同步更新各板 `Platform` IFR 帮助文案与 `tools/SNOWMOD_DIAG.bat` 位掩码解码表（`0x0800=TAU610_WRITTEN` / `0x1000=SVID_DISABLED` / `0x2000=SVID_VR_OVERRIDE`）。
- **全仓 45 款主板收敛为单一 `v5.1`（移除 7 款经典板多版本分支）**：此前保留 Classic `A134C001` 与可选 `*_V5` 的 7 款已获社区验证主板（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）统一直接升级至 **`v5.1`** 并移除冗余 `*_V5` 变体及批处理菜单选项（其中 `X99-QD4` 与 `Koenao-X99D4M4` 保留原厂 `PpmInitialize` 以确保硬件兼容性）。
- **双路驱动 `X99MpAll.c` 补齐 `Tau` 镜像**：[`common/src/X99MpAll.c`](common/src/X99MpAll.c) 同步 Socket 1 的 `PCU CSR 0x0A0040E8` 时，连同 `MSR 0x610[23:17]` 的 `Tau` 位段一并镜像写入，避免双路第 2 颗 CPU CSR 丢失 PL1 时间窗口。
- **全仓 S3 唤醒全状态恢复（[`common/src/A134S3Pei.c`](common/src/A134S3Pei.c)）**：在全部 **45 款主板**（含 `_DEF` 伴随版）的 `FV[2]` 末尾空闲 `PAD` 槽位（`VTF` 之前，按 XIP 基址精确重定位且保持 `17088572` 微码、`FIT` 与 `VTF` 偏移零变动）注入 32 位 PEI 驱动 `A134S3Pei`（`A134C001-0002-...`）。当 `BootMode == BOOT_ON_S3_RESUME (0x11)` 时，在 `S3Resume2Pei` / SMM 锁定 `OC_LOCK` 前自动恢复 `MSR 0x1AD/1AE/1AF`、`MSR 0x620`、`MSR 0x150`（IA/CLR/SA 负压与 SVID）及 `MSR 0x610` / PCU CSR `0xE8/0xEC`；在所有 `Setup` IFR 原生提供 `S3 (挂起到内存)` 选项的甜点版同步四重存储默认开启 S3（原厂 IFR 仅含 `禁用挂起` 的主板保持原偏移零误改）。
- **恢复 `长期功耗时间窗口`（`PL1 Tau`）与 `SVID 调压通信支持` 直控**：`A134C001` 与 `A134S3Pei` 通过 `EncodeTau7()` 与 `ApplySvidConfig()` 覆盖全仓 5 套 `IntelSetup` 偏移模板（`0x17EC / 0x17CB / 0x17CA / 0x17C5 / 0x17A4`），已在 `X99-TF V3.0 + E5-2696 v3` 实机验证 S3 唤醒保活与 `56s` 窗口生效。
- **全仓统一品牌升级至 `-v5.1`（`12/12/2026`）**：全部 45 款主板 `SnowModBrandDxe` 统一升级至 `-v5.1` 与 `12/12/2026`，并同步刷新 `common/boards.json`、`docs/CONVERGENCE_MATRIX.md` 及全仓 README MD5/SHA-256 校验表。

> [!CAUTION]
> **供电安全警告**：`v5.1` 修复 PL1 时间窗口后，手动拉高 PL1/PL2 或拉长 PL1 时间（如 `56s`）可让 FPU/AVX2 满载频率显著提高、功耗大幅上升（如 E5-2696 v3 单烤 FPU 可达 ~237W 且升温极快）。**供电散热较弱、无风道或 MOS 管已老化的 X99 主板严禁盲目拉高功耗、拉长时间或关闭 SVID 长时间烤机，否则有烧供电风险**（建议风冷/老板保持默认 `Auto` / `1s` 窗口或手动限低功耗）。

---

## 2026-12-11

### 🔧 核心固件收敛与修复
- **修复 `A134C001` v5 的 `MSR 0x620` 动态北桥字节序缺陷**：全部 **38 款 `v5` 主镜像**、`_DEF` 伴随镜像及 **7 个可选 `*_V5` 镜像**统一升级为修复 `[6:0]=MAX_RATIO` / `[14:8]=MIN_RATIO` 后的 C 编译版 `v5-C`（含 `Soyo-X99E-D3` 独立 `SoyoA134Dig` 诊断变量，以及 6 款早期 `v5-early` 升级）。
- **统一 `PpmInitialize` 功耗墙解耦补丁与 PE 校验和**：全部 38 款 `v5` 主镜像与 7 个可选 `*_V5` 镜像统一应用 3 点防覆写补丁并重算 PE OptionalHeader `CheckSum`；7 款已验证 Classic 主镜像保持原厂 `PpmInitialize` 与经典 `A134C001`。
- **全系 45 款主板活跃 NVRAM 同步**：核对并同步全部活跃 `FV0/FV1` 的 `StdDefaults` 与 `Setup`/`IntelSetup` 尾节点，首刷即生效，降低清 CMOS 依赖；完整审计矩阵见 [docs/CONVERGENCE_MATRIX.md](docs/CONVERGENCE_MATRIX.md)。

### 🆕 新增主板、工具与文档
- 新增 **[华南金牌 X99-F8D V2.0 双路](Huananzhi-X99-F8D-V2.0/README.md)**（双路 `F8dv2MpAll` 同步 + 同源移植 `F8DV311` 原生 ReBAR，关联 [#14](https://github.com/snow930/SnowMod-X99BIOS/issues/14)）。
- 新增 **[科脑 ZX-99EV3 V2.0](Koenao-X99-EV3-V2.0/README.md)**（`$FID = 99EV3408`，原生 ReBAR + 全套 `SimSun 16px` 字库，关联 [#20](https://github.com/snow930/SnowMod-X99BIOS/issues/20)）。
- 新增 Windows 免 UEFI Shell 运行态诊断脚本 [`tools/SNOWMOD_DIAG.bat`](tools/SNOWMOD_DIAG.bat)，并补充科脑 `X99-EV3 V1.23` 诊断排查与昂迅 `X99-XD3` ReBAR 兼容性说明（关联 [#2](https://github.com/snow930/SnowMod-X99BIOS/issues/2)、[#11](https://github.com/snow930/SnowMod-X99BIOS/issues/11)）。
- 在 [README.md](README.md#power-limit-deep-dive) 新增「E5 熔丝功耗墙、动态北桥与社区“一键鸡血”对比」深度原理说明。

> [!IMPORTANT]
> **老用户是否需要重刷？**
> - **使用 `v5` 主镜像（38 款主板，含 `X99-TF V3R`、`AD3 V3.0` 及全部未实机测试主板）或可选 `*_V5` 镜像的用户**：**建议按需下载最新套件重刷 8MB BIOS 区（`*_BIOS_ONLY.bat`）**，以获取 `MSR 0x620` 动态北桥修复、`PpmInitialize` 统一补丁与活跃 NVRAM 同步。
> - **使用 7 款已验证 Classic 主镜像**（`X99-AD3`、`X99M-PLUS D3 V4.1`、`X99-TI D3/D4 PLUS`、`X99-XD3`、`X99-DD31 V1.1`、`X99-PF7`、`X99-QD4`）**且当前运行稳定的用户**：**无需重刷**。

---

## 2026-12-10

- 新增 **[科脑 ZX-X99D3 V2.0（`X99D3201`）](Koenao-ZX-X99D3-V2.0-X99D3201/README.md)**（关联 [#10](https://github.com/snow930/SnowMod-X99BIOS/issues/10)），并同步其活跃 `FV[1]` NVAR 尾节点升级至 `V11`。
- 新增 **[科脑 ZX-X99D3 V2.0](Koenao-ZX-X99D3-V2.0/README.md)** 与 **[昂迅 X99-A3 V1.2](Angxun-X99-A3-V1.2/README.md)**。
- 规范目录命名：`Kingbox-X99-Ultra-D3`。

---

## 2026-12-09

- 新增 **[科脑 X99-EV3 V1.23](Koenao-X99-EV3-V1.23/README.md)**（基于 `GHX99014` 基底），并修复 `FV_MAIN` PAD FFS 头与 Guided LZMA `ProcessingRequired` 标志。
- 标记 **[华南金牌 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)** 为 `✅ 社区已实测`，补全 `X99-TF V6.0` 文件并同步全仓主板数量统计。

---

## 2026-12-08

- 批量新增 **12 款主板**：[华南 X99-CD4-GAMING](Huananzhi-X99-CD4-GAMING/README.md)、[华南 X99-AD3 V3.0](Huananzhi-X99-AD3-V3.0/README.md)、[华南 X99-T8 V2.0](Huananzhi-X99-T8-V2.0/README.md)、[精粤 X99M-PLUS D4 V4.1](Jingyue-X99M-PLUS-D4-V4.1/README.md)、[精粤 X99M-GAMING D4](Jingyue-X99M-GAMING-D4/README.md)、[精粤 X99M-H D3](Jingyue-X99M-H-D3/README.md)、[昂迅 X99-P3](Angxun-X99-P3/README.md)、[昂迅 X99M-DM3 V3.2](Angxun-X99M-DM3-V3.2/README.md)、[机械师 X99-K9](Juxieshi-X99-K9/README.md)、[机械师 F-X9D D4](Juxieshi-F-X9D-D4/README.md)、[爱国者 X99-D3MAX](Aigo-X99-D3MAX/README.md)、[劲鲨 X99 V1.0](Jingsha-X99-V1.0/README.md)。
- 将 10 款未实机测试主板升级至 `A134C001` v5，并为已验证主板额外提供可选 `*_V5` 镜像。
- 标记 **[华南 X99-AD3](Huananzhi-X99-AD3/README.md)** 与 **[精粤 X99M-PLUS D3 V4.1/V4.2](Jingyue-X99M-PLUS-D3-V4.1/README.md)** 为 `✅ 社区已实测`；补充 **[精粤 X99-TI D3 PLUS / TI D4 PLUS](Jingyue-X99-TI-D3-PLUS-TI-D4-PLUS/README.md)** D4 兼容性说明。
- 重构首页按品牌分表展示，接入玩家实测打卡入口、官网门户自动同步（`.github/workflows/notify-portal.yml`）与深浅自适应品牌 Logo，并归档早期非原生 ReBAR 版 `Huananzhi-X99-TF-V3.0`。

---

## 2026-12-07

- 全系新增 **`_DEF` 原版默认伴随版**（`*_DEF.ROM` / `*_DEF_8M.bin`），完整保留魔改功能但默认开启 CSM，解决无 UEFI GOP 老显卡黑屏问题；**[华南 X99-TF V3R](Huananzhi-X99-TF-V3.0-ReBAR-Native/README.md)** 升级至 `SnowMod v5`。
- 新增 **[梅捷 Soyo X99E-D3](Soyo-X99E-D3/README.md)**（含 `_DEF` 变体）。
- **[华南 X99-QD4](Huananzhi-X99-QD4/README.md)** 切回原厂 `PpmInitialize` + 经典 `A134C001`（`SnowMod-QD4-12`）并标记为 `✅ 社区已实测`。
- 修复科脑 `X99-EV3` 四重存储 CSM / UEFI OpROM 默认值同步；全面升级 Windows 刷写与微码切换 `.bat` 脚本交互界面，并重构各主板文档。

---

## 2026-12-06

- 新增 **[华南 X99-F8 V5.0](Huananzhi-X99-F8-V5.0/README.md)**、**[Kingbox X99 Ultra D4](Kingbox-X99-Ultra-D4/README.md)** 与 **[Kingbox X99 Ultra D3](Kingbox-X99-Ultra-D3/README.md)**。
- 为 **[HSGM X99-PF7](HSGM-X99-PF7/README.md)** 新增原生 `PciBus` ReBAR 变体 `PF7ZH_NATIVE`。
- 全系优化中英对照翻译与校验值同步；修复 `X99-AD3` 内存时序菜单跳转（`FormId 0x0081`）、绑定 `X99-QD4` ReBAR 开关至 `Above 4G Decoding`，并同步 8 款主板 AMITSE `$SPF` 默认值。

---

## 2026-12-04 ～ 2026-12-05

- 新增 **[华南 X99-QD4 V1.0](Huananzhi-X99-QD4/README.md)**、**[精粤 X99M-PLUS D3 V3.1/V4.0](Jingyue-X99M-PLUS-D3-V4.0/README.md)**、**[昂迅 X99-DD41 V1.0（双路）](Angxun-X99-DD41-V1.0/README.md)**、**[昂迅 X99-P8D3](Angxun-X99-P8D3/README.md)**、**[华南 X99-BD3](Huananzhi-X99-BD3/README.md)**、**[科脑 X99-D3M4](Koenao-X99-D3M4/README.md)**、**[劲鲨 X99-8D3（双路）](Jingsha-X99-8D3/README.md)**、**[劲鲨 X99-D8I-PLUS](Jingsha-X99-D8I-PLUS/README.md)**。
- 修复 `D4M4`、`X99M-PLUS D4` 与 `8D3-2.5G` 固件的 LZMA 未压缩大小头字段。

---

## 2026-12-02 ～ 2026-12-03

- 仓库正式更名为 **Snow X99（SnowMod-X99BIOS）**，全系接入统一品牌标识、SMBIOS DXE 与开机 Logo；统一 `Envinda → KOENAO`（科脑）命名。
- 新增 **[精粤 X99M GAMING D3/ARGB](Jingyue-X99M-GAMING-D3-ARGB/README.md)**；强制统一所有 Windows `.bat` 与 `fparts.txt` 为 CRLF 换行。
