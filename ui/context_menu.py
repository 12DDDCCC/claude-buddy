"""右键菜单"""
import pygame
from render.fonts import get_font

MENU_ITEMS = ["查看状态", "喂食", "和我说话", "宠物图鉴", "设置", "重新孵化"]


class ContextMenu:
    def __init__(self):
        self._visible = False
        self._x = 0
        self._y = 0
        self._font = None
        self._item_height = 20
        self._width = 100

    @property
    def visible(self):
        return self._visible

    def show(self, x, y):
        self._visible = True
        self._x = x
        self._y = y

    def hide(self):
        self._visible = False

    def handle_event(self, event) -> str | None:
        if not self._visible:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                self.show(event.pos[0], event.pos[1])
            return None

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            for i, item in enumerate(MENU_ITEMS):
                iy = self._y + i * self._item_height
                if self._x <= mx <= self._x + self._width and iy <= my <= iy + self._item_height:
                    self.hide()
                    return item
            self.hide()
        return None

    def draw(self, surface):
        if not self._visible:
            return

        font = get_font(10)
        h = len(MENU_ITEMS) * self._item_height

        # 菜单背景（colorkey 模式）
        menu = pygame.Surface((self._width, h))
        menu.fill((0, 0, 0))
        menu.set_colorkey((0, 0, 0))
        pygame.draw.rect(menu, (45, 47, 60), (0, 0, self._width, h), border_radius=4)

        for i, item in enumerate(MENU_ITEMS):
            y = i * self._item_height
            ts = font.render(item, True, (210, 210, 220))
            menu.blit(ts, (6, y + 3))

        surface.blit(menu, (self._x, self._y))
