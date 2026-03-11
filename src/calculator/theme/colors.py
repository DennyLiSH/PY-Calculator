"""主题颜色定义。

使用 dataclass 定义主题颜色，支持 light 和 dark 两种主题。
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ThemeColors:
    """主题颜色配置。

    Attributes:
        name: 主题名称。
        background: 背景色。
        foreground: 前景色（文字颜色）。
        button_bg: 按钮背景色。
        button_fg: 按钮前景色。
        operator_bg: 运算符按钮背景色。
        operator_fg: 运算符按钮前景色。
        function_bg: 函数按钮背景色。
        display_bg: 显示区背景色。
        display_fg: 显示区前景色。
        accent: 强调色。
        error: 错误色。
        memory_indicator: 内存指示器颜色。
    """

    name: str
    background: str
    foreground: str
    button_bg: str
    button_fg: str
    operator_bg: str
    operator_fg: str
    function_bg: str
    display_bg: str
    display_fg: str
    accent: str
    error: str
    memory_indicator: str


# 浅色主题
LIGHT_THEME = ThemeColors(
    name="light",
    background="#f5f5f5",
    foreground="#333333",
    button_bg="#ffffff",
    button_fg="#333333",
    operator_bg="#e0e0e0",
    operator_fg="#333333",
    function_bg="#d0d0d0",
    display_bg="#ffffff",
    display_fg="#000000",
    accent="#2196f3",
    error="#f44336",
    memory_indicator="#4caf50",
)

# 深色主题
DARK_THEME = ThemeColors(
    name="dark",
    background="#1e1e1e",
    foreground="#e0e0e0",
    button_bg="#2d2d2d",
    button_fg="#e0e0e0",
    operator_bg="#3d3d3d",
    operator_fg="#ffffff",
    function_bg="#4d4d4d",
    display_bg="#252525",
    display_fg="#ffffff",
    accent="#64b5f6",
    error="#ef5350",
    memory_indicator="#81c784",
)


__all__ = ["ThemeColors", "LIGHT_THEME", "DARK_THEME"]
