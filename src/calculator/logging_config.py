"""日志配置模块。

提供统一的日志配置。
"""

import logging
import sys


def setup_logging(level: str = "INFO") -> logging.Logger:
    """配置应用日志。

    Args:
        level: 日志级别，默认 INFO。

    Returns:
        配置好的 Logger 实例。
    """
    logger = logging.getLogger("calculator")
    logger.setLevel(getattr(logging, level.upper()))

    logger.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    return logger


def get_logger(name: str = "calculator") -> logging.Logger:
    """获取日志器。

    Args:
        name: 日志器名称。

    Returns:
        Logger 实例。
    """
    return logging.getLogger(name)


__all__ = ["setup_logging", "get_logger"]
