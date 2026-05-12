"""Species pixel data lookup — lazy, fail-safe imports."""

import logging
from typing import Any

_log = logging.getLogger(__name__)

# 每个物种模块应导出: PALETTE, EYE_OFFSET, HAT_OFFSET, FRAMES
_SPECIES_MODULES = [
    'duck', 'goose', 'cat', 'dragon', 'octopus', 'owl',
    'penguin', 'turtle', 'snail', 'axolotl', 'capybara',
    'rabbit', 'ghost', 'blob', 'chonk', 'cactus', 'robot',
    'mushroom',
]

_registry: dict[str, Any] = {}


def _load_species(name: str) -> Any:
    """导入物种模块，失败时回退到 blob。"""
    if name in _registry:
        return _registry[name]
    try:
        import importlib
        mod = importlib.import_module(f'render.pixel_data.{name}')
        _registry[name] = mod
        return mod
    except Exception as e:
        _log.warning('Failed to load species %r: %s; falling back to blob', name, e)
        # 尝试加载 blob 作为回退
        if name != 'blob':
            try:
                import importlib
                mod = importlib.import_module('render.pixel_data.blob')
                _registry[name] = mod
                return mod
            except Exception:
                pass
        # 如果连 blob 都加载不了，返回 None
        _registry[name] = None
        return None


def get_species_data(species_name: str) -> Any:
    """获取物种像素数据模块。"""
    return _load_species(species_name)


def get_palette(species_name: str):
    """获取物种调色板。"""
    mod = _load_species(species_name)
    return mod.PALETTE if mod else {}


def get_frames(species_name: str):
    """获取物种帧数据。"""
    mod = _load_species(species_name)
    return mod.FRAMES if mod else {}


def get_eye_offset(species_name: str):
    """获取物种眼睛偏移。"""
    mod = _load_species(species_name)
    return mod.EYE_OFFSET if mod else (12, 12)


def get_hat_offset(species_name: str):
    """获取物种帽子偏移。"""
    mod = _load_species(species_name)
    return mod.HAT_OFFSET if mod else (10, 0)
