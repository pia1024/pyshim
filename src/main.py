"""
PyShim 核心执行体 - 主程序入口
负责解析命令行参数，并根据指令类型决定输出内容
支持彩色输出（通过 ANSI 转义序列或 Windows API）
"""

import sys
import os

# 添加 src 目录到路径（便于开发调试）
# 【关键】同时支持全局安装和开发模式
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)

# 优先从 src 目录导入
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# 如果失败，尝试从父目录导入（全局安装模式）
try:
    import config
    import logic
except ImportError:
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
    import config
    import logic


class Color:
    """ANSI 颜色代码（Windows 10+ 支持）"""
    # 尝试启用 ANSI 支持（Windows 10）
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except:
        pass
    
    # 终端支持的颜色（如果启用 ANSI 失败则回退到纯文本）
    USE_COLOR = True
    
    RESET = '\033[0m'
    BOLD = '\033[1m'
    
    # 前景色
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # 高亮前景色
    LIGHT_RED = '\033[91m'
    LIGHT_GREEN = '\033[92m'
    LIGHT_YELLOW = '\033[93m'
    LIGHT_BLUE = '\033[94m'
    LIGHT_MAGENTA = '\033[95m'
    LIGHT_CYAN = '\033[96m'
    
    @classmethod
    def disable(cls):
        cls.USE_COLOR = False
    
    @classmethod
    def colorize(cls, text: str, color: str) -> str:
        if cls.USE_COLOR:
            return f"{color}{text}{cls.RESET}"
        return text
    
    @classmethod
    def success(cls, text: str) -> str:
        return cls.colorize(text, cls.GREEN)
    
    @classmethod
    def error(cls, text: str) -> str:
        return cls.colorize(text, cls.RED)
    
    @classmethod
    def info(cls, text: str) -> str:
        return cls.colorize(text, cls.CYAN)
    
    @classmethod
    def warning(cls, text: str) -> str:
        return cls.colorize(text, cls.YELLOW)
    
    @classmethod
    def highlight(cls, text: str) -> str:
        return cls.colorize(text, cls.BOLD + cls.LIGHT_CYAN)


def print_usage():
    """打印使用帮助（带彩色）"""
    logic.handle_help()


def main():
    """主函数"""
    # 禁用颜色的选项
    if len(sys.argv) > 1 and sys.argv[1] in ('--no-color', '-nc'):
        Color.disable()
        sys.argv.remove('--no-color')
        sys.argv.remove('-nc')
    
    # 【關鍵】current_env 不再用於 status 命令，保留用於 future 擴展
    current_env = config.get_current_env()  # 保留用於未來擴展
    
    # 解析命令
    if len(sys.argv) < 2:
        # 无参数，显示状态（自动检测当前实际环境）
        logic.handle_status(None)
        return
    
    command = sys.argv[1].lower()
    args = sys.argv[2:]
    
    if command in ("status", ""):
        # 查看状态（自动检测当前实际环境）
        logic.handle_status(None)
    
    elif command in ("list", "-l"):
        # 列出所有环境
        logic.handle_list()
    
    elif command in ("add", "-a"):
        # 添加环境
        logic.handle_add(args)
    
    elif command in ("del", "-d", "remove"):
        # 删除环境
        logic.handle_remove(args)
    
    elif command in ("use", "-u"):
        # 查看指定环境信息（带彩色输出）
        logic.handle_use(args)
    
    elif command in ("get", "-g"):
        # 获取环境的 Python 路径（用于脚本调用，返回纯路径）
        logic.handle_get(args)
    
    elif command in ("help", "-h", "--help"):
        # 帮助信息
        logic.handle_help()
    
    else:
        print(Color.error(f"[错误] 未知命令：{command}"))
        print("使用 'shim help' 查看可用命令")


if __name__ == "__main__":
    main()
