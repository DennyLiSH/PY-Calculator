"""历史记录面板组件。

显示计算历史记录的侧边栏面板。
"""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk
from typing import TYPE_CHECKING

from calculator.core.history import HistoryManager

if TYPE_CHECKING:
    from calculator.theme import ThemeColors


class HistoryPanel:
    """计算历史记录面板。

    显示过去的计算记录，支持点击复用。

    Attributes:
        frame: 面板框架。
    """

    def __init__(
        self,
        parent: tk.Widget,
        history_manager: HistoryManager,
        on_select: Callable[[str], None],
        theme: ThemeColors,
        font_family: str = "Segoe UI",
        font_size: int = 12,
    ) -> None:
        """初始化历史面板。

        Args:
            parent: 父组件。
            history_manager: 历史记录管理器。
            on_select: 选择历史记录时的回调函数。
            theme: 主题颜色配置。
            font_family: 字体名称。
            font_size: 字体大小。
        """
        self._history = history_manager
        self._on_select = on_select
        self._theme = theme
        self._font_family = font_family
        self._font_size = font_size
        self._visible = False

        # 创建框架
        self._frame = ttk.Frame(parent)

        # 标题
        self._title_label = ttk.Label(
            self._frame,
            text="历史记录",
            font=(font_family, font_size, "bold"),
        )
        self._title_label.pack(fill="x", padx=5, pady=5)

        # 列表框和滚动条
        list_frame = ttk.Frame(self._frame)
        list_frame.pack(fill="both", expand=True, padx=5, pady=5)

        self._scrollbar = ttk.Scrollbar(list_frame)
        self._scrollbar.pack(side="right", fill="y")

        self._listbox = tk.Listbox(
            list_frame,
            font=(font_family, font_size - 1),
            yscrollcommand=self._scrollbar.set,
            selectmode="single",
            height=10,
        )
        self._listbox.pack(side="left", fill="both", expand=True)

        self._scrollbar.config(command=self._listbox.yview)

        # 绑定选择事件
        self._listbox.bind("<Double-Button-1>", self._on_double_click)
        self._listbox.bind("<Return>", self._on_double_click)

        # 清除按钮
        self._clear_button = ttk.Button(
            self._frame,
            text="清除全部",
            command=self._clear_history,
        )
        self._clear_button.pack(fill="x", padx=5, pady=5)

        # 应用主题
        self.apply_theme(theme)

        # 初始刷新
        self.refresh()

    @property
    def frame(self) -> ttk.Frame:
        """获取面板框架。"""
        return self._frame

    @property
    def visible(self) -> bool:
        """是否可见。"""
        return self._visible

    def show(self) -> None:
        """显示面板。"""
        self._visible = True
        self._frame.pack(side="right", fill="y")

    def hide(self) -> None:
        """隐藏面板。"""
        self._visible = False
        self._frame.pack_forget()

    def toggle(self) -> bool:
        """切换显示/隐藏。

        Returns:
            切换后的可见状态。
        """
        if self._visible:
            self.hide()
        else:
            self.show()
        return self._visible

    def refresh(self) -> None:
        """刷新历史记录列表。"""
        # 保存当前选中
        selection = self._listbox.curselection()

        # 清除列表
        self._listbox.delete(0, tk.END)

        # 添加所有历史记录
        for entry in self._history.get_all():
            display_text = f"{entry.expression} = {entry.result}"
            self._listbox.insert(tk.END, display_text)

        # 恢复选中
        if selection and selection[0] < self._listbox.size():
            self._listbox.selection_set(selection[0])

    def _on_double_click(self, event: tk.Event) -> None:
        """处理双击事件。

        Args:
            event: 鼠标或键盘事件。
        """
        selection = self._listbox.curselection()
        if selection:
            index = selection[0]
            entries = self._history.get_all()
            if 0 <= index < len(entries):
                entry = entries[index]
                self._on_select(entry.expression)

    def _clear_history(self) -> None:
        """清除所有历史记录。"""
        self._history.clear()
        self.refresh()

    def apply_theme(self, theme: ThemeColors) -> None:
        """应用主题。

        Args:
            theme: 主题颜色配置。
        """
        self._theme = theme

        style = ttk.Style()
        style.configure("History.TFrame", background=theme.background)
        style.configure(
            "History.TLabel", background=theme.background, foreground=theme.foreground
        )

        self._frame.configure(style="History.TFrame")
        self._title_label.configure(
            background=theme.background,
            foreground=theme.foreground,
        )

        self._listbox.configure(
            bg=theme.button_bg,
            fg=theme.button_fg,
            selectbackground=theme.accent,
            selectforeground="#ffffff",
        )

        # ttk.Scrollbar 使用主题样式，不支持直接设置背景色
        # 样式通过 ttk.Style 配置

        self._clear_button.configure(style="Clear.TButton")


__all__ = ["HistoryPanel"]
