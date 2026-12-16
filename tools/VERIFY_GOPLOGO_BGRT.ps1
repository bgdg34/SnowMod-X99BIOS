<#
.SYNOPSIS
  Read-only verification of live ACPI BGRT and SnowModGopLogoDxe volatile UEFI variable "SnowModGopDiag".
.DESCRIPTION
  Run after rebooting Windows following a test BIOS flash.
  - ACPI BGRT works under standard or Admin PowerShell.
  - Reading UEFI firmware variables requires Administrator privilege (SeSystemEnvironmentPrivilege).
#>

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;

public static class FirmwareVerifyNative {
    [DllImport("kernel32.dll", SetLastError = true)]
    public static extern uint GetSystemFirmwareTable(
        uint FirmwareTableProviderSignature,
        uint FirmwareTableID,
        byte[] pFirmwareTableBuffer,
        uint BufferSize
    );

    [DllImport("kernel32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    public static extern uint GetFirmwareEnvironmentVariableW(
        string lpName,
        string lpGuid,
        byte[] pBuffer,
        uint nSize
    );

    [DllImport("advapi32.dll", SetLastError = true)]
    public static extern bool OpenProcessToken(IntPtr ProcessHandle, uint DesiredAccess, out IntPtr TokenHandle);

    [DllImport("advapi32.dll", CharSet = CharSet.Unicode, SetLastError = true)]
    public static extern bool LookupPrivilegeValueW(string lpSystemName, string lpName, out long lpLuid);

    [DllImport("advapi32.dll", SetLastError = true)]
    public static extern bool AdjustTokenPrivileges(
        IntPtr TokenHandle, bool DisableAllPrivileges,
        ref TOKEN_PRIVILEGES NewState, uint BufferLength, IntPtr PreviousState, IntPtr ReturnLength
    );

    [DllImport("kernel32.dll", SetLastError = true)]
    public static extern bool CloseHandle(IntPtr hObject);

    [StructLayout(LayoutKind.Sequential, Pack = 1)]
    public struct TOKEN_PRIVILEGES {
        public uint PrivilegeCount;
        public long Luid;
        public uint Attributes;
    }

    public static int LastPrivilegeError = 0;

    public static bool EnableSystemEnvPrivilege() {
        LastPrivilegeError = 0;
        IntPtr hTok;
        if (!OpenProcessToken(System.Diagnostics.Process.GetCurrentProcess().Handle, 0x0028u, out hTok)) {
            LastPrivilegeError = Marshal.GetLastWin32Error();
            return false;
        }
        try {
            long luid;
            if (!LookupPrivilegeValueW(null, "SeSystemEnvironmentPrivilege", out luid)) {
                LastPrivilegeError = Marshal.GetLastWin32Error();
                return false;
            }
            var tp = new TOKEN_PRIVILEGES { PrivilegeCount = 1, Luid = luid, Attributes = 2u };
            bool ok = AdjustTokenPrivileges(hTok, false, ref tp, 0u, IntPtr.Zero, IntPtr.Zero);
            LastPrivilegeError = Marshal.GetLastWin32Error();
            return ok && LastPrivilegeError == 0;
        } finally {
            CloseHandle(hTok);
        }
    }
}
"@

Write-Host "=== 1. Live ACPI BGRT Table ===" -ForegroundColor Cyan
$ACPI_SIG = [uint32]0x41435049 # 'ACPI'
$BGRT_SIG = [uint32]0x54524742 # 'BGRT'
$bgrtOffX = $null
$bgrtOffY = $null
$need = [FirmwareVerifyNative]::GetSystemFirmwareTable($ACPI_SIG, $BGRT_SIG, $null, [uint32]0)
if ($need -eq 0) {
    $err = [Runtime.InteropServices.Marshal]::GetLastWin32Error()
    Write-Warning "ACPI BGRT not found (Win32 error=$err). Is the system booted in UEFI mode with Quiet Boot enabled?"
} else {
    $buf = New-Object byte[] $need
    $got = [FirmwareVerifyNative]::GetSystemFirmwareTable($ACPI_SIG, $BGRT_SIG, $buf, $need)
    if ($got -ge 56) {
        $ver       = [BitConverter]::ToUInt16($buf, 36)
        $status    = $buf[38]
        $imgType   = $buf[39]
        $imgAddr   = [BitConverter]::ToUInt64($buf, 40)
        $offX      = [BitConverter]::ToUInt32($buf, 48)
        $offY      = [BitConverter]::ToUInt32($buf, 52)
        $bgrtOffX  = $offX
        $bgrtOffY  = $offY
        Write-Host ("  Version       : {0}" -f $ver)
        Write-Host ("  Status        : 0x{0:X2} (Valid={1})" -f $status, (($status -band 1) -eq 1))
        Write-Host ("  ImageType     : {0} (0=BMP)" -f $imgType)
        Write-Host ("  ImageAddress  : 0x{0:X16}" -f $imgAddr)
        Write-Host ("  ImageOffsetX  : {0}" -f $offX)
        Write-Host ("  ImageOffsetY  : {0}" -f $offY)
    } else {
        Write-Warning "BGRT buffer too short ($got bytes)."
    }
}

Write-Host ""
Write-Host "=== 2. UEFI Volatile Variable: SnowModGopDiag ===" -ForegroundColor Cyan
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
Write-Host ("  Process Elevated (Admin): {0}" -f $isAdmin)
$privOk = [FirmwareVerifyNative]::EnableSystemEnvPrivilege()
if (-not $privOk) {
    $pErr = [FirmwareVerifyNative]::LastPrivilegeError
    Write-Warning ("Could not enable SeSystemEnvironmentPrivilege (Win32 error={0}). Run PowerShell as Administrator to read UEFI variable." -f $pErr)
} else {
    $diagBuf = New-Object byte[] 512
    $guidStr = "{5A90D302-99B1-4C53-A100-536E6F77474F}"
    $len = [FirmwareVerifyNative]::GetFirmwareEnvironmentVariableW("SnowModGopDiag", $guidStr, $diagBuf, [uint32]512)
    if ($len -eq 0) {
        $err = [Runtime.InteropServices.Marshal]::GetLastWin32Error()
        Write-Host ("  SnowModGopDiag not present (Win32 error={0}). Expected before flashing test BIOS." -f $err) -ForegroundColor Yellow
    } elseif ($len -lt 192) {
        Write-Warning "Unexpected SnowModGopDiag length: $len bytes"
    } else {
        $sig      = [BitConverter]::ToUInt32($diagBuf, 0)
        $dver     = [BitConverter]::ToUInt32($diagBuf, 4)
        $gopCnt   = [BitConverter]::ToUInt32($diagBuf, 8)
        $recCnt   = [BitConverter]::ToUInt32($diagBuf, 12)
        $edidPres = [BitConverter]::ToUInt32($diagBuf, 16)
        $edidW    = [BitConverter]::ToUInt32($diagBuf, 20)
        $edidH    = [BitConverter]::ToUInt32($diagBuf, 24)
        $edidPref = [BitConverter]::ToUInt32($diagBuf, 28)
        $bestW    = [BitConverter]::ToUInt32($diagBuf, 32)
        $bestH    = [BitConverter]::ToUInt32($diagBuf, 36)
        $edidAct  = [BitConverter]::ToUInt32($diagBuf, 40)
        $calls    = [BitConverter]::ToUInt32($diagBuf, 44)
        $scrW     = [BitConverter]::ToUInt32($diagBuf, 48)
        $scrH     = [BitConverter]::ToUInt32($diagBuf, 52)
        $logoW    = [BitConverter]::ToUInt32($diagBuf, 56)
        $logoH    = [BitConverter]::ToUInt32($diagBuf, 60)

        $actMap = @{ 0 = "0 (untouched - original EDID already optimal)"; 1 = "1 (installed synthetic EDID)"; 2 = "2 (swapped EDID pointer, restored on ReadyToBoot)" }
        $actStr = if ($actMap.ContainsKey([int]$edidAct)) { $actMap[[int]$edidAct] } else { "$edidAct" }

        Write-Host ("  Signature/Ver : 0x{0:X8} / v{1} ({2} bytes)" -f $sig, $dver, $len)
        Write-Host ("  GOP Modes     : total={0}, recorded={1}" -f $gopCnt, $recCnt)
        for ($i = 0; $i -lt [Math]::Min($recCnt, 16); $i++) {
            $mw = [BitConverter]::ToUInt32($diagBuf, 64 + $i * 4)
            $mh = [BitConverter]::ToUInt32($diagBuf, 128 + $i * 4)
            Write-Host ("    Mode[{0,2}]    : {1} x {2}" -f $i, $mw, $mh)
        }
        Write-Host ("  Orig EDID     : present={0}, DTD#1={1}x{2}, prefFlag=0x{3:X2}" -f $edidPres, $edidW, $edidH, $edidPref)
        Write-Host ("  Best GOP Mode : {0} x {1}" -f $bestW, $bestH)
        Write-Host ("  EDID Action   : {0}" -f $actStr)
        Write-Host ("  GetImage()    : calls={0}, Screen={1}x{2}, RenderedLogo={3}x{4}" -f $calls, $scrW, $scrH, $logoW, $logoH)
        if ($null -ne $bgrtOffX -and $null -ne $bgrtOffY -and $logoW -gt 0 -and $logoH -gt 0) {
            $infW = $bgrtOffX * 2 + $logoW
            $infH = [Math]::Round(($bgrtOffY + ($logoH / 2.0)) / 0.382)
            Write-Host ("  BGRT Inferred : Screen ~ {0} x {1} (from Offset=({2},{3}), Logo={4}x{5})" -f $infW, $infH, $bgrtOffX, $bgrtOffY, $logoW, $logoH)
        }
    }
}
