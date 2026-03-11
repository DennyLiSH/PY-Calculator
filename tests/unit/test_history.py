"""测试历史记录管理器。"""

import pytest
from decimal import Decimal
from datetime import datetime
from uuid import UUID

from calculator.core import HistoryManager, HistoryEntry


class TestHistoryEntry:
    """HistoryEntry 测试。"""

    def test_create_entry(self) -> None:
        """测试创建历史记录条目。"""
        entry = HistoryEntry(
            expression="2 + 2",
            result=Decimal("4"),
        )

        assert entry.expression == "2 + 2"
        assert entry.result == Decimal("4")
        assert isinstance(entry.timestamp, datetime)
        assert isinstance(entry.id, UUID)

    def test_to_dict(self) -> None:
        """测试序列化为字典。"""
        entry = HistoryEntry(
            expression="10 / 2",
            result=Decimal("5"),
        )

        data = entry.to_dict()

        assert data["expression"] == "10 / 2"
        assert data["result"] == "5"
        assert "id" in data
        assert "timestamp" in data

    def test_from_dict(self) -> None:
        """测试从字典反序列化。"""
        data = {
            "id": "12345678-1234-5678-1234-567812345678",
            "expression": "3 * 4",
            "result": "12",
            "timestamp": "2024-01-01T12:00:00",
        }

        entry = HistoryEntry.from_dict(data)

        assert entry.expression == "3 * 4"
        assert entry.result == Decimal("12")
        assert str(entry.id) == "12345678-1234-5678-1234-567812345678"

    def test_round_trip_serialization(self) -> None:
        """测试序列化后反序列化保持数据一致。"""
        original = HistoryEntry(
            expression="sqrt(16)",
            result=Decimal("4"),
        )

        data = original.to_dict()
        restored = HistoryEntry.from_dict(data)

        assert restored.expression == original.expression
        assert restored.result == original.result
        assert restored.id == original.id


class TestHistoryManager:
    """HistoryManager 测试。"""

    def test_empty_history(self, history: HistoryManager) -> None:
        """测试空历史记录。"""
        assert len(history) == 0
        assert history.get_all() == []
        assert not history  # __bool__

    def test_add_entry(self, history: HistoryManager) -> None:
        """测试添加历史记录。"""
        entry = history.add("2 + 2", Decimal("4"))

        assert len(history) == 1
        assert entry.expression == "2 + 2"
        assert entry.result == Decimal("4")

    def test_get_all(self, history: HistoryManager) -> None:
        """测试获取所有记录。"""
        history.add("1 + 1", Decimal("2"))
        history.add("2 + 2", Decimal("4"))

        entries = history.get_all()
        assert len(entries) == 2

    def test_get_recent(self, history: HistoryManager) -> None:
        """测试获取最近记录。"""
        for i in range(5):
            history.add(f"{i} + {i}", Decimal(str(i * 2)))

        recent = history.get_recent(3)
        assert len(recent) == 3

    def test_max_entries_limit(self) -> None:
        """测试最大记录限制。"""
        manager = HistoryManager(max_entries=3)

        manager.add("1", Decimal("1"))
        manager.add("2", Decimal("2"))
        manager.add("3", Decimal("3"))
        manager.add("4", Decimal("4"))

        assert len(manager) == 3
        # 最旧的记录被移除
        entries = manager.get_all()
        assert entries[0].expression == "2"

    def test_clear_history(self, history: HistoryManager) -> None:
        """测试清除历史记录。"""
        history.add("1 + 1", Decimal("2"))
        history.add("2 + 2", Decimal("4"))

        history.clear()

        assert len(history) == 0

    def test_delete_by_id(self, history: HistoryManager) -> None:
        """测试按 ID 删除。"""
        entry = history.add("5 + 5", Decimal("10"))

        assert history.delete(entry.id) is True
        assert len(history) == 0

    def test_delete_nonexistent_id(self, history: HistoryManager) -> None:
        """测试删除不存在的 ID。"""
        from uuid import uuid4

        result = history.delete(uuid4())
        assert result is False

    def test_get_by_id(self, history: HistoryManager) -> None:
        """测试按 ID 获取。"""
        entry = history.add("7 * 7", Decimal("49"))

        found = history.get_by_id(entry.id)
        assert found is not None
        assert found.expression == "7 * 7"

    def test_get_by_id_not_found(self, history: HistoryManager) -> None:
        """测试获取不存在的 ID。"""
        from uuid import uuid4

        found = history.get_by_id(uuid4())
        assert found is None

    def test_to_dict_list(self, history: HistoryManager) -> None:
        """测试序列化为字典列表。"""
        history.add("1 + 1", Decimal("2"))
        history.add("2 + 2", Decimal("4"))

        data = history.to_dict_list()
        assert len(data) == 2
        assert data[0]["expression"] == "1 + 1"

    def test_from_dict_list(self) -> None:
        """测试从字典列表反序列化。"""
        data = [
            {
                "id": "12345678-1234-5678-1234-567812345678",
                "expression": "1 + 1",
                "result": "2",
                "timestamp": "2024-01-01T12:00:00",
            },
            {
                "id": "87654321-4321-8765-4321-876543218765",
                "expression": "2 + 2",
                "result": "4",
                "timestamp": "2024-01-01T12:01:00",
            },
        ]

        manager = HistoryManager.from_dict_list(data)
        assert len(manager) == 2

    def test_change_max_entries(self) -> None:
        """测试更改最大记录数。"""
        manager = HistoryManager(max_entries=10)
        for i in range(5):
            manager.add(str(i), Decimal(str(i)))

        manager.max_entries = 3

        assert len(manager) == 3
