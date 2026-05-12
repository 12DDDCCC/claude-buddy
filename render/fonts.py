"""字体工具：安全获取 Pygame 字体"""
import pygame


def get_font(size: int = 12) -> pygame.font.Font:
    """安全获取字体，SysFont 失败时回退到默认字体"""
    try:
        return pygame.font.SysFont("consolas", size)
    except (TypeError, OSError, RuntimeError):
        return pygame.font.Font(None, size)
