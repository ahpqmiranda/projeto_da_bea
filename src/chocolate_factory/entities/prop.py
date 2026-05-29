"""Objeto de teste interagível.  [Sprint 1 / TASK_04]

Placeholder usado apenas para validar a câmera e a interação por proximidade.
NÃO é uma estação real (sprints futuras criam Plot/estações/Market). Âncora na
base, igual ao Player, para participar do depth sorting.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..core.interactable import Interactable


class Prop(Interactable, pygame.sprite.Sprite):
    WIDTH = 40
    HEIGHT = 48

    def __init__(self, world_pos: tuple[float, float]) -> None:
        super().__init__()
        self.pos = pygame.Vector2(world_pos)  # base (mundo)
        self.cast_shadow = True
        self.image = self._render()

    @property
    def depth(self) -> float:
        return self.pos.y

    def _render(self) -> pygame.Surface:
        w, h = self.WIDTH, self.HEIGHT
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        crate = pygame.Rect(2, 6, w - 4, h - 8)
        pygame.draw.rect(surf, settings.PALETTE["prop"], crate, border_radius=3)
        pygame.draw.rect(surf, settings.PALETTE["outline"], crate, 2, border_radius=3)
        # ripas decorativas
        pygame.draw.line(surf, settings.PALETTE["outline"],
                         (2, h // 2), (w - 2, h // 2), 2)
        return surf
