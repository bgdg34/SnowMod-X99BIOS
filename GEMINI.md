# X99 / UEFI BIOS Tools

本机 UEFI/BIOS 分析与提取工具目录位于 `G:\_x99_tools\bin`，包含以下可执行文件：
- `UEFIExtract_win64.exe` / `UEFIExtract_win32.exe`
- `UEFIFind_win64.exe` / `UEFIFind_win32.exe`
- `ifrextractor.exe`

在需要解析、提取或查找 UEFI/BIOS 固件镜像时，优先直接调用 `G:\_x99_tools\bin` 下的对应工具（默认优先使用 64 位版本）。

# 本机基准参考 BIOS

`g:\DOWNS\X99-BIOS\repo\Huananzhi-X99-TF-V3.0-ReBAR-Native` 是**本机实机在用的 BIOS**（含 `TFZH_V3R.ROM` / `TFZH_V3R_8M.bin` 等完整调试与实测产物），本机调试与验证最为方便。
在分析、移植、排查或对比其他主板固件时，**优先以 `Huananzhi-X99-TF-V3.0-ReBAR-Native` 作为首选参照基线进行对比**。

# README 主板一览表格规范

维护根目录 `README.md` 与 `README_EN.md` 的分品牌主板一览表时，必须遵循以下规范：

1. **统一使用 GitHub 兼容 HTML `<table>` 固定列宽**：所有品牌子表使用 `<th align="left" width="...">` 固定像素列宽（总宽 `880px`，适配 GitHub 桌面端正文宽度，不使用会被 GitHub 过滤的 `style="..."`）。
2. **标准列宽分配**：
   - `README.md`：`主板型号与说明（点击查看详情）` `380` ｜ `ReBAR 方案` `142` ｜ `验证状态` `166` ｜ `下载` `96` ｜ `反馈打卡` `96`
   - `README_EN.md`：`Motherboard &amp; Notes (click for details)` `370` ｜ `ReBAR` `132` ｜ `Status` `186` ｜ `Download` `96` ｜ `Feedback` `96`
3. **单行与文案约束**：
   - 右侧 4 列（`ReBAR 方案`、`验证状态`、`下载`、`反馈打卡`）尽量保持单行不换行（保证 `⚠️ 未实机测试` / `✅ 社区已实测` / `✅ 已实机验证` 单行显示）；
   - 反馈列不加 `↗` 箭头，统一使用 `打卡反馈` / `Check-in`；
   - 第 1 列（`主板型号与说明`）内容较长时允许自然双行显示。
4. **HTML 写法约束**：`<td>` 内统一使用标准 HTML 标签（`<strong>`、`<code>`、`<a href="...">`），URL 中的 `&` 转义为 `&amp;`，避免残留未解析的 Markdown 语法或 `[...][...]` 引用式链接。

# X99 魔改任务分工与 `dsh` 协作模式（方案 C）

后续单板及批量 X99 BIOS 魔改统一采用 **方案 C（主会话控高风险串行主干 + `dsh` 并行处理零变砖外围任务）**：

1. **`dsh` 模型与推理档位硬约束**：调用 `dsh` 统一使用 **DeepSeek v4.1 + `--effort high`**，**禁止使用 `--effort max`**；严禁将底层二进制改造或仓库级收口外包给 `dsh`。
2. **主会话负责（高风险、强耦合）**：
   - **阶段 0 批量建档**：脚本化批量下载目标底包、解压、执行 `probe`、哈希去重，产出总体检矩阵；
   - **阶段 1–5.5 底层二进制改造**：微码清理与 `FIT`/`MPDT` 维护、`A134C001` v5.1 + `PpmInitialize` 防覆写 + `A134S3Pei` S3 恢复、双路 `X99MpAll`、`PciBus` 原生 ReBAR 反汇编重定位、IFR/`$SPF` 解锁同步、四重默认存储 + `*_DEF` 原版默认伴随版、品牌印记（`SnowModBrandDxe`/`AMITSE` 顶底栏）与 Logo 注入；
   - **阶段 6 构建机审**：接回 `dsh` 产出的 `board_overrides.json`，直跑 `x99_bios_localize.py build` + `verify` 与整包 `x99_rom_inspect.py verify`；
   - **阶段 7 仓库级收口**：`board_pipeline.py`、`common/boards.json`、根 `README.md`/`README_EN.md`、`docs/CONVERGENCE_MATRIX.md`、`CHANGELOG.md`/`CHANGELOG_EN.md`、CI 清单、Git 提交推送与 Discussions 回复草稿。
3. **`dsh` 并行负责（零变砖风险、每板独立输入输出）**：
   - **词条精译**：每板导出 `untranslated.json` 后，多路并发调用 `dsh` 按 `terminology_rules.md` 生成各板 `board_overrides.json`（由主会话跑 `x99_bios_localize.py build` + `verify` 机审）；
   - **单板文档起草**：根据每板 `probe` JSON 与哈希清单，多路并发起草各板 `README.md` / `README_EN.md`；
   - **独立只读终审（`--readonly`）**：每批完成后调用 `dsh --readonly` 交叉复核是否存在他板 `$FID`/型号残留、哈希是否四端对齐、是否遗漏 Discussion 诉求。

# Issue 故障排查与回复规范

1. **卡代码 / 无法开机场景禁止建议 Windows 刷写**：当用户反馈刷写后卡 POST 代码（如 `02`、`4F`、`b7`、`FF` 等）、黑屏或无法进系统时，**禁止**再建议其运行 Windows 批处理（`FLASH_WINDOWS_*.bat`）或 `fptw64` 刷写；应直接引导使用**编程器**整片写入修复后的 16 MB 完整 `.ROM`（现代显卡用甜点版，无 GOP 老卡用 `_DEF.ROM`）或写回原机备份，并提醒核对新版 MD5 及刷后断电清 CMOS。
2. **面向用户的故障说明优先用白话**：回复 Issue 解释固件问题或修复原因时，用通俗易懂的语言说清楚卡在哪个开机阶段、问题出在哪里以及接下来的具体操作，避免堆砌生硬术语。

# Skill 更新自动同步与 GitHub 推送规范

每当更新 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod` 或本项目 `GEMINI.md` 后，**必须自动执行以下同步与推送流程**（无需等待用户再次催促）：
1. 将 `C:\Users\WIN11\.gemini\config\skills\x99-bios-mod\` 的改动（排除 `__pycache__`）及 `g:\DOWNS\X99-BIOS\repo\GEMINI.md` 同步到 `g:\DOWNS\X99-BIOS\repo\x99-bios--skills\`；
2. 在 `g:\DOWNS\X99-BIOS\repo\x99-bios--skills` 内核对 `git status` / `git diff`（避免无意义的纯行尾噪声），提交清晰 commit 并 `git push origin main` 推送至 `https://github.com/snow930/x99-bios--skills.git`。
