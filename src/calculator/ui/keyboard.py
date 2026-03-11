"""键盘事件处理。

处理计算器的键盘快捷键和输入。
"""

import platform
import tkinter as tk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from calculator.ui.app import CalculatorApp


class KeyboardHandler:
    """键盘事件处理器。

    管理所有键盘快捷键映射和事件处理。

    键盘映射:
        - 0-9, .: 数字输入
        - +, -, *, /: 运算符
        - Enter/=: 计算
        - Escape: 清除
        - Backspace: 删除
        - Ctrl+T: 切换主题
        - Ctrl+H: 切换历史
        - F9: 切换科学模式
        - Ctrl+C: 复制
        - Ctrl+V: 粘贴
    """

    # 数字键映射
    DIGIT_KEYS = {str(i) for i in range(10)} | {"."}

    # 运算符映射
    OPERATOR_KEYS = {"+", "-", "*", "/", "%", "^"}

    # 括号
    PAREN_KEYS = {"(", ")"}

    # 按键到操作的映射
    KEY_ACTIONS: dict[str, str] = {
        "Return": "=",
        "equal": "=",
        "plus": "+",
        "minus": "-",
        "asterisk": "*",
        "slash": "/",
        "percent": "%",
        "BackSpace": "backspace",
        "Delete": "C",
        "Escape": "C",
        "parenleft": "(",
        "parenright": ")",
    }

    # 小键盘按键映射
    NUMPAD_MAP: dict[str, str] = {
        "KP_Enter": "=",
        "KP_Add": "+",
        "KP_Subtract": "-",
        "KP_Multiply": "*",
        "KP_Divide": "/",
        "KP_Decimal": ".",
    }

    # 小键盘数字
    NUMPAD_DIGITS = {f"KP_{i}": str(i) for i in range(10)}

    def __init__(self, app: CalculatorApp) -> None:
        """初始化键盘处理器。

        Args:
            app: 计算器应用实例。
        """
        self._app = app
        self._platform = platform.system()

    def bind(self, widget: tk.Widget) -> None:
        """绑定所有键盘事件。

        Args:
            widget: 要绑定事件的组件（通常是根窗口）。
        """
        # 绑定数字键
        for key in self.DIGIT_KEYS:
            widget.bind(key, self._handle_key)
            widget.bind(f"<Key-{key}>", self._handle_key)

        # 绑定运算符
        for key in self.OPERATOR_KEYS:
            widget.bind(key, self._handle_key)
            widget.bind(f"<Key-{key}>", self._handle_key)

        # 绑定括号
        for key in self.PAREN_KEYS:
            widget.bind(key, self._handle_key)

        # 绑定特殊键
        for key, _action in self.KEY_ACTIONS.items():
            widget.bind(f"<{key}>", self._handle_key)

        # 绑定小键盘
        for key, _action in self.NUMPAD_MAP.items():
            widget.bind(f"<{key}>", self._handle_key)

        for key, digit in self.NUMPAD_DIGITS.items():
            widget.bind(f"<{key}>", lambda e, d=digit: self._handle_digit(d))

        # 绑定快捷键
        self._bind_shortcuts(widget)

    def _bind_shortcuts(self, widget: tk.Widget) -> None:
        """绑定快捷键。

        Args:
            widget: 要绑定事件的组件。
        """
        # 跨平台修饰键
        cmd = "Command" if self._platform == "Darwin" else "Control"

        # 切换主题: Ctrl/Cmd + T
        widget.bind(f"<{cmd}-t>", self._handle_toggle_theme)

        # 切换历史: Ctrl/Cmd + H
        widget.bind(f"<{cmd}-h>", self._handle_toggle_history)

        # 切换科学模式: F9
        widget.bind("<F9>", self._handle_toggle_scientific)

        # 复制: Ctrl/Cmd + C
        widget.bind(f"<{cmd}-c>", self._handle_copy)

        # 粘贴: Ctrl/Cmd + V
        widget.bind(f"<{cmd}-v>", self._handle_paste)

    def _handle_key(self, event: tk.Event) -> str | None:
        """处理按键事件。

        Args:
            event: 键盘事件。

        Returns:
            "break" 表示阻止默认处理，None 表示继续。
        """
        key = event.keysym

        # 检查是否是数字
        if key in self.DIGIT_KEYS:
            self._app.handle_button_click(key)
            return "break"

        # 检查是否是运算符
        if key in self.OPERATOR_KEYS:
            self._app.handle_button_click(key)
            return "break"

        # 检查是否是括号
        if key in self.PAREN_KEYS:
            self._app.handle_button_click(key)
            return "break"

        # 检查特殊键
        if key in self.KEY_ACTIONS:
            action = self.KEY_ACTIONS[key]
            if action == "backspace":
                self._app.handle_backspace()
            else:
                self._app.handle_button_click(action)
            return "break"

        # 小键盘映射
        if key in self.NUMPAD_MAP:
            self._app.handle_button_click(self.NUMPAD_MAP[key])
            return "break"

        if key in self.NUMPAD_DIGITS:
            self._app.handle_button_click(self.NUMPAD_DIGITS[key])
            return "break"

        return None

    def _handle_digit(self, digit: str) -> str:
        """处理数字输入。

        Args:
            digit: 数字字符。

        Returns:
            "break" 阻止默认处理。
        """
        self._app.handle_button_click(digit)
        return "break"

    def _handle_toggle_theme(self, event: tk.Event) -> str:
        """处理切换主题快捷键。"""
        self._app.toggle_theme()
        return "break"

    def _handle_toggle_history(self, event: tk.Event) -> str:
        """处理切换历史面板快捷键。"""
        self._app.toggle_history_panel()
        return "break"

    def _handle_toggle_scientific(self, event: tk.Event) -> str:
        """处理切换科学模式快捷键。"""
        self._app.toggle_scientific_mode()
        return "break"

    def _handle_copy(self, event: tk.Event) -> str:
        """处理复制快捷键。"""
        self._app.copy_to_clipboard()
        return "break"

    def _handle_paste(self, event: tk.Event) -> str:
        """处理粘贴快捷键。"""
        self._app.paste_from_clipboard()
        return "break"


__all__ = ["KeyboardHandler"]
