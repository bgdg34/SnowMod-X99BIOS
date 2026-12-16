@echo off
cls
echo ============================================================
echo  HUANANZHI X99-T8 V7.0 (ME 9.1.40 / PCHSTRP0=0020D483) (HN368206) - FLASH (no backup)
echo  Image: T8V70ZH.ROM / T8V70ZH_DEF.ROM / T8V70EN.ROM / T8V70EN_DEF.ROM
echo ============================================================

echo Select Firmware Variant:
echo   [1] Bilingual Sweet-spot (T8V70ZH.ROM)     - CSM Off, Above 4G/ReBAR On
echo   [2] Bilingual Stock DEF  (T8V70ZH_DEF.ROM) - Legacy GPU / No-GOP Safe
echo   [3] English Sweet-spot   (T8V70EN.ROM)     - Pure English, ReBAR On
echo   [4] English Stock DEF    (T8V70EN_DEF.ROM) - Pure English, Legacy Safe
echo.
choice /C:1234
if errorlevel 4 goto sel_4
if errorlevel 3 goto sel_3
if errorlevel 2 goto sel_2
if errorlevel 1 goto sel_1
goto end
:sel_1
set TARGET_IMG=T8V70ZH.ROM
goto sel_done
:sel_2
set TARGET_IMG=T8V70ZH_DEF.ROM
goto sel_done
:sel_3
set TARGET_IMG=T8V70EN.ROM
goto sel_done
:sel_4
set TARGET_IMG=T8V70EN_DEF.ROM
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
