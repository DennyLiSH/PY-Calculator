"""测试共享 fixtures。"""

import pytest
from decimal import Decimal

from calculator.core import ExpressionEvaluator, HistoryManager, MemoryManager


@pytest.fixture
def evaluator() -> ExpressionEvaluator:
    """创建表达式求值器实例。"""
    return ExpressionEvaluator()


@pytest.fixture
def memory() -> MemoryManager:
    """创建内存管理器实例。"""
    return MemoryManager()


@pytest.fixture
def history() -> HistoryManager:
    """创建历史管理器实例。"""
    return HistoryManager(max_entries=10)
