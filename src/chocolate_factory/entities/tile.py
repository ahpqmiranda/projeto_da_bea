"""Tile isométrico do chão.  [Sprint 1 / TASK_02]

Losango 2:1 (64x32) desenhado com ``pygame.draw`` (placeholder 8-bit). ``pos`` é
o centro do losango em coordenadas de mundo (ver core/iso.py).
"""

from __future__ import annotations

import pygame

from .. import settings


def make_tile_surface(alt: bool = False) -> pygame.Surface:
    """Cria a superfície losango do tile (com alternância de cor para leitura)."""
    w, h = settings.TILE_WIDTH, settings.TILE_HEIGHT
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    color = settings.PALETTE["ground_alt"] if alt else settings.PALETTE["ground"]
    points = [(w // 2, 0), (w, h // 2), (w // 2, h), (0, h // 2)]
    pygame.draw.polygon(surf, color, points)
    pygame.draw.polygon(surf, settings.PALETTE["outline"], points, 1)
    return surf


class Tile(pygame.sprite.Sprite):
    def __init__(self, col: int, row: int, world_pos: tuple[float, float]) -> None:
        super().__init__()
        self.col = col
        self.row = row
        self.pos = pygame.Vector2(world_pos)  # centro do losango (mundo)
        self.image = make_tile_surface(alt=(col + row) % 2 == 0)

    @property
    def depth(self) -> float:
        return self.pos.y
