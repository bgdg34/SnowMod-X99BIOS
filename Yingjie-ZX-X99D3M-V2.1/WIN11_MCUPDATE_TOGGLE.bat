@echo off
setlocal
set "FLASH_BAT=%~f0"
title KOENAO / PlexHD X99-EV3 (ZX-99EV3 V1.23) - Win11 24H2/25H2 Safe Microcode Toggle
fltmc >nul 2>&1
if errorlevel 1 (
    powershell -NoProfile -Command "Start-Process -FilePath $env:FLASH_BAT -Verb RunAs"
    exit /b
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$t=[IO.File]::ReadAllText($env:FLASH_BAT,[Text.Encoding]::UTF8); $m='#==='+'PS==='; $i=$t.IndexOf($m); & ([scriptblock]::Create($t.Substring($i+$m.Length))) $env:FLASH_BAT"
exit /b %errorlevel%
#===PS===
param([string]$BatPath)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[Console]::InputEncoding  = [System.Text.Encoding]::UTF8
$WorkDir = Split-Path -Parent $BatPath
Set-Location -LiteralPath $WorkDir
Clear-Host

function Wait-KeyExit {
    param([int]$Code = 0)
    Write-Host ''
    Write-Host '已结束 / Finished. 按任意键关闭窗口...' -ForegroundColor Gray
    try {
        if (-not [Console]::IsInputRedirected) {
            $null = $Host.UI.RawUI.ReadKey('NoEcho,IncludeKeyDown')
        }
    } catch {}
    exit $Code
}

$Sys32    = Join-Path $env:SystemRoot 'System32'
$IntelDll = Join-Path $Sys32 'mcupdate_GenuineIntel.dll'
$AmdDll   = Join-Path $Sys32 'mcupdate_AuthenticAMD.dll'
$SysBak   = Join-Path $Sys32 'mcupdate_GenuineIntel.dll.intel_orig'
$BakDir   = Join-Path $WorkDir 'bak'
$KitBak   = Join-Path $BakDir 'mcupdate_GenuineIntel.dll.intel_orig'

# ---------- Banner ----------
$Sep = '===================================================================='
Write-Host $Sep -ForegroundColor Cyan
Write-Host ('  ' + '科脑/PlexHD X99-EV3 (ZX-99EV3 V1.23 / GHX99014) - Win11 24H2/25H2 微码安全旁路开关') -ForegroundColor White
Write-Host ('  ' + 'KOENAO / PlexHD X99-EV3 (ZX-99EV3 V1.23) - Win11 24H2/25H2 Safe Microcode Toggle') -ForegroundColor Gray
Write-Host '  原理/Method: 微软签名 mcupdate_AuthenticAMD.dll 原位替换' -ForegroundColor DarkCyan
Write-Host $Sep -ForegroundColor Cyan
Write-Host ''

if (-not (Test-Path -LiteralPath $IntelDll)) {
    Write-Host ('[错误 / ERROR] 未找到 "' + $IntelDll + '"！') -ForegroundColor Red
    Write-Host ('Missing "' + $IntelDll + '"! Do NOT reboot until a valid signed DLL is restored.') -ForegroundColor Red
    Wait-KeyExit 1
}
if (-not (Test-Path -LiteralPath $AmdDll)) {
    Write-Host ('[错误 / ERROR] 未找到 "' + $AmdDll + '"，无法执行微软签名替换。') -ForegroundColor Red
    Write-Host ('Missing "' + $AmdDll + '"! Cannot perform Microsoft-signed substitution.') -ForegroundColor Red
    Wait-KeyExit 1
}

$IntelHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
$AmdHash   = (Get-FileHash -LiteralPath $AmdDll -Algorithm SHA256).Hash
$IsBypassed = ($IntelHash -eq $AmdHash)

if (-not $IsBypassed) {
    Write-Host '[当前状态 / Current Status]' -ForegroundColor Cyan
    Write-Host '  官方 Intel 微码生效中（会阻止 0x306F2 全核鸡血解锁）' -ForegroundColor Yellow
    Write-Host '  STOCK INTEL MICROCODE ACTIVE - blocks Haswell-EP all-core turbo' -ForegroundColor Gray
    Write-Host ''
    Write-Host '按 Y 启用微码安全旁路（解锁全核鸡血），按其他键退出。' -ForegroundColor Yellow
    Write-Host 'Press [Y] to ENABLE Safe Microcode Bypass, or any other key to exit.' -ForegroundColor DarkGray
    Write-Host -NoNewline '请选择 / Select [Y/N]: ' -ForegroundColor Yellow
    $Choice = Read-Host
    if ("$Choice".Trim().ToUpperInvariant() -ne 'Y') {
        Write-Host '已取消 / Cancelled.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }

    Write-Host ''
    Write-Host '[1/4] 备份原版 Intel 微码 DLL / Backing up original Intel microcode DLL...' -ForegroundColor Cyan
    try {
        if (-not (Test-Path -LiteralPath $BakDir)) {
            $null = New-Item -ItemType Directory -Path $BakDir -Force
        }
        if (-not (Test-Path -LiteralPath $SysBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $SysBak -Force
        }
        if (-not (Test-Path -LiteralPath $KitBak)) {
            Copy-Item -LiteralPath $IntelDll -Destination $KitBak -Force
        }
    } catch {}
    if (-not (Test-Path -LiteralPath $SysBak)) {
        Write-Host '[错误 / ERROR] 创建备份文件失败，已中止操作。' -ForegroundColor Red
        Write-Host ('Failed to create backup "' + $SysBak + '". Aborting.') -ForegroundColor Red
        Wait-KeyExit 1
    }
    Write-Host ('  已备份至 / Backup ready: ' + $SysBak) -ForegroundColor Green

    Write-Host '[2/4] 临时获取管理员写入权限 / Granting temporary write access...' -ForegroundColor Cyan
    & takeown.exe /f $IntelDll /a | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误 / ERROR] 修改文件权限失败 / Failed to adjust permissions on "' + $IntelDll + '".') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /grant '*S-1-5-32-544:F' | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误 / ERROR] 修改文件权限失败 / Failed to adjust permissions on "' + $IntelDll + '".') -ForegroundColor Red
        Wait-KeyExit 1
    }

    Write-Host '[3/4] 原位替换为微软签名 AMD 占位模块 / Replacing in-place with signed stub...' -ForegroundColor Cyan
    try {
        Copy-Item -LiteralPath $AmdDll -Destination $IntelDll -Force
    } catch {
        Write-Host ('[错误 / ERROR] 原位复制失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Write-Host ('In-place copy failed! Verify "' + $IntelDll + '" before rebooting!') -ForegroundColor Red
        Wait-KeyExit 1
    }
    $NewHash = (Get-FileHash -LiteralPath $IntelDll -Algorithm SHA256).Hash
    if ($NewHash -ne $AmdHash) {
        Write-Host ('[错误 / ERROR] 原位复制校验失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Write-Host ('In-place copy verification failed! Verify "' + $IntelDll + '" before rebooting!') -ForegroundColor Red
        Wait-KeyExit 1
    }

    Write-Host '[4/4] 还原 TrustedInstaller 所有权与系统权限 / Restoring TrustedInstaller ACLs...' -ForegroundColor Cyan
    & icacls.exe $IntelDll /setowner 'NT SERVICE\TrustedInstaller' 2>&1 | Out-Null
    & icacls.exe $IntelDll /grant:r 'NT SERVICE\TrustedInstaller:F' '*S-1-5-18:RX' '*S-1-5-32-544:RX' '*S-1-5-32-545:RX' 2>&1 | Out-Null

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功 / SUCCESS] 微码安全旁路已启用！Safe Microcode Bypass ENABLED!' -ForegroundColor Green
    Write-Host '  请重启 Windows 使 Haswell-EP 全核鸡血正式生效。' -ForegroundColor White
    Write-Host '  Reboot Windows to activate All-Core Turbo Unlock.' -ForegroundColor Gray
    Write-Host '  提示/Tip: 随时可再次运行本脚本查看状态或恢复原版微码。' -ForegroundColor Yellow
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
} else {
    Write-Host '[当前状态 / Current Status]' -ForegroundColor Cyan
    Write-Host '  全核鸡血微码旁路已启用（已使用微软签名占位模块）' -ForegroundColor Green
    Write-Host '  ALL-CORE TURBO BYPASS ACTIVE - signed stub is already in place' -ForegroundColor Gray
    Write-Host ''
    Write-Host '无需额外操作；如需恢复官方原版 Intel 微码，请按 R，直接回车退出。' -ForegroundColor Yellow
    Write-Host 'Press [R] to RESTORE original Intel microcode DLL, or Enter to exit.' -ForegroundColor DarkGray
    Write-Host -NoNewline '请选择 / Select [R/Exit]: ' -ForegroundColor Yellow
    $Choice = Read-Host
    if ("$Choice".Trim().ToUpperInvariant() -ne 'R') {
        Write-Host '保持当前状态并退出 / Keeping current bypass active.' -ForegroundColor DarkYellow
        Wait-KeyExit 0
    }

    $RestoreSrc = $null
    if (Test-Path -LiteralPath $SysBak) {
        $RestoreSrc = $SysBak
    } elseif (Test-Path -LiteralPath $KitBak) {
        $RestoreSrc = $KitBak
    }
    if ($null -eq $RestoreSrc) {
        Write-Host '[错误 / ERROR] 在 System32 和 flash_kit\bak 中均未找到原版微码备份！' -ForegroundColor Red
        Write-Host 'Backup file not found in System32 or flash_kit\bak!' -ForegroundColor Red
        Wait-KeyExit 1
    }

    Write-Host ''
    Write-Host '正在恢复原版 Intel 微码 / Restoring original Intel microcode DLL...' -ForegroundColor Cyan
    Write-Host ('来源 / Source: "' + $RestoreSrc + '"') -ForegroundColor Gray
    & takeown.exe /f $IntelDll /a | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误 / ERROR] 修改文件权限失败 / Failed to adjust permissions on "' + $IntelDll + '".') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /grant '*S-1-5-32-544:F' | Out-Null
    if ($LASTEXITCODE -ne 0) {
        Write-Host ('[错误 / ERROR] 修改文件权限失败 / Failed to adjust permissions on "' + $IntelDll + '".') -ForegroundColor Red
        Wait-KeyExit 1
    }
    try {
        Copy-Item -LiteralPath $RestoreSrc -Destination $IntelDll -Force
    } catch {
        Write-Host ('[错误 / ERROR] 原位复制失败！重启前请务必确认 "' + $IntelDll + '" 完整！') -ForegroundColor Red
        Write-Host ('In-place copy failed! Verify "' + $IntelDll + '" before rebooting!') -ForegroundColor Red
        Wait-KeyExit 1
    }
    & icacls.exe $IntelDll /setowner 'NT SERVICE\TrustedInstaller' 2>&1 | Out-Null
    & icacls.exe $IntelDll /grant:r 'NT SERVICE\TrustedInstaller:F' '*S-1-5-18:RX' '*S-1-5-32-544:RX' '*S-1-5-32-545:RX' 2>&1 | Out-Null

    Write-Host ''
    Write-Host $Sep -ForegroundColor Green
    Write-Host '  [成功 / SUCCESS] 已还原官方原版 Intel 微码，重启后生效。' -ForegroundColor Green
    Write-Host '  Original Intel microcode DLL restored. Reboot to apply.' -ForegroundColor Gray
    Write-Host $Sep -ForegroundColor Green
    Wait-KeyExit 0
}
