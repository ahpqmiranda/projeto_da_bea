"""HUD — contadores de recursos.  [Sprint 2-4; expandido por sprint]

Desenhado na camada UI (sem deslocamento de câmera). Apenas LÊ o `Inventory` e o `Player`.
Mostra a cadeia completa de recursos, a capacidade de carga e o item transportado.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..core.carry import TYPE_LABELS

# (rótulo, atributo do Inventory, cor do ícone)
_ROWS = [
    ("Sementes", "seeds", (224, 168, 83)),
    ("Cabacas", "pods", (196, 132, 64)),
    ("Cruas", "raw_beans", (120, 86, 56)),
    ("Secas", "dried_beans", (150, 110, 70)),
    ("Massa", "roasted_mass", (60, 40, 30)),
    ("Choco", "chocolate", (90, 56, 38)),
    ("$", "money", (96, 200, 96)),
    ("Fabrica Lv", "factory_level", (180, 180, 220)),
]


class Hud:
    def __init__(self) -> None:
        self.font = pygame.font.SysFont("monospace", 18, bold=True)

    def _disc(self, color, size=12):
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.ellipse(surf, color, surf.get_rect())
        pygame.draw.ellipse(surf, settings.PALETTE["outline"], surf.get_rect(), 1)
        return surf

    def draw(self, surface: pygame.Surface, inventory, player) -> None:
        text = settings.PALETTE["text"]
        y = 12
        for label, attr, color in _ROWS:
            surface.blit(self._disc(color), (16, y + 4))
            surface.blit(self.font.render(f"{label}: {getattr(inventory, attr)}",
                                          True, text), (34, y))
            y += 22

        # Capacidade de carga de cabaças (perna colheita→quebra).
        full = player.pods_carried >= player.max_carry
        carry_color = (220, 90, 80) if full else text
        suffix = "  CHEIO" if full else ""
        surface.blit(self.font.render(
            f"Carga: {player.pods_carried}/{player.max_carry}{suffix}",
            True, carry_color), (16, y))
        y += 22

        # Item transportado na cadeia (string).
        if player.carrying != "none":
            label = TYPE_LABELS.get(player.carrying, player.carrying)
            surface.blit(self.font.render(f"Levando: {label}", True,
                                          settings.PALETTE["accent"]), (16, y))
