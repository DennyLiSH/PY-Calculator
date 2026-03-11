"""计算历史记录管理器。

存储和管理计算历史，支持持久化。
"""

import logging
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import Any
from uuid import UUID, uuid4

logger = logging.getLogger(__name__)


@dataclass
class HistoryEntry:
    """单条计算历史记录。

    Attributes:
        expression: 计算的表达式。
        result: 计算结果。
        timestamp: 记录创建时间。
        id: 唯一标识符。
    """

    expression: str
    result: Decimal
    timestamp: datetime = field(default_factory=datetime.now)
    id: UUID = field(default_factory=uuid4)

    def to_dict(self) -> dict[str, Any]:
        """转换为字典用于序列化。

        Returns:
            包含所有属性的字典。
        """
        return {
            "id": str(self.id),
            "expression": self.expression,
            "result": str(self.result),
            "timestamp": self.timestamp.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> HistoryEntry:
        """从字典创建实例。

        Args:
            data: 包含历史记录数据的字典。

        Returns:
            HistoryEntry 实例。
        """
        return cls(
            id=UUID(data["id"]),
            expression=data["expression"],
            result=Decimal(data["result"]),
            timestamp=datetime.fromisoformat(data["timestamp"]),
        )


class HistoryManager:
    """计算历史管理器。

    管理计算历史记录，支持添加、删除、清空和持久化。

    Examples:
        >>> history = HistoryManager(max_entries=5)
        >>> entry = history.add("2 + 2", Decimal("4"))
        >>> len(history)
        1
        >>> history.get_all()[0].expression
        '2 + 2'
    """

    def __init__(self, max_entries: int = 100) -> None:
        """初始化历史管理器。

        Args:
            max_entries: 最大保存条目数，默认 100。
        """
        self._entries: list[HistoryEntry] = []
        self._max_entries = max_entries

    @property
    def max_entries(self) -> int:
        """获取最大条目数。"""
        return self._max_entries

    @max_entries.setter
    def max_entries(self, value: int) -> None:
        """设置最大条目数。

        Args:
            value: 新的最大条目数。

        Raises:
            ValueError: 如果值小于 0。
        """
        if value < 0:
            raise ValueError("最大条目数不能为负数")
        self._max_entries = value
        # 如果当前条目数超过新限制，移除最旧的
        while len(self._entries) > self._max_entries:
            self._entries.pop(0)

    def add(self, expression: str, result: Decimal) -> HistoryEntry:
        """添加新的历史记录。

        Args:
            expression: 计算的表达式。
            result: 计算结果。

        Returns:
            新创建的历史记录条目。
        """
        entry = HistoryEntry(expression=expression, result=result)
        self._entries.append(entry)

        # 超过限制时移除最旧的
        while len(self._entries) > self._max_entries:
            self._entries.pop(0)

        return entry

    def get_all(self) -> list[HistoryEntry]:
        """获取所有历史记录。

        Returns:
            所有历史记录列表，按时间顺序排列。
        """
        return list(self._entries)

    def get_recent(self, count: int = 10) -> list[HistoryEntry]:
        """获取最近的 N 条历史记录。

        Args:
            count: 要获取的条目数。

        Returns:
            最近的历史记录列表。
        """
        return self._entries[-count:] if count > 0 else []

    def get_by_id(self, entry_id: UUID) -> HistoryEntry | None:
        """根据 ID 获取历史记录。

        Args:
            entry_id: 历史记录 ID。

        Returns:
            找到的历史记录，如果不存在返回 None。
        """
        for entry in self._entries:
            if entry.id == entry_id:
                return entry
        return None

    def delete(self, entry_id: UUID) -> bool:
        """删除指定的历史记录。

        Args:
            entry_id: 要删除的历史记录 ID。

        Returns:
            True 如果删除成功，False 如果未找到。
        """
        for i, entry in enumerate(self._entries):
            if entry.id == entry_id:
                self._entries.pop(i)
                return True
        return False

    def clear(self) -> None:
        """清除所有历史记录。"""
        self._entries.clear()

    def __len__(self) -> int:
        """返回历史记录条目数。"""
        return len(self._entries)

    def __bool__(self) -> bool:
        """返回是否有历史记录。"""
        return bool(self._entries)

    def to_dict_list(self) -> list[dict[str, Any]]:
        """转换为字典列表用于持久化。

        Returns:
            包含所有历史记录的字典列表。
        """
        return [entry.to_dict() for entry in self._entries]

    @classmethod
    def from_dict_list(
        cls, data: list[dict[str, Any]], max_entries: int = 100
    ) -> HistoryManager:
        """从字典列表创建实例。

        Args:
            data: 包含历史记录数据的字典列表。
            max_entries: 最大条目数。

        Returns:
            HistoryManager 实例。
        """
        manager = cls(max_entries=max_entries)
        for item in data:
            try:
                entry = HistoryEntry.from_dict(item)
                manager._entries.append(entry)
            except (KeyError, ValueError) as e:
                # 跳过无效的条目
                logger.warning(f"跳过无效的历史记录条目: {item}, 错误: {e}")
                continue
        return manager


__all__ = ["HistoryManager", "HistoryEntry"]
