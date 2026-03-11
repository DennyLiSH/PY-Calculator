"""工具函数模块。"""

from .constants import (
    APP_NAME,
    APP_VERSION,
    CONFIG_FILE,
    HISTORY_FILE,
    KEYBOARD_SHORTCUTS,
    MAX_DISPLAY_DIGITS,
    MAX_EXPRESSION_LENGTH,
    MAX_HISTORY_ENTRIES,
    SCIENTIFIC_BUTTONS,
    STANDARD_BUTTONS,
    ensure_dir,
)
from .persistence import (
    load_history,
    load_json,
    load_settings,
    save_history,
    save_json,
    save_settings,
)

__all__ = [
    # 常量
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
    # 工具函数
    "ensure_dir",
    "save_json",
    "load_json",
    "save_settings",
    "load_settings",
    "save_history",
    "load_history",
]
