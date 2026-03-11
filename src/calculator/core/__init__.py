"""计算器核心模块。

提供计算器的核心功能：表达式求值、内存管理、历史记录。
"""

from .evaluator import ExpressionEvaluator
from .exceptions import (
    CalculatorError,
    ConfigurationError,
    DivisionByZeroError,
    EvaluationError,
    HistoryError,
    InvalidExpressionError,
    MemoryError,
    ThemeError,
    UndefinedFunctionError,
    UndefinedVariableError,
)
from .history import HistoryEntry, HistoryManager
from .memory import MemoryManager

__all__ = [
    # 求值器
    "ExpressionEvaluator",
    # 内存
    "MemoryManager",
    # 历史
    "HistoryManager",
    "HistoryEntry",
    # 异常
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
