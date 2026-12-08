@echo off
chcp 936 >nul 2>&1
setlocal
title 小样本学习知识库

rem ===== 定位项目目录：本文件所在目录优先，其次用固定路径 =====
set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY=C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\python.exe"
set "PYW=C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\pythonw.exe"
set "PORT=8765"
set "URL=http://127.0.0.1:%PORT%"

call :isup
if not errorlevel 1 goto reopen

echo  [1/3] 检查运行环境 ...
if not exist "%PY%" call :autofind
if not exist "%PY%" goto nopy
"%PY%" -c "import flask" >nul 2>&1
if not errorlevel 1 goto depok
echo        首次运行，正在安装 flask，请稍等 ...
"%PY%" -m pip install -q -i https://mirrors.aliyun.com/pypi/simple/ flask
if errorlevel 1 goto nopip
:depok

echo  [2/3] 启动知识库服务 ...
start "" "%PYW%" "%HOME%tools\server.py"

set "N=0"
:wait
timeout /t 1 /nobreak >nul
call :isup
if not errorlevel 1 goto ready
set /a N+=1
if %N% lss 30 goto wait
echo.
echo  [失败] 服务 30 秒内没有启动。
echo  请手动执行下面这条命令，把报错信息看清楚：
echo      "%PY%" "%HOME%tools\server.py"
echo.
pause
exit /b 1

:ready
echo  [3/3] 打开浏览器 ...
start "" "%URL%"
timeout /t 2 /nobreak >nul
exit /b 0

:reopen
echo  知识库已经在运行，直接打开页面。
start "" "%URL%"
timeout /t 2 /nobreak >nul
exit /b 0

:isup
netstat -ano -p TCP | findstr /c:"127.0.0.1:%PORT%" | findstr /c:"LISTENING" >nul 2>&1
exit /b %errorlevel%

:autofind
rem 上面写死的 Python 路径失效时（版本升级），自动找最新的一个
for /d %%d in ("C:\Users\33617\.workbuddy\binaries\python\versions\*") do (
    if exist "%%d\python.exe" (
        set "PY=%%d\python.exe"
        set "PYW=%%d\pythonw.exe"
    )
)
exit /b 0

:nohome
echo  [失败] 找不到项目文件夹：D:\aaafslearning_new
pause
exit /b 1

:nopy
echo  [失败] 找不到 Python：
echo      %PY%
echo  如果换过 Python 版本，右键本文件 - 编辑，改 PY 和 PYW 两行路径。
pause
exit /b 1

:nopip
echo  [失败] flask 装不上，请检查网络，或手动执行：
echo      "%PY%" -m pip install flask
pause
exit /b 1
