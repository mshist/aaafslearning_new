@echo off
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
