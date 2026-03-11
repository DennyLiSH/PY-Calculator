"""主计算器应用。

组装所有组件，实现完整计算器功能。
"""

import tkinter as tk
from decimal import Decimal, InvalidOperation
from tkinter import ttk

from calculator.config import Settings, get_user_data_dir
from calculator.core import (
    CalculatorError,
    ExpressionEvaluator,
    HistoryManager,
    MemoryManager,
)
from calculator.logging_config import get_logger
from calculator.theme import ThemeColors, ThemeManager
from calculator.utils import load_history, load_settings, save_history, save_settings

from .buttons import ButtonGrid
from .display import Display
from .history_panel import HistoryPanel
from .keyboard import KeyboardHandler

logger = get_logger(__name__)


class CalculatorApp:
    """计算器主应用。

    组装所有 UI 组件和核心逻辑，提供完整的计算器功能。

    Features:
        - 基本四则运算
        - 科学计算函数
        - 内存操作 (M+/M-/MR/MC)
        - 计算历史记录
        - 双主题支持
        - 键盘快捷键

    Examples:
        >>> app = CalculatorApp()
        >>> app.run()
    """

    def __init__(self, root: tk.Tk | None = None) -> None:
        """初始化计算器应用。

        Args:
            root: 可选的 Tk 根窗口。如果为 None，将创建新窗口。
        """
        # 创建根窗口
        self._root = root or tk.Tk()
        self._root.title("Python Calculator")
        self._root.resizable(True, True)

        # 加载设置
        self._data_dir = get_user_data_dir()
        self._settings = self._load_settings()

        # 初始化核心组件
        self._evaluator = ExpressionEvaluator(self._settings.angle_mode)
        self._memory = MemoryManager()
        self._history = HistoryManager(max_entries=self._settings.max_history)
        self._theme_manager = ThemeManager(self._settings.theme)

        # 加载历史记录
        self._load_history()

        # 当前状态
        self._current_expression = ""
        self._last_result: Decimal | None = None
        self._new_input = True

        # 设置 UI
        self._setup_styles()
        self._setup_ui()
        self._setup_keyboard()

        # 注册监听器
        self._memory.register_listener(self._on_memory_change)
        self._theme_manager.register_listener(self._on_theme_change)

        # 应用初始主题
        self._apply_theme(self._theme_manager.get_current())

        # 设置窗口大小
        self._setup_window()

        # 绑定关闭事件
        self._root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _load_settings(self) -> Settings:
        """加载设置。

        Returns:
            Settings 实例。
        """
        data = load_settings(self._data_dir)
        if data:
            try:
                return Settings.from_dict(data)
            except Exception:
                logger.warning("设置加载失败，使用默认设置")
        return Settings()

    def _load_history(self) -> None:
        """加载历史记录。"""
        data = load_history(self._data_dir)
        if data:
            self._history = HistoryManager.from_dict_list(
                data, max_entries=self._settings.max_history
            )

    def _save_settings(self) -> None:
        """保存设置。"""
        save_settings(self._settings.to_dict(), self._data_dir)

    def _save_history(self) -> None:
        """保存历史记录。"""
        save_history(self._history.to_dict_list(), self._data_dir)

    def _setup_styles(self) -> None:
        """配置 ttk 样式。"""
        self._style = ttk.Style()

        # 使用 clam 主题作为基础（跨平台一致性更好）
        available_themes = self._style.theme_names()
        if "clam" in available_themes:
            self._style.theme_use("clam")

    def _setup_ui(self) -> None:
        """设置 UI 组件。"""
        # 主框架
        self._main_frame = ttk.Frame(self._root, padding=10)
        self._main_frame.pack(fill="both", expand=True)

        # 显示区
        self._display = Display(
            self._main_frame,
            self._theme_manager.get_current(),
            font_family=self._settings.font_family,
            font_size=self._settings.font_size,
        )
        self._display.frame.pack(fill="x", pady=(0, 10))

        # 按钮区
        self._button_grid = ButtonGrid(
            self._main_frame,
            on_click=self.handle_button_click,
            theme=self._theme_manager.get_current(),
            font_family=self._settings.font_family,
            font_size=self._settings.font_size,
            scientific_mode=self._settings.scientific_mode,
        )
        self._button_grid.frame.pack(fill="both", expand=True)

        # 历史面板（初始隐藏）
        self._history_panel = HistoryPanel(
            self._root,
            self._history,
            on_select=self._on_history_select,
            theme=self._theme_manager.get_current(),
            font_family=self._settings.font_family,
            font_size=self._settings.font_size - 2,
        )

    def _setup_keyboard(self) -> None:
        """设置键盘处理。"""
        self._keyboard_handler = KeyboardHandler(self)
        self._keyboard_handler.bind(self._root)

    def _setup_window(self) -> None:
        """设置窗口。"""
        width = self._settings.window_width
        height = self._settings.window_height

        # 调整科学模式的高度
        if self._settings.scientific_mode:
            height += 100

        # 设置窗口位置
        if (
            self._settings.remember_position
            and self._settings.position_x is not None
            and self._settings.position_y is not None
        ):
            self._root.geometry(
                f"{width}x{height}+{self._settings.position_x}+{self._settings.position_y}"
            )
        else:
            self._root.geometry(f"{width}x{height}")
            self._root.update_idletasks()
            # 居中显示
            x = (self._root.winfo_screenwidth() - width) // 2
            y = (self._root.winfo_screenheight() - height) // 2
            self._root.geometry(f"{width}x{height}+{x}+{y}")

        # 最小窗口大小
        self._root.minsize(250, 400)

    def _apply_theme(self, theme: ThemeColors) -> None:
        """应用主题到所有组件。

        Args:
            theme: 主题颜色配置。
        """
        # 根窗口背景
        self._root.configure(bg=theme.background)

        # 主框架
        self._style.configure("TFrame", background=theme.background)
        self._main_frame.configure(style="TFrame")

        # 显示区
        self._display.apply_theme(theme)

        # 按钮区
        self._button_grid.apply_theme(theme)

        # 历史面板
        self._history_panel.apply_theme(theme)

    def _on_memory_change(self, value: Decimal) -> None:
        """内存变化监听器。

        Args:
            value: 新的内存值。
        """
        self._display.set_memory_indicator(self._memory.has_value())

    def _on_theme_change(self, theme: ThemeColors) -> None:
        """主题变化监听器。

        Args:
            theme: 新的主题颜色配置。
        """
        self._apply_theme(theme)

    def _on_history_select(self, expression: str) -> None:
        """历史记录选择处理。

        Args:
            expression: 选中的表达式。
        """
        self._current_expression = expression
        self._display.update_expression(expression)
        self._new_input = False

    def _on_close(self) -> None:
        """窗口关闭处理。"""
        # 保存窗口位置
        self._settings.position_x = self._root.winfo_x()
        self._settings.position_y = self._root.winfo_y()
        self._settings.window_width = self._root.winfo_width()
        self._settings.window_height = self._root.winfo_height()
        self._settings.theme = self._theme_manager.current_theme

        # 保存设置和历史
        self._save_settings()
        self._save_history()

        # 关闭窗口
        self._root.destroy()

    def handle_button_click(self, button: str) -> None:
        """处理按钮点击。

        Args:
            button: 按钮文本。
        """
        # 数字
        if button.isdigit() or button == ".":
            self._handle_digit(button)

        # 运算符
        elif button in ("+", "-", "*", "/", "%", "^"):
            self._handle_operator(button)

        # 括号
        elif button in ("(", ")"):
            self._handle_parenthesis(button)

        # 等号
        elif button == "=":
            self._handle_equals()

        # 清除
        elif button == "C":
            self._handle_clear()

        # 正负切换
        elif button == "+/-":
            self._handle_negate()

        # 百分比
        elif button == "%":
            self._handle_percent()

        # 平方根
        elif button == "√":
            self._handle_function("sqrt")

        # 平方
        elif button == "x²":
            self._handle_function("sqr")

        # 幂运算
        elif button == "x^y":
            self._handle_operator("^")

        # 倒数
        elif button == "1/x":
            self._handle_reciprocal()

        # 内存操作
        elif button in ("MC", "MR", "M+", "M-", "MS"):
            self._handle_memory(button)

        # 科学函数
        elif button in ("sin", "cos", "tan", "asin", "acos", "atan", "log", "ln"):
            self._handle_function(button)

        # 常量
        elif button == "π":
            self._handle_constant("pi")

        elif button == "e":
            self._handle_constant("e")

        # 阶乘
        elif button == "n!":
            self._handle_function("factorial")

        # 绝对值
        elif button == "abs":
            self._handle_function("abs")

    def _handle_digit(self, digit: str) -> None:
        """处理数字输入。

        Args:
            digit: 数字字符。
        """
        if self._new_input:
            self._current_expression = ""
            self._new_input = False

        # 避免多个小数点
        if digit == "." and "." in self._current_expression.split()[-1]:
            return

        # 添加数字
        self._current_expression += digit
        self._display.update_expression(self._current_expression)

    def _handle_operator(self, operator: str) -> None:
        """处理运算符。

        Args:
            operator: 运算符字符。
        """
        if self._last_result is not None and self._new_input:
            self._current_expression = str(self._last_result)
            self._new_input = False

        self._current_expression += operator
        self._display.update_expression(self._current_expression)
        self._new_input = False

    def _handle_parenthesis(self, paren: str) -> None:
        """处理括号。

        Args:
            paren: 括号字符。
        """
        if self._last_result is not None and self._new_input and paren == "(":
            self._current_expression = str(self._last_result)
            self._new_input = False

        self._current_expression += paren
        self._display.update_expression(self._current_expression)
        self._new_input = False

    def _handle_equals(self) -> None:
        """处理等号，执行计算。"""
        if not self._current_expression:
            return

        try:
            result = self._evaluator.evaluate(self._current_expression)
            self._last_result = result

            # 更新显示
            self._display.update_result(self._format_result(result))
            self._display.update_expression(self._current_expression + " =")

            # 添加到历史
            self._history.add(self._current_expression, result)
            self._history_panel.refresh()

            self._new_input = True

        except CalculatorError as e:
            self._display.update_result(f"错误: {e}")
            self._new_input = True

    def _handle_clear(self) -> None:
        """处理清除。"""
        self._current_expression = ""
        self._last_result = None
        self._new_input = True
        self._display.clear()

    def handle_backspace(self) -> None:
        """处理退格键。"""
        if self._current_expression and not self._new_input:
            self._current_expression = self._current_expression[:-1]
            self._display.update_expression(self._current_expression)

    def _handle_negate(self) -> None:
        """处理正负切换。"""
        if self._current_expression:
            # 尝试对最后一个数字取反
            try:
                # 解析最后一个数字
                parts = self._current_expression.rstrip(")")
                if parts:
                    # 找到最后一个运算符
                    last_op_idx = -1
                    for i, c in enumerate(parts):
                        if c in "+-*/%^(":
                            last_op_idx = i

                    if last_op_idx >= 0:
                        prefix = parts[: last_op_idx + 1]
                        number_part = parts[last_op_idx + 1 :]
                    else:
                        prefix = ""
                        number_part = parts

                    if number_part:
                        # 取反
                        num = Decimal(number_part)
                        negated = -num
                        self._current_expression = prefix + str(negated)
                        self._display.update_expression(self._current_expression)
            except InvalidOperation:
                pass

    def _handle_percent(self) -> None:
        """处理百分比。"""
        if self._current_expression:
            try:
                result = self._evaluator.evaluate(self._current_expression)
                percent = result / 100
                self._current_expression = str(percent)
                self._display.update_expression(self._current_expression)
            except CalculatorError:
                pass

    def _handle_function(self, func_name: str) -> None:
        """处理科学函数。

        Args:
            func_name: 函数名称。
        """
        # 如果有当前表达式，对它应用函数
        if self._current_expression and not self._new_input:
            try:
                result = self._evaluator.evaluate(self._current_expression)
                expr = f"{func_name}({result})"
            except CalculatorError:
                expr = f"{func_name}({self._current_expression})"
        elif self._last_result is not None:
            expr = f"{func_name}({self._last_result})"
        else:
            expr = f"{func_name}()"

        # 特殊处理平方
        if func_name == "sqr" and self._current_expression:
            try:
                base = self._evaluator.evaluate(self._current_expression)
                expr = f"({base})^2"
            except CalculatorError:
                expr = f"({self._current_expression})^2"

        self._current_expression = expr
        self._display.update_expression(expr)
        self._new_input = False

    def _handle_reciprocal(self) -> None:
        """处理倒数。"""
        if self._current_expression:
            try:
                result = self._evaluator.evaluate(self._current_expression)
                self._current_expression = f"1/{result}"
                self._display.update_expression(self._current_expression)
                self._new_input = False
            except CalculatorError:
                pass

    def _handle_constant(self, const_name: str) -> None:
        """处理常量。

        Args:
            const_name: 常量名称。
        """
        if self._new_input:
            self._current_expression = const_name
        else:
            self._current_expression += const_name

        self._display.update_expression(self._current_expression)
        self._new_input = False

    def _handle_memory(self, operation: str) -> None:
        """处理内存操作。

        Args:
            operation: 操作类型 (MC/MR/M+/M-/MS)。
        """
        if operation == "MC":
            self._memory.clear()

        elif operation == "MR":
            value = self._memory.recall()
            if self._new_input:
                self._current_expression = str(value)
            else:
                self._current_expression += str(value)
            self._display.update_expression(self._current_expression)
            self._new_input = False

        elif operation == "M+":
            if self._current_expression:
                try:
                    value = self._evaluator.evaluate(self._current_expression)
                    self._memory.add(value)
                except CalculatorError:
                    pass

        elif operation == "M-":
            if self._current_expression:
                try:
                    value = self._evaluator.evaluate(self._current_expression)
                    self._memory.subtract(value)
                except CalculatorError:
                    pass

        elif operation == "MS":
            if self._current_expression:
                try:
                    value = self._evaluator.evaluate(self._current_expression)
                    self._memory.store(value)
                except CalculatorError:
                    pass

    def _format_result(self, value: Decimal) -> str:
        """格式化结果。

        Args:
            value: 结果值。

        Returns:
            格式化后的字符串。
        """
        # 如果是整数，显示为整数
        if value == value.to_integral_value():
            return str(int(value))

        # 否则保留指定小数位
        rounded = round(value, self._settings.decimal_places)

        # 转换为字符串，移除尾部的零
        result = str(rounded)

        # 科学计数法处理
        if len(result) > self._settings.decimal_places + 5:
            return f"{value:.{self._settings.decimal_places}e}"

        return result

    # === 公共 API ===

    def toggle_theme(self) -> str:
        """切换主题。

        Returns:
            新的主题名称。
        """
        return self._theme_manager.toggle()

    def toggle_history_panel(self) -> bool:
        """切换历史面板显示。

        Returns:
            面板是否可见。
        """
        return self._history_panel.toggle()

    def toggle_scientific_mode(self) -> None:
        """切换科学模式。"""
        self._settings.scientific_mode = not self._settings.scientific_mode
        self._button_grid.set_mode(self._settings.scientific_mode)

        # 调整窗口大小
        if self._settings.scientific_mode:
            height = self._root.winfo_height() + 80
        else:
            height = self._root.winfo_height() - 80

        self._root.geometry(f"{self._root.winfo_width()}x{height}")

    def copy_to_clipboard(self) -> None:
        """复制结果到剪贴板。"""
        result = self._display.result
        if result and result != "0":
            self._root.clipboard_clear()
            self._root.clipboard_append(result)

    def paste_from_clipboard(self) -> None:
        """从剪贴板粘贴。"""
        try:
            text = self._root.clipboard_get()
            # 验证是否是有效的数字或表达式
            if text:
                # 移除空白
                text = text.strip()
                # 简单验证
                allowed = set("0123456789.+-*/%()^ ")
                if all(c in allowed for c in text):
                    if self._new_input:
                        self._current_expression = text
                    else:
                        self._current_expression += text
                    self._display.update_expression(self._current_expression)
                    self._new_input = False
        except tk.TclError:
            pass

    def run(self) -> None:
        """运行应用程序。"""
        self._root.mainloop()


__all__ = ["CalculatorApp"]
