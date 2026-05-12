"""宠物图鉴"""
import pygame
from buddy.species import SPECIES
from render.fonts import get_font


class Collection:
    def __init__(self, width=110, height=160):
        self._width = width
        self._height = height
        self._visible = False
        self._discovered = set()

    @property
    def visible(self):
        return self._visible

    def show(self):
        self._visible = True

    def hide(self):
        self._visible = False

    def discover(self, species: str):
        self._discovered.add(species)

    def is_discovered(self, species: str) -> bool:
        return species in self._discovered

    @property
    def discovered_count(self) -> int:
        return len(self._discovered)

    def draw(self, surface, x=5, y=20):
        if not self._visible:
            return

        font = get_font(9)

        panel = pygame.Surface((self._width, self._height))
        panel.fill((0, 0, 0))
        panel.set_colorkey((0, 0, 0))
        pygame.draw.rect(panel, (35, 37, 50), (0, 0, self._width, self._height), border_radius=5)

        title = font.render(f"图鉴 {self._discovered_count}/{len(SPECIES)}", True, (220, 220, 220))
        panel.blit(title, (6, 4))

        for i, species in enumerate(SPECIES):
            sy = 18 + i * 13
            if sy > self._height - 12:
                break
            if species in self._discovered:
                text = font.render(f"✓ {species}", True, (180, 255, 180))
            else:
                text = font.render("? ???", True, (80, 80, 90))
            panel.blit(text, (6, sy))

        surface.blit(panel, (x, y))
