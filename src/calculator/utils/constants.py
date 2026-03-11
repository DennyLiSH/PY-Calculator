"""应用常量和工具函数。"""

from pathlib import Path

# 应用信息
APP_NAME = "Python Calculator"
APP_VERSION = "1.0.0"

# 文件名
CONFIG_FILE = "config.json"
HISTORY_FILE = "history.json"

# 限制
MAX_EXPRESSION_LENGTH = 100
MAX_DISPLAY_DIGITS = 15
MAX_HISTORY_ENTRIES = 100

# 键盘快捷键映射
KEYBOARD_SHORTCUTS = {
    "toggle_theme": "<Control-t>",
    "toggle_history": "<Control-h>",
    "toggle_scientific": "<F9>",
    "clear": "<Escape>",
    "calculate": "<Return>",
    "copy": "<Control-c>",
    "paste": "<Control-v>",
}

# 按钮布局
STANDARD_BUTTONS = [
    ["MC", "MR", "M+", "M-", "C"],
    ["7", "8", "9", "/", "%"],
    ["4", "5", "6", "*", "√"],
    ["1", "2", "3", "-", "x²"],
    ["+/-", "0", ".", "+", "="],
]

SCIENTIFIC_BUTTONS = [
    ["sin", "cos", "tan", "log", "ln"],
    ["asin", "acos", "atan", "√", "x²"],
    ["(", ")", "π", "e", "n!"],
    ["x^y", "1/x", "abs", "EXP", "MOD"],
]


def ensure_dir(path: Path) -> Path:
    """确保目录存在，如果不存在则创建。

    Args:
        path: 目录路径。

    Returns:
        目录路径。
    """
    path.mkdir(parents=True, exist_ok=True)
    return path


__all__ = [
    "APP_NAME",
    "APP_VERSION",
    "CONFIG_FILE",
    "HISTORY_FILE",
    "MAX_EXPRESSION_LENGTH",
    "MAX_DISPLAY_DIGITS",
    "MAX_HISTORY_ENTRIES",
    "KEYBOARD_SHORTCUTS",
    "STANDARD_BUTTONS",
    "SCIENTIFIC_BUTTONS",
    "ensure_dir",
]
