"""特效渲染器：光晕、闪光（colorkey 兼容版）"""
import math
import pygame
from buddy.species import Rarity


class EffectsRenderer:
    def __init__(self):
        self._time = 0

    def update(self, dt):
        self._time += dt

    def draw_glow(self, surface, cx, cy, radius, color):
        """绘制光晕 (Rare+) — 用圆环模拟"""
        r = int(radius + math.sin(self._time * 3) * 2)
        # 用浅色圆环代替半透明光晕
        glow_color = tuple(min(255, c + 40) for c in color)
        pygame.draw.circle(surface, glow_color, (int(cx), int(cy)), r, 2)

    def draw_rainbow(self, surface, x, y, width, height):
        """绘制彩虹流光 (Legendary) — 用色相旋转线条"""
        hue = (self._time * 60) % 360
        for i in range(0, int(height), 2):
            h = (hue + i * 15) % 360
            color = self._hsv_to_rgb(h, 0.7, 0.9)
            pygame.draw.line(surface, color, (int(x), int(y + i)), (int(x + width), int(y + i)), 1)

    def draw_shiny_sparkle(self, surface, x, y):
        """闪光特效 (Shiny)"""
        for i in range(3):
            angle = self._time * 3 + i * 2.094
            sx = x + math.cos(angle) * 12
            sy = y + math.sin(angle) * 12
            size = max(1, int(2 + math.sin(self._time * 5 + i)))
            pygame.draw.circle(surface, (255, 215, 0), (int(sx), int(sy)), size)

    def draw_rarity_effects(self, surface, x, y, rarity, width, height):
        """根据稀有度绘制特效"""
        if rarity == Rarity.RARE:
            self.draw_glow(surface, x + width // 2, y + height // 2,
                           max(width, height) // 2 + 3, (100, 150, 255))
        elif rarity == Rarity.EPIC:
            self.draw_glow(surface, x + width // 2, y + height // 2,
                           max(width, height) // 2 + 5, (180, 100, 255))
        elif rarity == Rarity.LEGENDARY:
            self.draw_rainbow(surface, x - 3, y - 3, width + 6, height + 6)
            self.draw_glow(surface, x + width // 2, y + height // 2,
                           max(width, height) // 2 + 6, (255, 215, 0))

    @staticmethod
    def _hsv_to_rgb(h, s, v):
        c = v * s
        x = c * (1 - abs((h / 60) % 2 - 1))
        m = v - c
        if h < 60: r, g, b = c, x, 0
        elif h < 120: r, g, b = x, c, 0
        elif h < 180: r, g, b = 0, c, x
        elif h < 240: r, g, b = 0, x, c
        elif h < 300: r, g, b = x, 0, c
        else: r, g, b = c, 0, x
        return (int((r + m) * 255), int((g + m) * 255), int((b + m) * 255))
