"""测试内存管理器。"""

import pytest
from decimal import Decimal

from calculator.core import MemoryManager


class TestMemoryManager:
    """MemoryManager 测试。"""

    def test_initial_value_is_zero(self, memory: MemoryManager) -> None:
        """测试初始值为零。"""
        assert memory.value == Decimal("0")
        assert memory.recall() == Decimal("0")

    def test_initially_no_value(self, memory: MemoryManager) -> None:
        """测试初始状态无值。"""
        assert memory.has_value() is False

    def test_add_to_memory(self, memory: MemoryManager) -> None:
        """测试添加到内存。"""
        memory.add(Decimal("10"))
        assert memory.value == Decimal("10")
        assert memory.has_value() is True

    def test_add_multiple_times(self, memory: MemoryManager) -> None:
        """测试多次添加。"""
        memory.add(Decimal("10"))
        memory.add(Decimal("5"))
        assert memory.value == Decimal("15")

    def test_subtract_from_memory(self, memory: MemoryManager) -> None:
        """测试从内存减去。"""
        memory.add(Decimal("10"))
        memory.subtract(Decimal("3"))
        assert memory.value == Decimal("7")

    def test_subtract_to_negative(self, memory: MemoryManager) -> None:
        """测试减到负数。"""
        memory.subtract(Decimal("5"))
        assert memory.value == Decimal("-5")

    def test_store_value(self, memory: MemoryManager) -> None:
        """测试存储值。"""
        memory.store(Decimal("42"))
        assert memory.value == Decimal("42")

    def test_store_overwrites(self, memory: MemoryManager) -> None:
        """测试存储覆盖之前值。"""
        memory.store(Decimal("10"))
        memory.store(Decimal("20"))
        assert memory.value == Decimal("20")

    def test_clear_memory(self, memory: MemoryManager) -> None:
        """测试清除内存。"""
        memory.add(Decimal("10"))
        memory.clear()
        assert memory.value == Decimal("0")
        assert memory.has_value() is False

    def test_recall_returns_value(self, memory: MemoryManager) -> None:
        """测试召回返回正确值。"""
        memory.store(Decimal("123.45"))
        assert memory.recall() == Decimal("123.45")

    def test_listener_notified_on_add(self, memory: MemoryManager) -> None:
        """测试添加时监听器被通知。"""
        notified_values: list[Decimal] = []

        def listener(value: Decimal) -> None:
            notified_values.append(value)

        memory.register_listener(listener)
        memory.add(Decimal("10"))

        assert len(notified_values) == 1
        assert notified_values[0] == Decimal("10")

    def test_listener_notified_on_subtract(self, memory: MemoryManager) -> None:
        """测试减去时监听器被通知。"""
        notified_values: list[Decimal] = []

        def listener(value: Decimal) -> None:
            notified_values.append(value)

        memory.register_listener(listener)
        memory.add(Decimal("10"))
        memory.subtract(Decimal("3"))

        assert len(notified_values) == 2
        assert notified_values[1] == Decimal("7")

    def test_listener_notified_on_clear(self, memory: MemoryManager) -> None:
        """测试清除时监听器被通知。"""
        notified_values: list[Decimal] = []

        def listener(value: Decimal) -> None:
            notified_values.append(value)

        memory.register_listener(listener)
        memory.store(Decimal("10"))
        memory.clear()

        assert notified_values[-1] == Decimal("0")

    def test_unregister_listener(self, memory: MemoryManager) -> None:
        """测试移除监听器。"""
        notified_values: list[Decimal] = []

        def listener(value: Decimal) -> None:
            notified_values.append(value)

        memory.register_listener(listener)
        memory.add(Decimal("10"))

        memory.unregister_listener(listener)
        memory.add(Decimal("5"))

        # 移除后不应再收到通知
        assert len(notified_values) == 1

    def test_multiple_listeners(self, memory: MemoryManager) -> None:
        """测试多个监听器。"""
        values1: list[Decimal] = []
        values2: list[Decimal] = []

        memory.register_listener(lambda v: values1.append(v))
        memory.register_listener(lambda v: values2.append(v))

        memory.store(Decimal("42"))

        assert len(values1) == 1
        assert len(values2) == 1
        assert values1[0] == Decimal("42")
        assert values2[0] == Decimal("42")
