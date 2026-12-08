@echo off
chcp 936 >nul 2>&1
setlocal
title 导入新论文到知识库

set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY=C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\python.exe"
if not exist "%PY%" call :autofind
if not exist "%PY%" goto nopy

if not exist "%HOME%收件箱\" mkdir "%HOME%收件箱"

echo ============================================================
echo   这个窗口先别关。
echo   把新论文拖进下面这个文件夹（可以建子文件夹分类）：
echo       %HOME%收件箱
echo   放好后回到这里按回车，我就开始导入；直接关窗口等于取消。
echo ============================================================
echo.

"%PY%" "%HOME%tools\inbox_import.py" --wait
set "RC=%errorlevel%"

echo.
if not "%RC%"=="0" (
    echo  有文件没处理成功，请在收件箱里看剩下哪些，或把上面的提示发给 AI。
    echo.
    pause
    exit /b 1
)
echo  完成。窗口 10 秒后自动关闭。
timeout /t 10 /nobreak >nul
exit /b 0

:nohome
echo  [失败] 找不到项目文件夹：D:\aaafslearning_new
pause
exit /b 1

:nopy
echo  [失败] 找不到 Python：
echo      %PY%
echo  右键本文件 - 编辑，改 PY 那一行路径即可。
pause
exit /b 1

:autofind
for /d %%d in ("C:\Users\33617\.workbuddy\binaries\python\versions\*") do (
    if exist "%%d\python.exe" (
        set "PY=%%d\python.exe"
        set "PYW=%%d\pythonw.exe"
    )
)
exit /b 0
