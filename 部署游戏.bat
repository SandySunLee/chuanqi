@echo off
chcp 65001 >nul
title 传奇单机版 - 部署脚本

echo ============================================
echo   传奇单机版 - 从源码编译并部署
echo ============================================
echo.

set "DOTNET=C:\Program Files\dotnet\dotnet.exe"
set "ROOT=%~dp0"
set "CRYSTAL=%ROOT%vendor\Crystal"
set "DB=%ROOT%vendor\Crystal.Database\Jev"
set "GAME=%ROOT%game"

if not exist "%DOTNET%" (
    echo [错误] 未找到 .NET SDK: %DOTNET%
    echo 请先安装 .NET 8 SDK。
    pause
    exit /b 1
)

if not exist "%CRYSTAL%\Legend of Mir.sln" (
    echo [错误] 未找到 Crystal 源码，请先克隆到 vendor\Crystal。
    pause
    exit /b 1
)

if not exist "%DB%\Server.MirDB" (
    echo [错误] 未找到 Jev 数据库，请先克隆 Crystal.Database 到 vendor\Crystal.Database。
    pause
    exit /b 1
)

echo [1/5] 编译服务端...
cd /d "%CRYSTAL%"
"%DOTNET%" build "Server.MirForms\Server.csproj" -c Release --nologo
if errorlevel 1 ( echo [错误] 服务端编译失败。 & pause & exit /b 1 )

echo [2/5] 编译客户端...
"%DOTNET%" build "Client\Client.csproj" -c Release --nologo
if errorlevel 1 ( echo [错误] 客户端编译失败。 & pause & exit /b 1 )

echo [3/5] 部署编译产物...
if not exist "%GAME%\Server" mkdir "%GAME%\Server"
if not exist "%GAME%\Client" mkdir "%GAME%\Client"
xcopy /E /Y /Q "%CRYSTAL%\Build\Server\Release\*" "%GAME%\Server\" >nul
xcopy /E /Y /Q "%CRYSTAL%\Build\Client\Release\*" "%GAME%\Client\" >nul

echo [4/5] 部署 Jev 数据库...
xcopy /E /Y /Q "%DB%\Configs\*" "%GAME%\Server\Configs\" >nul
xcopy /E /Y /Q "%DB%\Envir\*" "%GAME%\Server\Envir\" >nul
xcopy /E /Y /Q "%DB%\Maps\*" "%GAME%\Server\Maps\" >nul
copy /Y "%DB%\Server.MirDB" "%GAME%\Server\" >nul

echo [5/5] 生成占位美术素材（无需 AI 积分）...
where python >nul 2>&1
if errorlevel 1 (
    echo [警告] 未找到 Python，跳过素材生成。游戏可启动但无画面。
) else (
    cd /d "%ROOT%"
    python tools\gen_placeholder_assets.py tools\_frames
    if errorlevel 1 ( echo [警告] 素材生成失败。 )
    python tools\build_assets.py
    if errorlevel 1 ( echo [警告] 素材转换失败。 )
)

echo.
echo 部署完成。现在可以运行"启动游戏.bat"开始游戏。
echo 素材为程序化占位图，可后续用 AI 精修替换。
echo.
pause
