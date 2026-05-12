"""极简状态栏：Lv 数字 + 细能量条"""
import pygame
from buddy.species import Rarity, RARITY_COLORS
from buddy.types import Buddy
from render.fonts import get_font


class StatusBar:
    def __init__(self, width=110):
        self._width = width
        self._bar_height = 3
        self._font = None

    def draw(self, surface, buddy: Buddy, x=5, y=3):
        font = get_font(10)

        # Lv 数字
        rarity_color = RARITY_COLORS.get(buddy.rarity, (200, 200, 200))
        level_text = f"Lv.{buddy.level}"
        text_surf = font.render(level_text, True, rarity_color)
        surface.blit(text_surf, (x, y))

        # 稀有度标记
        if buddy.rarity != Rarity.COMMON:
            star = {"uncommon": "+", "rare": "++", "epic": "+++", "legendary": "★"}.get(
                buddy.rarity.value, "")
            star_surf = font.render(star, True, rarity_color)
            surface.blit(star_surf, (x + text_surf.get_width() + 2, y))

        # 能量条
        bar_y = y + 14
        bar_w = self._width
        ratio = max(0, min(1, buddy.energy / 100.0))
        # 背景
        pygame.draw.rect(surface, (40, 40, 50), (x, bar_y, bar_w, self._bar_height))
        # 填充
        if ratio > 0.3:
            fill_color = (100, 220, 100)
        elif ratio > 0.1:
            fill_color = (255, 200, 60)
        else:
            fill_color = (255, 80, 80)
        pygame.draw.rect(surface, fill_color, (x, bar_y, int(bar_w * ratio), self._bar_height))
