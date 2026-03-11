"""按钮网格组件。

计算器的按钮布局，包括标准模式和科学模式。
"""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from calculator.theme import ThemeColors

# 按钮样式类型
BUTTON_STYLES = {
    "number": "Number.TButton",
    "operator": "Operator.TButton",
    "function": "Function.TButton",
    "memory": "Memory.TButton",
    "equals": "Equals.TButton",
    "clear": "Clear.TButton",
}

# 按钮到样式的映射
BUTTON_STYLE_MAP: dict[str, str] = {
    # 数字
    **{str(i): "number" for i in range(10)},
    ".": "number",
    "+/-": "number",
    # 运算符
    "+": "operator",
    "-": "operator",
    "*": "operator",
    "/": "operator",
    "%": "operator",
    "=": "equals",
    # 函数
    "√": "function",
    "x²": "function",
    "x^y": "function",
    "1/x": "function",
    "sin": "function",
    "cos": "function",
    "tan": "function",
    "asin": "function",
    "acos": "function",
    "atan": "function",
    "log": "function",
    "ln": "function",
    "π": "function",
    "e": "function",
    "n!": "function",
    "abs": "function",
    "EXP": "function",
    "MOD": "function",
    "(": "function",
    ")": "function",
    # 内存
    "MC": "memory",
    "MR": "memory",
    "M+": "memory",
    "M-": "memory",
    "MS": "memory",
    # 清除
    "C": "clear",
    "CE": "clear",
}


class ButtonGrid:
    """计算器按钮网格。

    管理所有计算器按钮的布局和事件处理。

    Attributes:
        frame: 按钮区框架。
    """

    # 标准按钮布局
    STANDARD_LAYOUT: list[list[str]] = [
        ["MC", "MR", "M+", "M-", "C"],
        ["7", "8", "9", "/", "√"],
        ["4", "5", "6", "*", "x²"],
        ["1", "2", "3", "-", "1/x"],
        ["+/-", "0", ".", "+", "="],
    ]

    # 科学模式额外按钮
    SCIENTIFIC_LAYOUT: list[list[str]] = [
        ["sin", "cos", "tan", "log", "ln"],
        ["(", ")", "π", "e", "n!"],
        ["x^y", "asin", "acos", "atan", "%"],
    ]

    def __init__(
        self,
        parent: tk.Widget,
        on_click: Callable[[str], None],
        theme: ThemeColors,
        font_family: str = "Segoe UI",
        font_size: int = 14,
        scientific_mode: bool = False,
    ) -> None:
        """初始化按钮网格。

        Args:
            parent: 父组件。
            on_click: 按钮点击回调函数。
            theme: 主题颜色配置。
            font_family: 字体名称。
            font_size: 字体大小。
            scientific_mode: 是否启用科学模式。
        """
        self._parent = parent
        self._on_click = on_click
        self._theme = theme
        self._font_family = font_family
        self._font_size = font_size
        self._scientific_mode = scientific_mode
        self._buttons: dict[str, ttk.Button] = {}

        # 创建主框架
        self._frame = ttk.Frame(parent)

        # 配置样式
        self._configure_styles(theme)

        # 创建按钮
        self._create_buttons()

    @property
    def frame(self) -> ttk.Frame:
        """获取按钮区框架。"""
        return self._frame

    def _configure_styles(self, theme: ThemeColors) -> None:
        """配置按钮样式。

        Args:
            theme: 主题颜色配置。
        """
        style = ttk.Style()

        # 数字按钮
        style.configure(
            "Number.TButton",
            font=(self._font_family, self._font_size),
            padding=10,
        )

        # 运算符按钮
        style.configure(
            "Operator.TButton",
            font=(self._font_family, self._font_size),
            padding=10,
        )

        # 函数按钮
        style.configure(
            "Function.TButton",
            font=(self._font_family, self._font_size - 1),
            padding=8,
        )

        # 内存按钮
        style.configure(
            "Memory.TButton",
            font=(self._font_family, self._font_size - 1),
            padding=8,
        )

        # 等号按钮
        style.configure(
            "Equals.TButton",
            font=(self._font_family, self._font_size, "bold"),
            padding=10,
        )

        # 清除按钮
        style.configure(
            "Clear.TButton",
            font=(self._font_family, self._font_size),
            padding=10,
        )

    def _get_button_style(self, text: str) -> str:
        """获取按钮样式。

        Args:
            text: 按钮文本。

        Returns:
            样式名称。
        """
        style_type = BUTTON_STYLE_MAP.get(text, "number")
        return BUTTON_STYLES.get(style_type, "Number.TButton")

    def _create_buttons(self) -> None:
        """创建所有按钮。"""
        # 清除现有按钮
        for widget in self._frame.winfo_children():
            widget.destroy()
        self._buttons.clear()

        row_offset = 0

        # 如果是科学模式，添加科学按钮
        if self._scientific_mode:
            for row_idx, row in enumerate(self.SCIENTIFIC_LAYOUT):
                for col_idx, text in enumerate(row):
                    self._create_button(text, row_idx, col_idx)
            row_offset = len(self.SCIENTIFIC_LAYOUT)

        # 添加标准按钮
        for row_idx, row in enumerate(self.STANDARD_LAYOUT):
            for col_idx, text in enumerate(row):
                self._create_button(text, row_idx + row_offset, col_idx)

    def _create_button(self, text: str, row: int, col: int) -> None:
        """创建单个按钮。

        Args:
            text: 按钮文本。
            row: 行索引。
            col: 列索引。
        """
        style = self._get_button_style(text)

        btn = ttk.Button(
            self._frame,
            text=text,
            style=style,
            command=lambda t=text: self._on_click(t),
        )
        btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # 配置网格权重
        self._frame.grid_columnconfigure(col, weight=1)
        self._frame.grid_rowconfigure(row, weight=1)

        self._buttons[text] = btn

    def set_mode(self, scientific: bool) -> None:
        """设置计算器模式。

        Args:
            scientific: 是否启用科学模式。
        """
        if self._scientific_mode != scientific:
            self._scientific_mode = scientific
            self._create_buttons()

    def apply_theme(self, theme: ThemeColors) -> None:
        """应用主题。

        Args:
            theme: 主题颜色配置。
        """
        self._theme = theme
        self._configure_styles(theme)

        style = ttk.Style()

        # 更新框架背景
        style.configure("TFrame", background=theme.background)

        # 数字按钮颜色
        style.configure(
            "Number.TButton",
            background=theme.button_bg,
            foreground=theme.button_fg,
        )

        # 运算符按钮颜色
        style.configure(
            "Operator.TButton",
            background=theme.operator_bg,
            foreground=theme.operator_fg,
        )

        # 函数按钮颜色
        style.configure(
            "Function.TButton",
            background=theme.function_bg,
            foreground=theme.foreground,
        )

        # 内存按钮颜色
        style.configure(
            "Memory.TButton",
            background=theme.function_bg,
            foreground=theme.memory_indicator,
        )

        # 等号按钮颜色
        style.configure(
            "Equals.TButton",
            background=theme.accent,
            foreground="#ffffff",
        )

        # 清除按钮颜色
        style.configure(
            "Clear.TButton",
            background=theme.error,
            foreground="#ffffff",
        )

        # 映射样式以处理悬停等状态
        for style_name in BUTTON_STYLES.values():
            style.map(
                style_name,
                background=[("active", theme.accent)],
            )

    def focus_button(self, text: str) -> None:
        """聚焦到指定按钮。

        Args:
            text: 按钮文本。
        """
        if text in self._buttons:
            self._buttons[text].focus_set()


__all__ = ["ButtonGrid"]
