"""自定义异常层次结构。

提供计算器应用的所有异常类型，遵循最佳实践：
- 自定义异常继承自统一基类
- 异常命名清晰表达错误类型
- 包含有用的错误信息
"""

from typing import Any


class CalculatorError(Exception):
    """计算器应用基础异常。

    所有计算器相关异常的基类。
    """

    def __init__(self, message: str = "计算器错误") -> None:
        """初始化异常。

        Args:
            message: 错误信息。
        """
        self.message = message
        super().__init__(message)


class EvaluationError(CalculatorError):
    """表达式求值错误。

    当表达式无法正确求值时抛出。
    """

    def __init__(self, expression: str, reason: str = "无法求值") -> None:
        """初始化异常。

        Args:
            expression: 导致错误的表达式。
            reason: 错误原因。
        """
        self.expression = expression
        self.reason = reason
        message = f"表达式求值错误 '{expression}': {reason}"
        super().__init__(message)


class DivisionByZeroError(EvaluationError):
    """除零错误。

    当尝试除以零时抛出。
    """

    def __init__(self, expression: str = "") -> None:
        """初始化异常。

        Args:
            expression: 导致错误的表达式。
        """
        super().__init__(expression, "除数不能为零")


class InvalidExpressionError(EvaluationError):
    """无效表达式错误。

    当表达式语法错误或格式不正确时抛出。
    """

    def __init__(self, expression: str, reason: str = "无效表达式") -> None:
        """初始化异常。

        Args:
            expression: 无效的表达式。
            reason: 具体的无效原因。
        """
        super().__init__(expression, reason)


class UndefinedVariableError(EvaluationError):
    """未定义变量错误。

    当表达式中使用了未定义的变量时抛出。
    """

    def __init__(self, variable_name: str) -> None:
        """初始化异常。

        Args:
            variable_name: 未定义的变量名。
        """
        self.variable_name = variable_name
        super().__init__(variable_name, f"未定义的变量: {variable_name}")


class UndefinedFunctionError(EvaluationError):
    """未定义函数错误。

    当表达式中使用了未定义的函数时抛出。
    """

    def __init__(self, function_name: str) -> None:
        """初始化异常。

        Args:
            function_name: 未定义的函数名。
        """
        self.function_name = function_name
        super().__init__(function_name, f"未定义的函数: {function_name}")


class MemoryError(CalculatorError):
    """内存操作错误。

    当内存操作失败时抛出。
    """

    def __init__(self, operation: str, reason: str = "内存操作失败") -> None:
        """初始化异常。

        Args:
            operation: 失败的操作名称。
            reason: 失败原因。
        """
        self.operation = operation
        self.reason = reason
        message = f"内存操作 '{operation}' 失败: {reason}"
        super().__init__(message)


class HistoryError(CalculatorError):
    """历史记录错误。

    当历史记录操作失败时抛出。
    """

    def __init__(self, operation: str, reason: str = "历史记录操作失败") -> None:
        """初始化异常。

        Args:
            operation: 失败的操作名称。
            reason: 失败原因。
        """
        self.operation = operation
        self.reason = reason
        message = f"历史记录操作 '{operation}' 失败: {reason}"
        super().__init__(message)


class ConfigurationError(CalculatorError):
    """配置错误。

    当配置加载或验证失败时抛出。
    """

    def __init__(self, setting: str, value: Any, reason: str = "配置无效") -> None:
        """初始化异常。

        Args:
            setting: 配置项名称。
            value: 无效的配置值。
            reason: 无效原因。
        """
        self.setting = setting
        self.value = value
        self.reason = reason
        message = f"配置项 '{setting}' 值 '{value}' 无效: {reason}"
        super().__init__(message)


class ThemeError(CalculatorError):
    """主题错误。

    当主题加载或切换失败时抛出。
    """

    def __init__(self, theme_name: str, reason: str = "主题加载失败") -> None:
        """初始化异常。

        Args:
            theme_name: 主题名称。
            reason: 失败原因。
        """
        self.theme_name = theme_name
        self.reason = reason
        message = f"主题 '{theme_name}' 错误: {reason}"
        super().__init__(message)


__all__ = [
    "CalculatorError",
    "EvaluationError",
    "DivisionByZeroError",
    "InvalidExpressionError",
    "UndefinedVariableError",
    "UndefinedFunctionError",
    "MemoryError",
    "HistoryError",
    "ConfigurationError",
    "ThemeError",
]
