# 🐍 PyShim - Windows Python 環境管理器

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

**轻量级 · 易用 · 彩色输出 · 即开即用**

[中文](README.md) | [English](README_EN.md)

</div>

---

## 📋 目录

- [🚀 项目简介](#-项目简介)
- [✨ 核心功能](#-核心功能)
- [📦 快速开始](#-快速开始)
- [📖 使用文档](#-使用文档)
- [🔧 配置说明](#-配置说明)
- [💡 使用场景](#-使用场景)
- [🏗️ 项目结构](#-项目结构)
- [🤝 贡献指南](#-贡献指南)
- [📜 许可证](#-许可证)

---

## 🚀 项目简介

**PyShim** 是一款专为 Windows 平台设计的轻量级 Python 环境管理工具。它允许你轻松管理多个 Python 版本，并快速在不同环境中切换。

### 为什么需要 PyShim？

- 🐌 **传统方式的痛点**：手动修改系统 PATH 环境变量繁琐且容易出错
- 🔀 **多版本需求**：开发不同项目时需要不同的 Python 版本或虚拟环境
- ⚡ **效率优先**：一键切换环境，无需重启命令行窗口
- 🎨 **体验优化**：彩色输出让信息更易读，支持 Windows 终端

### 核心特点

| 特性 | 说明 |
|------|------|
| **轻量级** | 纯 Python 实现，无需额外依赖 |
| **便携性** | 配置文件存储在用户主目录，不污染系统 |
| **彩色输出** | ANSI 转义序列 + Windows API 双支持 |
| **批处理集成** | 提供 .bat/.cmd 脚本方便在批处理中使用 |
| **跨版本兼容** | 支持 Python 3.7+ 的所有版本 |

---

## ✨ 核心功能

### 📌 环境管理

```
✅ 添加 Python 环境     shim add <别名> <路径>
✅ 删除 Python 环境     shim remove <别名>
✅ 列出所有环境       shim list
✅ 查看当前状态       shim status
✅ 获取环境路径       shim get <别名>
```

### 🔄 环境切换

```bash
# 方法 1: 使用 shset.cmd (设置当前环境)
shset.cmd <别名>

# 方法 2: 使用 shact.cmd (激活当前环境)
shact.cmd <别名>
```

### 🎨 彩色输出

PyShim 自动检测终端支持并提供丰富的彩色输出：

| 颜色 | 用途 |
|------|------|
| 🟢 **绿色** | 成功操作 / 当前环境 |
| 🔴 **红色** | 错误信息 |
| 🟡 **黄色** | 警告提示 |
| 🔵 **青色** | 一般信息 |
| ⚪ **白色加粗** | 高亮重点内容 |

### 💾 配置持久化

- 配置文件：`%USERPROFILE%\.pyshim\config.json`
- 当前环境记录: `%USERPROFILE%\.pyshim\current_env.txt`
- 数据隔离：不会修改系统注册表或全局环境变量

---

## 📦 快速开始

### 前置要求

- Windows 10/11 (推荐)
- Python 3.7 或更高版本
- 一个或多个已安装的 Python 环境

### 安装步骤

#### 方法 1: 直接下载 (推荐)

```bash
# 1. 克隆或下载本项目到本地
git clone https://github.com/<your-username>/pyshim.git
cd pyshim

# 2. 将 shim.bat 添加到系统 PATH (可选但推荐)
#    复制 shim.bat 到任意已加入 PATH 的目录，或直接使用该文件

# 3. 测试安装
shim.bat --help
```

#### 方法 2: 创建快捷方式

1. 将 `shim.bat` 复制到 `%USERPROFILE%\bin\` 或其他在 PATH 中的目录
2. 将 `shset.cmd` 和 `shact.cmd` 放在同一位置
3. 现在可以直接使用 `shim` 命令了

---

## 📖 使用文档

### 基础命令参考

#### 1. 显示帮助信息

```bash
shim --help
shim -h
```

**输出示例：**
```
┌─────────────────────────────────────────────┐
│        PyShim - Python Environment Manager  │
└─────────────────────────────────────────────┘

用法:
  shim                  显示当前环境状态
  shim list             列出所有已管理的环境
  shim add <别名> <路径>  添加新的 Python 环境
  shim remove <别名>    删除已管理的环境
  shim get <别名>       获取指定环境的路径
  shim status           显示当前状态 (与无参数相同)
  shim --no-color       禁用彩色输出
```

#### 2. 查看当前状态

```bash
shim
# 或
shim status
```

**输出示例：**
```
╭──────────────────────────────────────────╮
│         PyShim - 环境状态                 │
╰──────────────────────────────────────────╯

当前环境: python39 ★

已管理环境:
────────────────────────────────────────────
  [★] python39     → C:\Python39
  [ ] python310    → C:\Python310
  [ ] pyenv-win    → C:\Users\User\.pyenv\pyenv-win\versions\3.11.0
────────────────────────────────────────────
```

#### 3. 列出所有环境

```bash
shim list
```

#### 4. 添加新环境

```bash
# 基本语法
shim add <别名> <Python 安装路径>

# 实际示例
shim add python39 C:\Python39
shim add python310 D:\Software\Python\3.10.0
shim add venv_myproject C:\Projects\myapp\venv
```

**注意事项：**
- 路径必须是有效的目录
- 目录下应包含 `python.exe` 或 `python3.exe`
- 别名不能使用空格，建议使用字母、数字、下划线

#### 5. 删除环境

```bash
# 从管理中移除 (不会卸载 Python!)
shim remove python39
```

#### 6. 获取环境路径

```bash
# 用于批处理脚本中捕获路径
for /f "delims=" %i in ('shim get python39') do set PYTHON_HOME=%i
echo %PYTHON_HOME%
```

### 高级功能

#### 切换环境的完整流程

```batch
@echo off
REM 示例：切换 Python 环境并运行脚本

REM 1. 设置环境变量指向目标 Python
shset.cmd python39

REM 2. 验证当前环境
shim

REM 3. 现在可以使用该环境的 Python
python --version
pip list

REM 4. 运行你的脚本
python my_script.py
```

#### 在批处理中动态切换

```batch
@echo off
setlocal EnableDelayedExpansion

REM 根据配置选择 Python 版本
if "%USE_PYTHON%"=="39" (
    shact.cmd python39
) else if "%USE_PYTHON%"=="310" (
    shact.cmd python310
)

REM 执行后续命令
python run_tests.py
```

---

## 🔧 配置说明

### 配置文件位置

```
%USERPROFILE%\.pyshim\
├── config.json          # 存储所有环境配置
└── current_env.txt      # 当前激活的环境记录
```

### config.json 格式

```json
{
  "environments": {
    "python39": "C:\\Python39",
    "python310": "D:\\Software\\Python\\3.10.0",
    "pyenv_win": "C:\\Users\\User\\.pyenv\\pyenv-win\\versions\\3.11.0"
  }
}
```

### 环境变量 (由 shset.cmd/shact.cmd 设置)

| 变量名 | 说明 |
|--------|------|
| `PYTHON_PATH` | 当前 Python 安装路径 |
| `PATH` | 包含 Python 及其 Scripts 目录 |
| `PYTHONHOME` | Python 主目录 (对嵌入式 Python 重要) |

---

## 💡 使用场景

### 场景 1: 多项目开发

```bash
# 项目 A 需要 Python 3.9
shim add project_a C:\Python39
shset.cmd project_a
python -m pip install django==3.2

# 项目 B 需要 Python 3.11
shim add project_b C:\Python311
shset.cmd project_b
python -m pip install django==4.2
```

### 场景 2: CI/CD 集成

```yaml
# GitHub Actions 示例
- name: Setup Python Environment
  run: |
    cd path/to/pyshim
    shset.cmd python39
    
- name: Run Tests
  run: |
    python -m pytest tests/
```

### 场景 3: 与虚拟环境配合使用

```bash
# 先选择基础 Python 版本
shim add base_39 C:\Python39
shset.cmd base_39

# 创建虚拟环境
python -m venv myproject_venv

# 将虚拟环境也添加到 PyShim 管理
shim add myproject C:\Projects\myproject_venv
shset.cmd myproject
```

### 场景 4: 测试不同 Python 版本的兼容性

```batch
@echo off
set VERSIONS=python38 python39 python310 python311

for %%V in (%VERSIONS%) do (
    echo Testing with !%%V!...
    shset.cmd %%V
    python --version
    python -c "import sys; print(f'Version: {sys.version}')"
    
    REM 运行你的测试
    python compatibility_test.py
    echo.
)
```

---

## 🏗️ 项目结构

```
pyshim/
├── README.md                    # 项目说明文档
├── LICENSE                      # 开源许可证
├── shim.bat                     # 主入口批处理文件
├── shset.cmd                    # 设置环境变量脚本
├── shact.cmd                    # 激活环境脚本
├── install.bat                  # 安装脚本
├── 項目啟動.cmd                 # 开发启动脚本
└── src/
    ├── __init__.py
    ├── main.py                  # 程序入口 (命令行解析)
    ├── logic.py                 # 业务逻辑层
    └── config.py                # 配置管理层
```

### 模块职责

| 模块 | 职责 |
|------|------|
| `main.py` | 解析命令行参数，调用对应功能，处理彩色输出 |
| `logic.py` | 封装添加、删除、列表、切换等核心业务逻辑 |
| `config.py` | 读写配置文件，环境管理的持久化操作 |

</div>