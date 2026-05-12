"""对话气泡：小而圆，紧贴宠物上方"""
import time
import pygame
from render.fonts import get_font


class SpeechBubble:
    def __init__(self, width=110, display_time=5.0, fade_time=1.0):
        self._width = width
        self._display_time = display_time
        self._fade_time = fade_time
        self._text = ""
        self._start_time = 0
        self._font = None
        self._visible = False

    @property
    def visible(self):
        return self._visible

    def show(self, text: str):
        self._text = text
        self._start_time = time.time()
        self._visible = True

    def hide(self):
        self._visible = False
        self._text = ""

    def draw(self, surface, x, y):
        if not self._visible or not self._text:
            return

        elapsed = time.time() - self._start_time
        if elapsed > self._display_time + self._fade_time:
            self._visible = False
            return

        alpha = 255
        if elapsed > self._display_time:
            alpha = int(255 * (1 - (elapsed - self._display_time) / self._fade_time))

        font = get_font(10)

        # 简单换行
        text = self._text
        lines = []
        while text:
            for i in range(len(text), 0, -1):
                if font.size(text[:i])[0] <= self._width - 8:
                    lines.append(text[:i])
                    text = text[i:].lstrip()
                    break
            else:
                lines.append(text[:8])
                text = text[8:].lstrip()

        line_h = font.get_linesize()
        h = len(lines) * line_h + 6
        w = self._width

        # 气泡背景（半透明深色圆角矩形）
        # 注意：colorkey 模式下不能用 SRCALPHA，用深灰代替
        bubble = pygame.Surface((w, h))
        bubble.fill((0, 0, 0))
        bubble.set_colorkey((0, 0, 0))
        pygame.draw.rect(bubble, (40, 42, 54), (0, 0, w, h), border_radius=5)
        pygame.draw.rect(bubble, (80, 82, 100), (0, 0, w, h), 1, border_radius=5)

        # 文字
        ty = 3
        for line in lines:
            ts = font.render(line, True, (230, 230, 240))
            bubble.blit(ts, (4, ty))
            ty += line_h

        # 小三角（指向宠物）
        pygame.draw.polygon(bubble, (40, 42, 54),
                            [(w // 2 - 4, h), (w // 2, h + 5), (w // 2 + 4, h)])

        surface.blit(bubble, (x, y))
