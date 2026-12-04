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
    echo 请先安装 .NET 8 SDK。
    pause
    exit /b 1
)

if not exist "%SERVERDIR%\Server.dll" (
    echo [错误] 未找到服务端程序，请先运行"部署游戏.bat"。
    echo 预期路径: %SERVERDIR%\Server.dll
    pause
    exit /b 1
)

if not exist "%CLIENTDIR%\Client.dll" (
    echo [错误] 未找到客户端程序，请先运行"部署游戏.bat"。
    echo 预期路径: %CLIENTDIR%\Client.dll
    pause
    exit /b 1
)

echo.
echo [1/3] 正在启动本地服务端...
cd /d "%SERVERDIR%"
start "Legend Server" "%DOTNET%" Server.dll

echo [2/3] 等待服务端加载数据库（约 15 秒）...
timeout /t 15 /nobreak >nul

echo [3/3] 正在启动客户端...
cd /d "%CLIENTDIR%"
start "Legend Client" "%DOTNET%" Client.dll

echo.
echo 启动完成。
echo   - 服务端窗口: 标题"Legend Server"（请勿关闭，关闭即停止游戏）
echo   - 客户端窗口: 标题"Legend Client"
echo   - 服务端日志: %SERVERDIR%Logs\
echo.
echo 退出游戏: 关闭客户端窗口后，再关闭服务端窗口。
echo.
pause
