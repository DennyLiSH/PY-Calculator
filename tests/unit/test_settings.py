"""测试配置管理。"""

import pytest

from calculator.config import Settings


class TestSettings:
    """Settings 测试。"""

    def test_default_values(self) -> None:
        """测试默认值。"""
        settings = Settings()

        assert settings.theme == "light"
        assert settings.scientific_mode is False
        assert settings.angle_mode == "degrees"
        assert settings.max_history == 100
        assert settings.decimal_places == 10

    def test_custom_values(self) -> None:
        """测试自定义值。"""
        settings = Settings(
            theme="dark",
            scientific_mode=True,
            angle_mode="radians",
        )

        assert settings.theme == "dark"
        assert settings.scientific_mode is True
        assert settings.angle_mode == "radians"

    def test_invalid_theme_raises_error(self) -> None:
        """测试无效主题抛出错误。"""
        with pytest.raises(ValueError):
            Settings(theme="invalid")

    def test_invalid_angle_mode_raises_error(self) -> None:
        """测试无效角度模式抛出错误。"""
        with pytest.raises(ValueError):
            Settings(angle_mode="invalid")

    def test_to_dict(self) -> None:
        """测试序列化为字典。"""
        settings = Settings(theme="dark")
        data = settings.to_dict()

        assert data["theme"] == "dark"
        assert "font_family" in data
        assert "max_history" in data

    def test_from_dict(self) -> None:
        """测试从字典反序列化。"""
        data = {
            "theme": "dark",
            "scientific_mode": True,
            "angle_mode": "radians",
        }

        settings = Settings.from_dict(data)

        assert settings.theme == "dark"
        assert settings.scientific_mode is True
        assert settings.angle_mode == "radians"

    def test_round_trip(self) -> None:
        """测试序列化后反序列化保持数据一致。"""
        original = Settings(
            theme="dark",
            scientific_mode=True,
            font_size=16,
            max_history=50,
        )

        data = original.to_dict()
        restored = Settings.from_dict(data)

        assert restored.theme == original.theme
        assert restored.scientific_mode == original.scientific_mode
        assert restored.font_size == original.font_size
        assert restored.max_history == original.max_history
