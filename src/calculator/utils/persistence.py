"""持久化工具函数。

处理配置和历史记录的保存和加载。
"""

import json
import logging
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from .constants import CONFIG_FILE, HISTORY_FILE

logger = logging.getLogger(__name__)


def save_json(data: dict[str, Any] | list[dict[str, Any]], path: Path) -> None:
    """保存数据到 JSON 文件。

    使用原子写入避免数据损坏。

    Args:
        data: 要保存的数据。
        path: 文件路径。
    """
    temp_path = path.with_suffix(".tmp")

    def default_encoder(obj: Any) -> Any:
        """JSON 序列化编码器。"""
        if isinstance(obj, Decimal):
            return str(obj)
        if isinstance(obj, datetime):
            return obj.isoformat()
        raise TypeError(f"无法序列化类型: {type(obj)}")

    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=default_encoder, ensure_ascii=False)

    # 原子重命名
    temp_path.replace(path)


def load_json(path: Path) -> dict[str, Any] | list[dict[str, Any]] | None:
    """从 JSON 文件加载数据。

    Args:
        path: 文件路径。

    Returns:
        加载的数据，如果文件不存在则返回 None。
    """
    if not path.exists():
        return None

    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)  # type: ignore[no-any-return]
    except (json.JSONDecodeError, OSError) as e:
        logger.warning(f"加载 JSON 文件失败: {path}, 错误: {e}")
        return None


def save_settings(settings: dict[str, Any], data_dir: Path) -> None:
    """保存设置到配置文件。

    Args:
        settings: 设置字典。
        data_dir: 数据目录。
    """
    save_json(settings, data_dir / CONFIG_FILE)


def load_settings(data_dir: Path) -> dict[str, Any] | None:
    """从配置文件加载设置。

    Args:
        data_dir: 数据目录。

    Returns:
        设置字典，如果文件不存在则返回 None。
    """
    result = load_json(data_dir / CONFIG_FILE)
    return result if isinstance(result, dict) else None


def save_history(entries: list[dict[str, Any]], data_dir: Path) -> None:
    """保存历史记录到文件。

    Args:
        entries: 历史记录列表。
        data_dir: 数据目录。
    """
    save_json(entries, data_dir / HISTORY_FILE)


def load_history(data_dir: Path) -> list[dict[str, Any]]:
    """从文件加载历史记录。

    Args:
        data_dir: 数据目录。

    Returns:
        历史记录列表。
    """
    result = load_json(data_dir / HISTORY_FILE)
    return result if isinstance(result, list) else []


__all__ = [
    "save_json",
    "load_json",
    "save_settings",
    "load_settings",
    "save_history",
    "load_history",
]
