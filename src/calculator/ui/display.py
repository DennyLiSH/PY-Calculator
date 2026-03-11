"""显示组件。

计算器的显示区域，显示当前表达式和结果。
"""

import tkinter as tk
from tkinter import ttk
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from calculator.theme import ThemeColors


class Display:
    """计算器显示组件。

    显示当前输入的表达式和计算结果，以及内存指示器。

    Attributes:
        frame: 显示区框架。
        expression_var: 表达式变量。
        result_var: 结果变量。
        memory_var: 内存指示器变量。
    """

    def __init__(
        self,
        parent: tk.Widget,
        theme: ThemeColors,
        font_family: str = "Segoe UI",
        font_size: int = 14,
    ) -> None:
        """初始化显示组件。

        Args:
            parent: 父组件。
            theme: 主题颜色配置。
            font_family: 字体名称。
            font_size: 字体大小。
        """
        self._theme = theme
        self._font_family = font_family
        self._font_size = font_size

        # 创建框架
        self._frame = ttk.Frame(parent)

        # 表达式显示 (较小的字体)
        self._expression_var = tk.StringVar()
        self._expression_label = ttk.Label(
            self._frame,
            textvariable=self._expression_var,
            font=(font_family, font_size),
            anchor="e",
            wraplength=300,
        )
        self._expression_label.pack(fill="x", padx=10, pady=(10, 0))

        # 结果显示 (较大的字体)
        self._result_var = tk.StringVar(value="0")
        self._result_label = ttk.Label(
            self._frame,
            textvariable=self._result_var,
            font=(font_family, font_size + 8, "bold"),
            anchor="e",
        )
        self._result_label.pack(fill="x", padx=10, pady=(0, 10))

        # 内存指示器
        self._memory_var = tk.StringVar()
        self._memory_label = ttk.Label(
            self._frame,
            textvariable=self._memory_var,
            font=(font_family, font_size - 2),
            anchor="w",
        )
        self._memory_label.pack(fill="x", padx=10, pady=(0, 5))

        self.apply_theme(theme)

    @property
    def frame(self) -> ttk.Frame:
        """获取显示区框架。"""
        return self._frame

    @property
    def expression(self) -> str:
        """获取当前表达式。"""
        return self._expression_var.get()

    @expression.setter
    def expression(self, value: str) -> None:
        """设置表达式。"""
        self._expression_var.set(value)

    @property
    def result(self) -> str:
        """获取当前结果。"""
        return self._result_var.get()

    @result.setter
    def result(self, value: str) -> None:
        """设置结果。"""
        self._result_var.set(value)

    def update_expression(self, text: str) -> None:
        """更新表达式显示。

        Args:
            text: 新的表达式文本。
        """
        self._expression_var.set(text)

    def update_result(self, value: str) -> None:
        """更新结果显示。

        Args:
            value: 新的结果值。
        """
        self._result_var.set(value)

    def set_memory_indicator(self, has_memory: bool) -> None:
        """设置内存指示器。

        Args:
            has_memory: 是否有内存值。
        """
        self._memory_var.set("M" if has_memory else "")

    def clear(self) -> None:
        """清除显示。"""
        self._expression_var.set("")
        self._result_var.set("0")

    def apply_theme(self, theme: ThemeColors) -> None:
        """应用主题。

        Args:
            theme: 主题颜色配置。
        """
        self._theme = theme
        self._frame.configure(style="Display.TFrame")

        # 配置样式
        style = ttk.Style()
        style.configure(
            "Display.TFrame",
            background=theme.display_bg,
        )
        style.configure(
            "TLabel",
            background=theme.display_bg,
            foreground=theme.display_fg,
        )

        self._expression_label.configure(
            background=theme.display_bg, foreground=theme.display_fg
        )
        self._result_label.configure(
            background=theme.display_bg, foreground=theme.display_fg
        )
        self._memory_label.configure(
            background=theme.display_bg,
            foreground=theme.memory_indicator,
        )

        self._frame.configure(style="Display.TFrame")


__all__ = ["Display"]
