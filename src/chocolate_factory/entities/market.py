"""Balcão de venda.  [Sprint 5 / TASK_01]

Onde o jogador vende as barras de `chocolate` por `money` (etapa real: Venda).
Interagível por proximidade; participa do depth sorting na camada "Objects".
"""

from __future__ import annotations

import pygame

from .. import settings
from ..core.interactable import Interactable


def _make_market_surface() -> pygame.Surface:
    w, h = 54, 52
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    # balcão
    counter = pygame.Rect(2, 22, w - 4, h - 24)
    pygame.draw.rect(surf, settings.PALETTE["accent"], counter, border_radius=3)
    pygame.draw.rect(surf, settings.PALETTE["outline"], counter, 2, border_radius=3)
    # toldo
    awning = pygame.Rect(0, 8, w, 16)
    pygame.draw.rect(surf, (180, 64, 60), awning)
    pygame.draw.rect(surf, settings.PALETTE["outline"], awning, 2)
    # cifrão
    pygame.draw.line(surf, settings.PALETTE["outline"], (w // 2, 30), (w // 2, h - 6), 2)
    return surf


class Market(Interactable, pygame.sprite.Sprite):
    WIDTH = 54
    anchor = "midbottom"

    def __init__(self, world_pos) -> None:
        super().__init__()
        self.pos = pygame.Vector2(world_pos)
        self.cast_shadow = True
        self.image = _make_market_surface()

    @property
    def depth(self) -> float:
        return self.pos.y
