@echo off
cls
echo ============================================================
echo  ANGXUN X99-DS3 V4.0 (ME 9.1.30.1008) (X9DS3009) - FLASH (no backup)
echo  Image: AXDS3ZH.ROM / AXDS3ZH_DEF.ROM
echo ============================================================

echo Select Firmware Variant:
echo   [1] Sweet-spot Defaults (AXDS3ZH.ROM) - CSM Off, Above 4G/ReBAR On
echo   [2] Stock Defaults      (AXDS3ZH_DEF.ROM) - Legacy GPU / No-GOP Compatible
echo.
choice /C:12
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=AXDS3ZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=AXDS3ZH_DEF.ROM
:sel_done
if not exist %TARGET_IMG% goto img_missing
echo Selected image: %TARGET_IMG%
echo.
echo.
echo WARNING: This script does NOT make a backup.
echo Only use it if you already have a full 16MB backup.
echo.
echo Do NOT power off during the write.
echo.
pause
echo Writing %TARGET_IMG%...
echo When FPT asks to continue, press Y.
fpt -f %TARGET_IMG%
pause
goto end
:img_missing
echo.
echo [ERROR] Missing image file: %TARGET_IMG%
pause
goto end
:end
