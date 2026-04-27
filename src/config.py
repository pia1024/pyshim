"""
PyShim 配置管理模块
负责配置文件的持久化管理，使用 JSON 格式存储于用户主目录下的 .pyshim 文件夹中
"""

import json
import os
from pathlib import Path
from typing import Dict, Optional


def get_config_path() -> Path:
    """获取配置文件路径（用户主目录下的 .pyshim/config.json）"""
    home_dir = Path.home()
    pyshim_dir = home_dir / ".pyshim"
    pyshim_dir.mkdir(exist_ok=True)
    return pyshim_dir / "config.json"


def load_config() -> Dict:
    """加载配置文件，如果不存在则返回空配置"""
    config_path = get_config_path()
    if config_path.exists():
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            # 如果文件损坏，返回空配置
            return {"environments": {}}
    else:
        return {"environments": {}}


def save_config(config: Dict) -> bool:
    """保存配置文件"""
    try:
        config_path = get_config_path()
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        return True
    except IOError as e:
        print(f"[错误] 保存配置文件失败: {e}")
        return False


def add_environment(alias: str, path: str) -> bool:
    """添加环境配置"""
    config = load_config()
    
    # 校验路径是否存在
    if not os.path.exists(path):
        print(f"[错误] 路径不存在: {path}")
        return False
    
    # 校验是否是有效的 Python 安装（检查 python.exe 或 python3.exe）
    python_exe = Path(path) / "python.exe"
    python3_exe = Path(path) / "python3.exe"
    if not python_exe.exists() and not python3_exe.exists():
        print(f"[警告] 该路径下未检测到 python.exe 或 python3.exe")
        # 仍然允许添加，因为有些 Python 安装可能位于其他位置
    
    config["environments"][alias] = path
    return save_config(config)


def remove_environment(alias: str) -> bool:
    """移除环境配置"""
    config = load_config()
    
    if alias not in config["environments"]:
        print(f"[错误] 环境 '{alias}' 不存在")
        return False
    
    del config["environments"][alias]
    return save_config(config)


def get_environment_path(alias: str) -> Optional[str]:
    """获取指定别名的路径"""
    config = load_config()
    return config["environments"].get(alias)


def list_environments() -> Dict[str, str]:
    """列出所有已注册的环境"""
    config = load_config()
    return config.get("environments", {})


def get_current_env_file() -> Path:
    """获取当前激活环境记录文件的路径"""
    home_dir = Path.home()
    pyshim_dir = home_dir / ".pyshim"
    return pyshim_dir / "current_env.txt"


def set_current_env(alias: str) -> None:
    """设置当前激活的环境"""
    env_file = get_current_env_file()
    with open(env_file, 'w', encoding='utf-8') as f:
        f.write(alias)


def get_current_env() -> Optional[str]:
    """获取当前激活的环境别名"""
    env_file = get_current_env_file()
    if env_file.exists():
        try:
            with open(env_file, 'r', encoding='utf-8') as f:
                return f.read().strip()
        except IOError:
            return None
    return None
