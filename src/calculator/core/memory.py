"""内存管理器。

实现计算器的内存功能：M+ (加), M- (减), MR (召回), MC (清除)。
"""

from collections.abc import Callable
from decimal import Decimal


class MemoryManager:
    """计算器内存管理器。

    管理单个存储值，支持加减、召回和清除操作。

    Examples:
        >>> memory = MemoryManager()
        >>> memory.add(Decimal("10"))
        >>> memory.recall()
        Decimal('10')
        >>> memory.subtract(Decimal("3"))
        >>> memory.recall()
        Decimal('7')
    """

    def __init__(self) -> None:
        """初始化内存管理器。"""
        self._value: Decimal = Decimal("0")
        self._listeners: list[Callable[[Decimal], None]] = []

    @property
    def value(self) -> Decimal:
        """获取当前内存值。"""
        return self._value

    def add(self, value: Decimal) -> None:
        """将值加到内存中 (M+)。

        Args:
            value: 要添加的值。
        """
        self._value += value
        self._notify_listeners()

    def subtract(self, value: Decimal) -> None:
        """从内存中减去值 (M-)。

        Args:
            value: 要减去的值。
        """
        self._value -= value
        self._notify_listeners()

    def recall(self) -> Decimal:
        """召回内存中的值 (MR)。

        Returns:
            内存中存储的值。
        """
        return self._value

    def clear(self) -> None:
        """清除内存 (MC)。"""
        self._value = Decimal("0")
        self._notify_listeners()

    def store(self, value: Decimal) -> None:
        """存储值到内存 (MS)。

        Args:
            value: 要存储的值。
        """
        self._value = value
        self._notify_listeners()

    def has_value(self) -> bool:
        """检查内存中是否有非零值。

        Returns:
            True 如果内存值不为零。
        """
        return self._value != Decimal("0")

    def register_listener(self, callback: Callable[[Decimal], None]) -> None:
        """注册内存变化监听器。

        Args:
            callback: 当内存值变化时调用的函数。
        """
        if callback not in self._listeners:
            self._listeners.append(callback)

    def unregister_listener(self, callback: Callable[[Decimal], None]) -> None:
        """移除内存变化监听器。

        Args:
            callback: 要移除的监听器函数。
        """
        if callback in self._listeners:
            self._listeners.remove(callback)

    def _notify_listeners(self) -> None:
        """通知所有监听器内存值已变化。"""
        for listener in self._listeners:
            listener(self._value)


__all__ = ["MemoryManager"]
