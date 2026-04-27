# 🐍 PyShim - Windows Python Environment Manager

<div align="center">

![Python Version](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)

**Lightweight · Easy to Use · Colorful Output · Ready to Use**

[English](README_EN.md) | [中文](README.md)

</div>

---

## 📋 Table of Contents

- [🚀 Introduction](#-introduction)
- [✨ Features](#-features)
- [📦 Quick Start](#-quick-start)
- [📖 Documentation](#-documentation)
- [💡 Use Cases](#-use-cases)
- [🏗️ Project Structure](#-project-structure)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)

---

## 🚀 Introduction

**PyShim** is a lightweight Python environment management tool designed for the Windows platform. It allows you to easily manage multiple Python versions and switch between environments quickly.

### Why PyShim?

- **Traditional pain points**: Manually modifying system PATH environment variables is cumbersome and error-prone
- **Multi-version needs**: Different projects require different Python versions or virtual environments
- **Efficiency first**: One-click environment switching without restarting the command line
- **Optimized experience**: Colorful output makes information easier to read, supports Windows terminals

### Key Features

| Feature | Description |
|---------|-------------|
| **Lightweight** | Pure Python implementation, no extra dependencies |
| **Portable** | Config files stored in user home directory, no system pollution |
| **Colorful Output** | ANSI escape sequences + Windows API dual support |
| **Batch Integration** | Provides .bat/.cmd scripts for easy batch file usage |
| **Cross-Version Compatible** | Supports all Python 3.7+ versions |

---

## ✨ Features

### Environment Management

```
✅ Add Python environment    shim add <alias> <path>
✅ Remove Python environment  shim remove <alias>
✅ List all environments      shim list
✅ View current status        shim status
✅ Get environment path       shim get <alias>
```

### Environment Switching

```bash
# Method 1: Using shset.cmd (set current environment)
shset.cmd <alias>

# Method 2: Using shact.cmd (activate current environment)
shact.cmd <alias>
```

### Colorful Output

PyShim automatically detects terminal support and provides rich colorful output:

| Color | Usage |
|-------|-------|
| 🟢 **Green** | Success operations / Current environment |
| 🔴 **Red** | Error messages |
| 🟡 **Yellow** | Warnings |
| 🔵 **Cyan** | General information |
| ⚪ **White Bold** | Highlighted content |

### Persistent Configuration

- Config file: `%USERPROFILE%\.pyshim\config.json`
- Current env record: `%USERPROFILE%\.pyshim\current_env.txt`
- Data isolation: Does not modify system registry or global environment variables

---

## 📦 Quick Start

### Prerequisites

- Windows 10/11 (recommended)
- Python 3.7 or higher
- One or more installed Python environments

### Installation

#### Method 1: Direct Download (Recommended)

```bash
# 1. Clone or download this repository
git clone https://github.com/<your-username>/pyshim.git
cd pyshim

# 2. Add shim.bat to system PATH (optional but recommended)
#    Copy shim.bat to any directory already in PATH, or use it directly

# 3. Test installation
shim.bat --help
```

#### Method 2: Create Shortcut

1. Copy `shim.bat` to `%USERPROFILE%\bin\` or another directory in PATH
2. Place `shset.cmd` and `shact.cmd` in the same location
3. Now you can use the `shim` command directly!

---

## 📖 Documentation

### Basic Commands Reference

#### 1. Display Help Information

```bash
shim --help
shim -h
```

#### 2. View Current Status

```bash
shim
# or
shim status
```

#### 3. List All Environments

```bash
shim list
```

#### 4. Add New Environment

```bash
# Basic syntax
shim add <alias> <Python_installation_path>

# Examples
shim add python39 C:\Python39
shim add python310 D:\Software\Python\3.10.0
shim add venv_myproject C:\Projects\myapp\venv
```

**Notes:**
- Path must be a valid directory
- Directory should contain `python.exe` or `python3.exe`
- Alias cannot contain spaces; use letters, numbers, underscores

#### 5. Remove Environment

```bash
# Remove from management (does NOT uninstall Python!)
shim remove python39
```

#### 6. Get Environment Path

```bash
# Used in batch scripts to capture paths
for /f "delims=" %i in ('shim get python39') do set PYTHON_HOME=%i
echo %PYTHON_HOME%
```

### Advanced Usage

#### Complete Environment Switching Flow

```batch
@echo off
REM Example: Switch Python environment and run script

REM 1. Set environment variable to target Python
shset.cmd python39

REM 2. Verify current environment
shim

REM 3. Now you can use that Python version
python --version
pip list

REM 4. Run your script
python my_script.py
```

---

## 💡 Use Cases

### Use Case 1: Multi-Project Development

```bash
# Project A needs Python 3.9
shim add project_a C:\Python39
shset.cmd project_a
python -m pip install django==3.2

# Project B needs Python 3.11
shim add project_b C:\Python311
shset.cmd project_b
python -m pip install django==4.2
```

### Use Case 2: CI/CD Integration

```yaml
# GitHub Actions example
- name: Setup Python Environment
  run: |
    cd path/to/pyshim
    shset.cmd python39
    
- name: Run Tests
  run: |
    python -m pytest tests/
```

### Use Case 3: Working with Virtual Environments

```bash
# First select base Python version
shim add base_39 C:\Python39
shset.cmd base_39

# Create virtual environment
python -m venv myproject_venv

# Add virtual environment to PyShim management
shim add myproject C:\Projects\myproject_venv
shset.cmd myproject
```

### Use Case 4: Testing Compatibility Across Python Versions

```batch
@echo off
set VERSIONS=python38 python39 python310 python311

for %%V in (%VERSIONS%) do (
    echo Testing with !%%V!...
    shset.cmd %%V
    python --version
    
    REM Run your tests
    python compatibility_test.py
    echo.
)
```

---

## 🏗️ Project Structure

```
pyshim/
├── README.md                    # Project documentation
├── LICENSE                      # Open source license
├── shim.bat                     # Main entry batch file
├── shset.cmd                    # Set environment variables script
├── shact.cmd                    # Activate environment script
├── install.bat                  # Installation script
└── src/
    ├── __init__.py
    ├── main.py                  # Program entry point (CLI parsing)
    ├── logic.py                 # Business logic layer
    └── config.py                # Configuration management layer
```

### Module Responsibilities

| Module | Responsibility |
|--------|----------------|
| `main.py` | Parse command line arguments, call corresponding functions, handle colorful output |
| `logic.py` | Encapsulate core business logic: add, remove, list, switch operations |
| `config.py` | Read/write config files, persistent operations for environment management |

---

## 🤝 Contributing

Issues and Pull Requests are welcome!

### Development Setup

```bash
# 1. Fork this repository
# 2. Clone locally
git clone https://github.com/<your-username>/pyshim.git
cd pyshim

# 3. Create a new branch
git checkout -b feature/your-feature-name

# 4. Develop and test
python src/main.py --help

# 5. Commit changes
git add .
git commit -m "feat: add new feature"

# 6. Push and submit PR
git push origin feature/your-feature-name
```

### Commit Conventions

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation updates
- `style`: Code formatting changes
- `refactor`: Refactoring
- `test`: Test related
- `chore`: Build/tool related

---

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

## 👨‍💻 Author

- **Shampoo** - _Developer_

## 🙏 Acknowledgments

Thanks to all users and developers who have contributed to this project!

---

<div align="center">

**If you like this project, please give it a ⭐ Star!**

Made with ❤️ by Shampoo 🐱

</div>
