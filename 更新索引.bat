@echo off
chcp 936 >nul 2>&1
setlocal
title 更新知识库索引

set "HOME=%~dp0"
if not exist "%HOME%vault\" set "HOME=D:\aaafslearning_new\"
if not exist "%HOME%vault\" goto nohome
cd /d "%HOME%"

set "PY=C:\Users\33617\.workbuddy\binaries\python\versions\3.13.12\python.exe"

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
