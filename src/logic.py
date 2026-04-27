"""
PyShim 业务逻辑模块
封装核心业务逻辑，包括添加、删除、列出环境以及切换环境的操作
支持彩色输出和生成 PATH 设置指令供批处理捕获
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, Optional

import config


class Color:
    """彩色输出支持"""
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except:
        pass
    
    USE_COLOR = True
    RESET = '\033[0m'
    GREEN = '\033[32m'
    RED = '\033[31m'
    YELLOW = '\033[33m'
    CYAN = '\033[36m'
    BOLD = '\033[1m'
    
    @classmethod
    def disable(cls):
        cls.USE_COLOR = False
    
    @classmethod
    def c(cls, text: str, color: str) -> str:
        return f"{color}{text}{cls.RESET}" if cls.USE_COLOR else text
    
    @classmethod
    def success(cls, text: str) -> str:
        return cls.c(f"✓ {text}", cls.GREEN)
    
    @classmethod
    def error(cls, text: str) -> str:
        return cls.c(f"✗ {text}", cls.RED)
    
    @classmethod
    def info(cls, text: str) -> str:
        return cls.c(text, cls.CYAN)
    
    @classmethod
    def warning(cls, text: str) -> str:
        return cls.c(f"⚠ {text}", cls.YELLOW)
    
    @classmethod
    def highlight(cls, text: str) -> str:
        return cls.c(text, cls.BOLD + cls.CYAN)
    
    @classmethod
    def bold(cls, text: str) -> str:
        return cls.c(text, cls.BOLD)


def validate_path(path: str) -> tuple[bool, str]:
    """验证路径是否有效"""
    if not path:
        return False, "路径不能为空"
    
    if not os.path.exists(path):
        return False, f"路径不存在：{path}"
    
    if not os.path.isdir(path):
        return False, f"不是有效目录：{path}"
    
    python_exe = Path(path) / "python.exe"
    python3_exe = Path(path) / "python3.exe"
    
    if not python_exe.exists() and not python3_exe.exists():
        return False, f"该目录下未找到 python.exe"
    
    return True, ""


def format_environment_list(environments: Dict[str, str], current_alias: Optional[str]) -> str:
    """格式化环境列表输出（带彩色）"""
    if not environments:
        return Color.info("[信息] 暂无已管理的环境\n请使用 'shim add <環境别名> <路径>' 添加环境")
    
    lines = ["", Color.bold("已管理环境:"), "-" * 40]
    
    for alias, path in sorted(environments.items()):
        marker = Color.c("★", Color.GREEN) if alias == current_alias else " "
        display_path = path if len(path) <= 35 else "..." + path[-32:]
        
        if alias == current_alias:
            lines.append(Color.c(f"  [{marker}] {alias:12} → {display_path}", Color.GREEN + Color.BOLD))
        else:
            lines.append(f"  [{marker}] {alias:12} → {display_path}")
    
    lines.append("-" * 40)
    
    if current_alias:
        lines.append(f"\n当前环境：{Color.highlight(current_alias)}")
    
    lines.append("")
    return "\n".join(lines)


def format_list_output(environments: Dict[str, str]) -> str:
    """格式化 list 命令的输出（带彩色）"""
    if not environments:
        return Color.info("[信息] 暂无已注册的环境")
    
    lines = ["", Color.bold("已注册环境:"), "-" * 50]
    
    for alias, path in sorted(environments.items()):
        lines.append(f"  {Color.highlight(alias):15} : {path}")
    
    lines.append("-" * 50)
    lines.append("")
    
    return "\n".join(lines)


def handle_status(current_alias: Optional[str]) -> None:
    """处理状态查看命令 - 显示当前环境、Python 版本和路径"""
    environments = config.list_environments()
    
    print("已管理环境:\n")
    print("-" * 60)
    
    # 【關鍵】檢測當前 PATH 中的 Python 並匹配環境
    detected_python = ""
    
    try:
        result = subprocess.run(
            ["python", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and "python" in result.stdout.lower():
            # 獲取當前 python.exe 的路徑 - **只取第一個有效 Python**
            where_output = subprocess.check_output(["where", "python"], text=True).strip()
            lines = where_output.split("\n")
            
            # 篩選出有效的 python.exe（排除 .bat 和 WindowsApps）
            valid_paths = []
            for line in lines:
                line = line.strip()
                if line and line.endswith("python.exe"):
                    # 檢查文件是否存在
                    if Path(line).exists():
                        valid_paths.append(line)
            
            if valid_paths:
                which_python = valid_paths[0]  # 取第一個有效的 python.exe
                detected_python = result.stdout.strip()
                
                # 【修正】從 python.exe 所在目錄提取環境根目錄
                # G:\CoPaw\Python312\python.exe → G:\CoPaw\Python312 (正確)
                detected_path = str(Path(which_python).parent)
            else:
                detected_path = None
    except (subprocess.TimeoutExpired, subprocess.SubprocessError, Exception):
        pass
    
    # 遍歷所有環境並顯示詳細信息
    for alias, path in sorted(environments.items()):
        is_current = "  "
        
        # 如果此環境是當前實際使用的，標記為 [★]
        if detected_path and Path(path).resolve() == Path(detected_path).resolve():
            is_current = "[★]"
        
        # 獲取 Python 版本
        python_exe = Path(path) / "python.exe" if Path(path).joinpath("python.exe").exists() else Path(path) / "python3.exe"
        version_info = get_python_version(python_exe)
        
        # 簡單顏色支持
        if is_current == "[★]":
            print(f"\033[1;32m{is_current} \033[0m \033[1;36m{alias:<15}\033[0m → {path}")
        else:
            print(f"{is_current} {alias:<15} → {path}")
        
        if version_info:
            print(f"                 {version_info}")
        else:
            print(f"                 \033[31m版本未知\033[0m")
        print("-" * 60)
    
    # 顯示當前實際使用的環境信息
    print("")
    if detected_path:
        # 查找對應的別名
        matching_alias = None
        for alias, path in environments.items():
            if Path(path).resolve() == Path(detected_path).resolve():
                matching_alias = alias
                break
        
        if matching_alias:
            print(f"\033[1m當前環境：\033[0m \033[1;36m{matching_alias}\033[0m")
        else:
            print(f"\033[1m當前環境：\033[0m \033[90m未註冊 ({detected_path})\033[0m")
        
        print(f"\033[1mPython 路徑：\033[0m {detected_path}")
        print(f"\033[1mPython 版本：\033[0m {detected_python if detected_python else '未知'}")
    else:
        print(f"\033[33m無法檢測當前環境\033[0m")
        print(f"\033[90m提示：確保 python.exe 在系統 PATH 中\033[0m")
    
    print("")


def handle_add(args: list[str]) -> None:
    """处理添加环境命令"""
    if len(args) < 2:
        print(Color.error("用法：shim add <環境别名> <路径>"))
        print(Color.info("示例：shim add py312 G:\\Python312"))
        return
    
    alias = args[0]
    path = args[1]
    
    if not alias.replace("_", "").isalnum():
        print(Color.error("别名只能包含字母、数字和下划线"))
        return
    
    valid, error = validate_path(path)
    if not valid:
        print(Color.error(error))
        return
    
    if config.add_environment(alias, path):
        print(Color.success(f"已添加环境 '{alias}' → {path}"))
    else:
        print(Color.error("保存配置失败"))


def handle_remove(args: list[str]) -> None:
    """处理删除环境命令"""
    if len(args) < 1:
        print(Color.error("用法：shim del <别名>"))
        return
    
    alias = args[0]
    
    if config.remove_environment(alias):
        print(Color.success(f"环境 '{alias}' 已移除"))
    else:
        print(Color.error("移除环境失败"))


def handle_list() -> None:
    """处理列出所有环境命令"""
    environments = config.list_environments()
    print(format_list_output(environments))


def handle_use(args: list[str]) -> None:
    """
    【暫時未實現】環境切換功能
    當前用途：僅供主人後續自行修復
    
    TODO: 實現環境切換邏輯
    - 根據環境別名獲取 python.exe 路徑
    - 打印 PATH 設置腳本供批處理捕獲（如 shim.bat）
    
    目前此命令僅輸出提示信息
    """
    if len(args) < 1:
        print(Color.error("用法：shset <環境別名>"))
        print(Color.warning("⚠️ 請使用 'shset <環境別名>' 設置"))
        return
    
    alias = args[0]
    path = config.get_environment_path(alias)
    
    if not path:
        print(Color.error(f"环境 '{alias}' 不存在"))
        print(Color.info("可用环境:"))
        for env_alias in config.list_environments().keys():
            print(f"  - {env_alias}")
        return




def handle_get(args: list[str]) -> None:
    r"""
    获取指定环境的 Python 路径
    
    用法：
    - shim get <環境别名>              - 输出纯路径（如 D:\Python\Anaconda3）
    
    方便批处理调用：
    - 直接调用：for /f "delims=" %i in ('shim get anaconda') do ...
    """
    if len(args) < 1:
        print(Color.error("用法：shim get <别名>"))
        print(Color.info("示例：shim get anaconda"))
        return
    
    alias = args[0]
    path = config.get_environment_path(alias)
    
    if not path:
        print(Color.error(f"错误：环境 '{alias}' 不存在"))
        print(Color.info("可用环境:"))
        for env_alias in sorted(config.list_environments().keys()):
            print(f"  - {env_alias}")
        sys.exit(1)
    
    valid, error = validate_path(path)
    if not valid:
        print(Color.error(f"错误：{error}"))
        sys.exit(1)
    
    # 输出纯路径
    print(path)


def get_python_version(python_exe: Path) -> str:
    """获取 Python 可执行文件的版本"""
    try:
        import subprocess
        result = subprocess.run(
            [str(python_exe), "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError, Exception):
        pass
    return ""


def handle_help() -> None:
    """显示帮助信息（带彩色）"""
    help_text = [
        "",
        Color.bold("PyShim") + " - " + Color.highlight("Windows Python 环境管理器"),
        "=" * 50,
        "",
        Color.bold("用法:") + "\t" + "shim [命令] [参数]",
        "",
        Color.bold("命令:"),
        "  " + Color.c("shim status", Color.CYAN) + "\t\t查看当前环境和所有已注册的环境详情",
        "  " + Color.c("shim list", Color.CYAN) + "\t\t列出所有已注册的环境别名和路径",
        "  " + Color.c("shim add <環境别名> <路徑>", Color.CYAN) + "\t添加新的 Python 环境",
        "  " + Color.c("shim del <環境别名>", Color.CYAN) + "\t\t删除已注册的环境",
        "  " + Color.c("shim get <環境别名>", Color.CYAN) + "\t\t\t獲取指定环境的 Python 路徑",
        "  " + Color.c("shset <環境别名>", Color.CYAN) + "\t\t环境切换功能",
        "  " + Color.c("shim help", Color.CYAN) + "\t\t显示此帮助信息",
        "",
        Color.bold("示例:"),
        "  " + Color.c("shim add python312 G:\\python312", Color.GREEN),
        "  " + Color.c("shim list", Color.GREEN),
        "  " + Color.c("shim get anaconda", Color.GREEN) + "\t\t\t輸出純路徑",
        "  " + Color.c("shim del myenv", Color.GREEN),
        "  " + Color.c("shset python312", Color.GREEN),
        "",
        Color.bold("提示:"),
        "  • 使用 'shim status' 查看所有环境及其 Python 版本",
        "  • 使用 'shim get <環境别名>' 獲取純路徑（方便批處理調用）",
        "  • 使用 'shset <環境别名>' 环境切换功能",
        "  • 使用 " + Color.c("--no-color", Color.YELLOW) + " 禁用彩色输出",
        "",
        "=" * 50,
        ""
    ]
    print("\n".join(help_text))
