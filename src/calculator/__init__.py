"""Python 计算器应用。

一个跨平台的 GUI 计算器，支持：
- 基本四则运算
- 科学计算函数
- 内存操作 (M+/M-/MR/MC)
- 计算历史记录
- 双主题支持 (亮色/暗色)
- 键盘快捷键
"""

from calculator.logging_config import setup_logging
from calculator.ui import CalculatorApp

# 初始化日志系统
setup_logging()

__version__ = "1.0.0"
__author__ = "Developer"

__all__ = ["CalculatorApp"]
