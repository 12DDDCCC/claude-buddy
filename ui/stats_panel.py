"""属性面板：5项属性条（可折叠）"""
import pygame
from buddy.types import Buddy
from buddy.species import STAT_NAMES
from render.fonts import get_font

STAT_LABELS = {
    "debugging": "DBG", "patience": "PAT", "chaos": "CHA",
    "wisdom": "WIS", "snark": "SNK",
}
STAT_COLORS = {
    "debugging": (100, 200, 255), "patience": (100, 255, 100),
    "chaos": (255, 150, 50), "wisdom": (200, 150, 255), "snark": (255, 100, 150),
}


class StatsPanel:
    def __init__(self, width=110):
        self._width = width
        self._expanded = False

    @property
    def expanded(self):
        return self._expanded

    def toggle(self):
        self._expanded = not self._expanded

    def draw(self, surface, buddy: Buddy, x=5, y=0):
        if not self._expanded:
            return 0

        font = get_font(9)
        bar_h = 3
        spacing = 12

        for i, stat_name in enumerate(STAT_NAMES):
            value = getattr(buddy.stats, stat_name)
            label = STAT_LABELS.get(stat_name, stat_name[:3])
            color = STAT_COLORS.get(stat_name, (200, 200, 200))
            sy = y + i * spacing

            # 标签
            ls = font.render(f"{label}", True, (180, 180, 180))
            surface.blit(ls, (x, sy))

            # 数值
            vs = font.render(f"{value}", True, color)
            surface.blit(vs, (x + 28, sy))

            # 小条
            bx = x + 52
            bw = self._width - 56
            ratio = value / 100.0
            pygame.draw.rect(surface, (40, 40, 50), (bx, sy + 2, bw, bar_h))
            pygame.draw.rect(surface, color, (bx, sy + 2, int(bw * ratio), bar_h))

        return len(STAT_NAMES) * spacing
