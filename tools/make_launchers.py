# -*- coding: utf-8 -*-
"""生成三个双击即用的 .bat 启动器（GBK + CRLF，兼容中文 cmd）"""
from pathlib import Path

ROOT = Path("D:/aaafslearning_new")

PY = r"C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\python.exe"
PYW = r"C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\pythonw.exe"

HEAD = r"""@echo off
chcp 936 >nul 2>&1
setlocal
title {title}

rem ===== 定位项目目录：本文件所在目录优先，其次用固定路径 =====
set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY={py}"
set "PYW={pyw}"
set "PORT=8765"
set "URL=http://127.0.0.1:%PORT%"
"""

START = r"""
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
"""

STOP = r"""@echo off
chcp 936 >nul 2>&1
setlocal enabledelayedexpansion
title 停止知识库服务
set "PORT=8765"
set "KILLED="
for /f "tokens=5" %%a in ('netstat -ano -p TCP ^| findstr /c:"127.0.0.1:%PORT%" ^| findstr /c:"LISTENING"') do (
    taskkill /f /pid %%a >nul 2>&1
    set "KILLED=1"
)
if defined KILLED (
    echo  已停止知识库服务。
) else (
    echo  当前没有在运行的知识库服务。
)
timeout /t 2 /nobreak >nul
exit /b 0
"""

REINDEX = r"""@echo off
chcp 936 >nul 2>&1
setlocal
title 更新知识库索引

set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY={py}"

echo  正在扫描 vault 里新增/改动过的文件，更新检索索引 ...
echo  （只处理有变化的文件；如果一次加了很多 PDF，可能要几分钟）
echo.
"%PY%" "%HOME%tools\kb_index.py"
echo.
echo  完成。按任意键关闭本窗口。
pause >nul
exit /b 0

:nohome
echo  [失败] 找不到项目文件夹：D:\aaafslearning_new
pause
exit /b 1
"""

INBOX = r"""@echo off
chcp 936 >nul 2>&1
setlocal
title 导入新论文到知识库

set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY={py}"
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
"""

files = {
    "启动知识库.bat": HEAD.format(title="小样本学习知识库", py=PY, pyw=PYW) + START,
    "停止知识库.bat": STOP,
    "更新索引.bat": REINDEX.replace("{py}", PY),
    "导入新论文.bat": INBOX.replace("{py}", PY),
}

for name, text in files.items():
    p = ROOT / name
    with open(p, "w", encoding="gbk", newline="\r\n") as f:
        f.write(text)
    print("写出", p.name, p.stat().st_size, "字节")
