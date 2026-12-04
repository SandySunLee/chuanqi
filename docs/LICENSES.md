# 许可证与版权声明

本项目包含多个独立许可的组件。以下声明基于各仓库原始许可文件（来源：`vendor/Crystal/LICENSE`、`LICENSE-MIT.txt`、`LICENSE-GPL-3.0.txt`、`THIRD-PARTY-NOTICES.md`、`vendor/Crystal.Database/LICENSE`）。

## 一、Crystal 引擎（vendor/Crystal）

Crystal 仓库**并非**整体采用单一许可，而是按路径区分（来源：`vendor/Crystal/LICENSE`）：

| 路径 | 许可 | 说明 |
|------|------|------|
| `Client/**`、`Shared/**` | MIT | 可修改与分发，需保留版权声明 |
| `Server/**`、`Server.MirForms/**`、`Tests/**` | GNU GPL v3 only | 仅本机运行不触发源码公开义务；分发二进制须提供完整对应源码 |
| 第三方依赖（SlimDX、Squish、Ionic.Zlib、WebView2、NAudio、log4net 等） | 各自许可 | 见 `THIRD-PARTY-NOTICES.md`，需保留上游声明 |

**单机使用说明**：本项目仅在用户本机运行服务端，不进行二进制分发，因此 GPL v3 的源码公开义务在"仅本机使用"情形下不触发（来源：GPL v3 关于分发的条款；具体法律判断以用户自身情况为准）。若日后分发编译产物，须遵守 GPL v3 提供完整对应源码。

## 二、Jev 数据库（vendor/Crystal.Database）

许可证：**The Unlicense**（公共领域奉献）（来源：`vendor/Crystal.Database/LICENSE` 原文 "This is free and unencumbered software released into the public domain"）。

可自由复制、修改、发布、使用、编译、销售或分发，无论源码或二进制、商业或非商业目的。

## 三、本项目新增内容

- 程序化占位素材（`tools/gen_placeholder_assets.py` 生成）：由本项目脚本原创绘制，无第三方素材引入。
- 工具脚本（`tools/WilBuilder`、`tools/build_assets.py`、`tools/verify_game.py`）：本项目原创。
- 文档与启动脚本：本项目原创。

## 四、原创性约束

本项目遵循用户确认的设计约束：不使用盛大传奇的源代码、美术素材、地图数据、文字内容；玩法机制借鉴，具体表达原创（来源：设计文档 v2）。

## 五、注意事项

`vendor/Crystal/THIRD-PARTY-NOTICES.md` 明确说明：其第三方依赖列表并非完整审计，分发前需自行核查依赖许可兼容性，尤其是 GPL 覆盖的服务端。
