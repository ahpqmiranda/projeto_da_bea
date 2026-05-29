"""Item carregado pelo jogador.  [Sprint 4 / TASK_01]

Sprite que flutua sobre a cabeça do Player e muda de aparência conforme o tipo
transportado ("raw_beans"/"dried_beans"/"roasted_mass"/"chocolate"). Fica oculto
quando o Player não carrega nada. A posição/visibilidade é controlada por core/carry.
"""

from __future__ import annotations

import pygame

from .. import settings

_COLORS = {
    "raw_beans": (120, 86, 56),
    "dried_beans": (150, 110, 70),
    "roasted_mass": (60, 40, 30),
    "chocolate": (90, 56, 38),
}


def _make_carry_surface(item_type: str) -> pygame.Surface:
    surf = pygame.Surface((20, 18), pygame.SRCALPHA)
    color = _COLORS.get(item_type, (180, 180, 180))
    if item_type == "chocolate":
        # barra com divisões
        rect = pygame.Rect(1, 3, 18, 12)
        pygame.draw.rect(surf, color, rect, border_radius=2)
        pygame.draw.rect(surf, settings.PALETTE["outline"], rect, 1, border_radius=2)
        pygame.draw.line(surf, settings.PALETTE["outline"], (7, 3), (7, 14), 1)
        pygame.draw.line(surf, settings.PALETTE["outline"], (13, 3), (13, 14), 1)
    else:
        # saco/pilha de sementes
        pygame.draw.ellipse(surf, color, pygame.Rect(2, 2, 16, 14))
        pygame.draw.ellipse(surf, settings.PALETTE["outline"], pygame.Rect(2, 2, 16, 14), 1)
    return surf


class CarryItem(pygame.sprite.Sprite):
    anchor = "midbottom"

    def __init__(self) -> None:
        super().__init__()
        self.visible = False
        self.type = "none"
        self.pos = pygame.Vector2(0, 0)  # ponto de âncora (acima da cabeça)
        self.sort_y = 0.0                # y dos pés do Player (para depth sort)
        self.image = pygame.Surface((1, 1), pygame.SRCALPHA)

    @property
    def depth(self) -> float:
        return self.sort_y

    def set_type(self, item_type: str) -> None:
        if item_type != self.type:
            self.type = item_type
            self.image = _make_carry_surface(item_type)
