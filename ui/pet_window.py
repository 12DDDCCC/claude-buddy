"""透明置顶浮窗 — 使用 colorkey + WS_EX_LAYERED 实现真正透明"""
import os
import pygame
import ctypes
import ctypes.wintypes

# Win32 常量
GWL_EXSTYLE = -20
WS_EX_LAYERED = 0x80000
WS_EX_TRANSPARENT = 0x20  # 点击穿透（暂不启用）
HWND_TOPMOST = -1
SWP_NOMOVE = 0x2
SWP_NOSIZE = 0x1
SWP_FRAMECHANGED = 0x20
LWA_COLORKEY = 0x1

user32 = ctypes.windll.user32


class PetWindow:
    def __init__(self, width=120, height=160, x=None, y=None,
                 always_on_top=True):
        self._width = width
        self._height = height
        self._always_on_top = always_on_top
        self._dragging = False
        self._drag_offset = (0, 0)

        pygame.init()
        # 不使用 SRCALPHA，改用普通 surface + colorkey 实现透明
        self._screen = pygame.display.set_mode(
            (width, height), pygame.NOFRAME
        )
        pygame.display.set_caption("Claude Buddy Pet")

        # 设置 colorkey：纯黑 (0,0,0) 像素将变透明
        self._screen.set_colorkey((0, 0, 0))

        if always_on_top:
            self._set_topmost()
        self._make_transparent()

        if x is not None and y is not None:
            self.set_position(x, y)

    @property
    def screen(self):
        return self._screen

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height

    def _make_transparent(self):
        """用 Win32 API 设置分层窗口 + colorkey 透明"""
        try:
            hwnd = pygame.display.get_wm_info()["window"]
            # 添加 WS_EX_LAYERED 样式
            ex_style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
            ex_style |= WS_EX_LAYERED
            user32.SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style)
            # 设置 colorkey 透明：纯黑像素 = 透明
            # SetLayeredWindowAttributes(hwnd, crKey=0, bAlpha=255, dwFlags=LWA_COLORKEY)
            user32.SetLayeredWindowAttributes(
                hwnd, ctypes.wintypes.COLORREF(0), 255, LWA_COLORKEY
            )
        except (AttributeError, KeyError, OSError):
            pass

    def _set_topmost(self):
        """窗口置顶"""
        try:
            hwnd = pygame.display.get_wm_info()["window"]
            user32.SetWindowPos(
                hwnd, HWND_TOPMOST, 0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_FRAMECHANGED
            )
        except (AttributeError, KeyError, OSError):
            pass

    def set_position(self, x, y):
        try:
            hwnd = pygame.display.get_wm_info()["window"]
            user32.SetWindowPos(hwnd, 0, int(x), int(y), 0, 0,
                                SWP_NOSIZE | SWP_FRAMECHANGED)
        except (AttributeError, KeyError, OSError):
            os.environ['SDL_VIDEO_WINDOW_POS'] = f'{x},{y}'

    def get_position(self):
        try:
            hwnd = pygame.display.get_wm_info()["window"]
            rect = ctypes.wintypes.RECT()
            user32.GetWindowRect(hwnd, ctypes.byref(rect))
            return rect.left, rect.top
        except (AttributeError, KeyError, OSError):
            return 0, 0

    def handle_event(self, event):
        """处理拖动事件"""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self._dragging = True
            self._drag_offset = event.pos
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._dragging = False
        elif event.type == pygame.MOUSEMOTION and self._dragging:
            dx = event.pos[0] - self._drag_offset[0]
            dy = event.pos[1] - self._drag_offset[1]
            x, y = self.get_position()
            self.set_position(x + dx, y + dy)

    def clear(self):
        """清屏为黑色（colorkey 使其透明）"""
        self._screen.fill((0, 0, 0))

    def update(self):
        pygame.display.flip()
