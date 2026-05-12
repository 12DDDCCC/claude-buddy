"""像素风格精灵渲染器：32x32 像素数据 → 2x 缩放 = 64x64 显示"""
import pygame
from buddy.species import Rarity
from render.pixel_data import get_species_data
from render.pixel_data._base import (
    resolve_palette, render_pixels, overlay_pixels,
    EYE_OVERLAYS, HAT_OVERLAYS, HAT_PALETTE, STATE_OVERLAYS,
)

# 缓存已渲染的 surface
_cache = {}


def _cache_key(species, state, frame, rarity, eye_style, hat_style, shiny):
    return (species, state, frame, rarity, eye_style, hat_style, shiny)


class SpriteRenderer:
    """像素风格精灵渲染器。

    渲染管线:
    1. 查找物种像素数据
    2. 解析调色板（稀有度+闪光替换）
    3. 选择基础帧
    4. 创建 32x32 surface，填黑，设 colorkey
    5. 逐像素渲染基础网格
    6. 叠加状态层
    7. 叠加眼睛层
    8. 叠加帽子层
    9. pygame.transform.scale 2x → 64x64
    10. 返回 surface
    """

    def render(self, species, state, frame, rarity=Rarity.COMMON,
               eye_style="normal", hat_style="none", shiny=False):
        key = _cache_key(species, state, frame, rarity, eye_style, hat_style, shiny)
        if key in _cache:
            return _cache[key]

        data = get_species_data(species)
        if data is None:
            # 物种数据加载失败，返回空白 surface
            surf = pygame.Surface((32, 32))
            surf.fill((0, 0, 0))
            surf.set_colorkey((0, 0, 0))
            scaled = pygame.transform.scale(surf, (64, 64))
            _cache[key] = scaled
            return scaled

        palette = resolve_palette(data.PALETTE, rarity, shiny)

        # 选择基础帧
        frames = data.FRAMES.get(state, data.FRAMES.get("idle", []))
        if not frames:
            frames = data.FRAMES.get("idle", [])
        idx = frame % len(frames) if frames else 0
        base_grid = frames[idx] if frames else ["." * 32] * 32

        # 创建 32x32 surface
        surf = pygame.Surface((32, 32))
        surf.fill((0, 0, 0))
        surf.set_colorkey((0, 0, 0))

        # 渲染基础像素
        render_pixels(surf, base_grid, palette)

        # 叠加状态层
        state_overlay = STATE_OVERLAYS.get(state)
        if state_overlay:
            overlay_frames = state_overlay.get(idx % len(state_overlay))
            if overlay_frames:
                overlay_pixels(surf, overlay_frames, palette)

        # 叠加眼睛
        eye = EYE_OVERLAYS.get(eye_style, EYE_OVERLAYS["normal"])
        ex, ey = getattr(data, 'EYE_OFFSET', (13, 14))
        overlay_pixels(surf, eye, palette, ex, ey)

        # 叠加帽子
        hat = HAT_OVERLAYS.get(hat_style)
        if hat is not None:
            hx, hy = getattr(data, 'HAT_OFFSET', (11, 0))
            # 合并帽子调色板
            hat_pal = dict(palette)
            hat_pal.update(HAT_PALETTE)
            overlay_pixels(surf, hat, hat_pal, hx, hy)

        # 2x 缩放
        scaled = pygame.transform.scale(surf, (64, 64))

        _cache[key] = scaled
        return scaled
