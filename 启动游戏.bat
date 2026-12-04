@echo off
chcp 65001 >nul
title 传奇单机版 - 启动器

echo ============================================
echo   传奇单机版 - 本地双进程启动器
echo ============================================
echo.

set "DOTNET=C:\Program Files\dotnet\dotnet.exe"
set "ROOT=%~dp0"
set "SERVERDIR=%ROOT%game\Server"
set "CLIENTDIR=%ROOT%game\Client"

if not exist "%DOTNET%" (
    echo [错误] 未找到 .NET 运行时: %DOTNET%
    echo 请先安装 .NET 8 Runtime 或 SDK。
    pause
    exit /b 1
)

if not exist "%SERVERDIR%\Server.dll" (
    echo [错误] 未找到服务端程序，请先运行"部署游戏.bat"。
    pause
    exit /b 1
)

echo [1/3] 正在启动本地服务端...
cd /d "%SERVERDIR%"
start "传奇服务端" "%DOTNET%" Server.dll
if errorlevel 1 (
    echo [错误] 服务端启动失败。
    pause
    exit /b 1
)

echo [2/3] 等待服务端加载数据库（约 15 秒）...
timeout /t 15 /nobreak >nul

echo [3/3] 正在启动客户端...
cd /d "%CLIENTDIR%"
start "传奇客户端" "%DOTNET%" Client.dll
if errorlevel 1 (
    echo [错误] 客户端启动失败。
    pause
    exit /b 1
)

echo.
echo 启动完成。
echo   - 服务端窗口: 标题"传奇服务端"（请勿关闭，关闭即停止游戏）
echo   - 客户端窗口: 标题"传奇客户端"
echo   - 服务端日志: %SERVERDIR%Logs\
echo.
echo 退出游戏: 关闭客户端窗口后，再关闭服务端窗口。
echo.
pause
