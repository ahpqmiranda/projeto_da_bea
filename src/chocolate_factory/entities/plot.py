"""Canteiro de plantio.  [Sprint 2 / TASK_01]

Estados (``self.state``): "empty" → "planted" → "growing" → "ripe". A imagem do
canteiro reflete o estado e só é refeita quando ele muda. Interagível por
proximidade (core/interactable). A `CacaoTree` plantada fica em ``self.tree``.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..core.interactable import Interactable

_STATE_COLORS = {
    "empty": (104, 72, 46),
    "planted": (88, 60, 38),
    "growing": (96, 66, 42),
    "ripe": (82, 56, 36),
}


def _make_plot_surface(state: str) -> pygame.Surface:
    """Desenha o canteiro como um losango de terra com marcas por estado."""
    w, h = settings.TILE_WIDTH, settings.TILE_HEIGHT
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    pts = [(w // 2, 2), (w - 2, h // 2), (w // 2, h - 2), (2, h // 2)]
    pygame.draw.polygon(surf, _STATE_COLORS.get(state, _STATE_COLORS["empty"]), pts)
    pygame.draw.polygon(surf, settings.PALETTE["outline"], pts, 2)
    cx, cy = w // 2, h // 2
    if state == "empty":
        # sulcos de terra preparada
        for off in (-8, 0, 8):
            pygame.draw.line(surf, settings.PALETTE["outline"],
                             (cx + off - 6, cy), (cx + off + 6, cy), 1)
    elif state == "planted":
        pygame.draw.circle(surf, settings.PALETTE["outline"], (cx, cy), 4)
    elif state == "growing":
        pygame.draw.circle(surf, (120, 170, 90), (cx, cy), 4)
    elif state == "ripe":
        pygame.draw.polygon(surf, settings.PALETTE["accent"], pts, 2)
    return surf


class Plot(Interactable, pygame.sprite.Sprite):
    WIDTH = settings.TILE_WIDTH
    anchor = "center"  # canteiro fica centrado no tile

    def __init__(self, world_pos: tuple[float, float]) -> None:
        super().__init__()
        self.pos = pygame.Vector2(world_pos)  # centro do tile (mundo)
        self.state = "empty"
        self.tree = None
        self.cast_shadow = False
        self._rendered_state: str | None = None
        self.image = pygame.Surface((1, 1), pygame.SRCALPHA)
        self._sync_image()

    @property
    def depth(self) -> float:
        return self.pos.y

    def _sync_image(self) -> None:
        self.image = _make_plot_surface(self.state)
        self._rendered_state = self.state

    def update(self, dt: float) -> None:
        # Sincroniza a imagem só quando o estado muda (TASK_01).
        if self.state != self._rendered_state:
            self._sync_image()
