# 传奇单机版（本地双进程）

基于 Crystal 引擎（`Suprcode/Crystal`）与 Jev 数据库（`Suprcode/Crystal.Database`）改造的 Windows 本地单机传奇类游戏。客户端与服务端均在本机运行，通过 `127.0.0.1:7000` 通信，不依赖公网。

## 一、环境要求

- Windows 操作系统
- .NET 8 SDK（含 ASP.NET Core 8.0 与 WindowsDesktop 8.0 运行时）
- Python 3.x + Pillow（仅首次部署生成素材时需要）

## 二、快速开始

### 首次部署

双击根目录 `部署游戏.bat`，它会：
1. 编译服务端与客户端
2. 部署 Jev 数据库（地图、任务、NPC、掉落等）
3. 程序化生成占位美术素材（无需 AI 积分）

### 启动游戏

双击根目录 `启动游戏.bat`，它会：
1. 启动本地服务端（标题 `Legend Server`，勿关闭）
2. 等待约 15 秒加载数据库
3. 启动客户端（标题 `Legend Client`）

### 登录

- 服务端配置 `Configs/Setup.ini` 中 `AllowNewAccount=True`，可在登录界面注册新账号。
- GM 密码在 `Setup.ini` 的 `GMPassword` 字段（默认见该文件，建议修改）。
- 退出顺序：先关客户端，再关服务端。

## 三、内容说明

- 地图 1704 张、任务 161 个、NPC 脚本 635 个、物品 53 件（详见 `docs/CONTENT-REPORT.md`）。
- 美术素材为程序化生成的占位图，版权清晰；后续可用 AI 精修替换。
- 等级上限 500 级（Jev 原生经验表）。

## 四、验证

```bash
python tools/verify_game.py
```

该脚本静态核实运行环境、引擎源码、数据库内容、配置与素材格式，输出 30 项检查结果。GUI 交互行为需目视确认。

## 五、许可证

见 `docs/LICENSES.md`。
