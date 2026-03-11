"""主题管理器。

管理主题切换和应用。
"""

from collections.abc import Callable

from .colors import DARK_THEME, LIGHT_THEME, ThemeColors


class ThemeManager:
    """主题管理器。

    管理主题切换，支持监听器模式通知主题变化。

    Examples:
        >>> manager = ThemeManager()
        >>> manager.get_current().name
        'light'
        >>> manager.toggle()
        'dark'
    """

    THEMES: dict[str, ThemeColors] = {
        "light": LIGHT_THEME,
        "dark": DARK_THEME,
    }

    def __init__(self, initial_theme: str = "light") -> None:
        """初始化主题管理器。

        Args:
            initial_theme: 初始主题名称。
        """
        self._current_theme = initial_theme
        self._listeners: list[Callable[[ThemeColors], None]] = []

    @property
    def current_theme(self) -> str:
        """获取当前主题名称。"""
        return self._current_theme

    def get_current(self) -> ThemeColors:
        """获取当前主题颜色配置。

        Returns:
            当前主题的 ThemeColors 实例。
        """
        return self.THEMES[self._current_theme]

    def toggle(self) -> str:
        """切换主题（light <-> dark）。

        Returns:
            切换后的主题名称。
        """
        self._current_theme = "dark" if self._current_theme == "light" else "light"
        self._notify_listeners()
        return self._current_theme

    def set_theme(self, name: str) -> None:
        """设置指定主题。

        Args:
            name: 主题名称 ("light" 或 "dark")。

        Raises:
            ValueError: 如果主题名称无效。
        """
        if name not in self.THEMES:
            raise ValueError(f"未知的主题: {name}")
        if self._current_theme != name:
            self._current_theme = name
            self._notify_listeners()

    def register_listener(self, callback: Callable[[ThemeColors], None]) -> None:
        """注册主题变化监听器。

        Args:
            callback: 主题变化时调用的函数。
        """
        if callback not in self._listeners:
            self._listeners.append(callback)

    def unregister_listener(self, callback: Callable[[ThemeColors], None]) -> None:
        """移除主题变化监听器。

        Args:
            callback: 要移除的监听器函数。
        """
        if callback in self._listeners:
            self._listeners.remove(callback)

    def _notify_listeners(self) -> None:
        """通知所有监听器主题已变化。"""
        theme = self.get_current()
        for listener in self._listeners:
            listener(theme)

    @classmethod
    def get_available_themes(cls) -> list[str]:
        """获取所有可用的主题名称。

        Returns:
            主题名称列表。
        """
        return list(cls.THEMES.keys())


__all__ = ["ThemeManager"]
