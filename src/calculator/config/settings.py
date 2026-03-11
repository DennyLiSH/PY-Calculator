"""应用配置管理。

使用 pydantic-settings 管理应用设置，支持环境变量和配置文件。
"""

from pathlib import Path
from typing import Any

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用设置。

    设置加载优先级（从低到高）：
    1. 代码中的默认值
    2. 配置文件 (config.json)
    3. 环境变量 (CALCULATOR_*)

    Attributes:
        theme: 主题名称 ("light" 或 "dark")。
        font_family: 字体名称。
        font_size: 字体大小。
        scientific_mode: 是否启用科学模式。
        angle_mode: 角度模式 ("degrees" 或 "radians")。
        max_history: 最大历史记录数。
        decimal_places: 小数位数。
        window_width: 窗口宽度。
        window_height: 窗口高度。
        remember_position: 是否记住窗口位置。
        position_x: 窗口 X 坐标。
        position_y: 窗口 Y 坐标。
    """

    model_config = SettingsConfigDict(
        env_prefix="CALCULATOR_",
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # 外观设置
    theme: str = Field(default="light", description="主题名称")
    font_family: str = Field(default="Segoe UI", description="字体名称")
    font_size: int = Field(default=14, ge=10, le=24, description="字体大小")

    # 行为设置
    scientific_mode: bool = Field(default=False, description="科学计算模式")
    angle_mode: str = Field(default="degrees", description="角度模式")
    max_history: int = Field(default=100, ge=0, le=1000, description="最大历史记录数")
    decimal_places: int = Field(default=10, ge=0, le=15, description="小数位数")

    # 窗口设置
    window_width: int = Field(default=350, ge=250, le=800, description="窗口宽度")
    window_height: int = Field(default=500, ge=400, le=1000, description="窗口高度")
    remember_position: bool = Field(default=True, description="记住窗口位置")
    position_x: int | None = Field(default=None, description="窗口 X 坐标")
    position_y: int | None = Field(default=None, description="窗口 Y 坐标")

    @field_validator("theme")
    @classmethod
    def validate_theme(cls, v: str) -> str:
        """验证主题名称。"""
        if v not in ("light", "dark"):
            raise ValueError(f"无效的主题: {v}，必须是 'light' 或 'dark'")
        return v

    @field_validator("angle_mode")
    @classmethod
    def validate_angle_mode(cls, v: str) -> str:
        """验证角度模式。"""
        if v not in ("degrees", "radians"):
            raise ValueError(f"无效的角度模式: {v}，必须是 'degrees' 或 'radians'")
        return v

    def to_dict(self) -> dict[str, Any]:
        """转换为字典用于持久化。

        Returns:
            包含所有设置的字典。
        """
        return self.model_dump()

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Settings:
        """从字典创建实例。

        Args:
            data: 包含设置的字典。

        Returns:
            Settings 实例。
        """
        return cls(**data)


def get_user_data_dir() -> Path:
    """获取平台特定的用户数据目录。

    Returns:
        - Windows: %APPDATA%/calculator
        - macOS: ~/Library/Application Support/calculator
        - Linux: ~/.local/share/calculator
    """
    import platform

    system = platform.system()

    if system == "Windows":
        import os

        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif system == "Darwin":
        base = Path.home() / "Library" / "Application Support"
    else:  # Linux and others
        base = Path.home() / ".local" / "share"

    data_dir = base / "calculator"
    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir


__all__ = ["Settings", "get_user_data_dir"]
