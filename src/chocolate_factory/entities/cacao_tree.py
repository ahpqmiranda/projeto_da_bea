"""Cacaueiro: crescimento por estágios.  [Sprint 2 / TASK_02 (muda) e TASK_03 (estágios)]

Estágios: "seedling" → "young" → "ripe". O tempo é acumulado com ``dt`` (segundos)
e, ao atingir cada limiar, troca a imagem e avança ``plot.state`` na sequência
"planted" → "growing" → "ripe". Cada árvore tem seu próprio timer (independente).
"""

from __future__ import annotations

import pygame

from .. import settings

# Tempos de estágio (segundos de jogo). Curtos para facilitar o teste; ver REPORT_03.
TEMPO_PARA_JOVEM = 8.0    # planted -> growing
TEMPO_PARA_MADURA = 8.0   # growing -> ripe

_SIZES = {"seedling": (16, 22), "young": (26, 40), "ripe": (34, 54)}


def _make_tree_surface(stage: str) -> pygame.Surface:
    """Placeholder 8-bit do cacaueiro por estágio (tronco + copa + cabaças)."""
    w, h = _SIZES[stage]
    surf = pygame.Surface((w, h), pygame.SRCALPHA)
    trunk = pygame.Rect(w // 2 - 3, h - 14, 6, 14)
    pygame.draw.rect(surf, (98, 64, 38), trunk)
    pygame.draw.rect(surf, settings.PALETTE["outline"], trunk, 1)
    canopy_color = (66, 132, 66) if stage != "seedling" else (120, 180, 96)
    canopy = pygame.Rect(0, 0, w, h - 10)
    pygame.draw.ellipse(surf, canopy_color, canopy)
    pygame.draw.ellipse(surf, settings.PALETTE["outline"], canopy, 2)
    if stage == "ripe":
        for cx, cy in [(w // 4, h // 2), (3 * w // 4, h // 2 - 4), (w // 2, h - 18)]:
            pygame.draw.ellipse(surf, settings.PALETTE["accent"],
                                pygame.Rect(cx - 3, cy - 5, 6, 10))
            pygame.draw.ellipse(surf, settings.PALETTE["outline"],
                                pygame.Rect(cx - 3, cy - 5, 6, 10), 1)
    return surf


class CacaoTree(pygame.sprite.Sprite):
    anchor = "midbottom"  # cresce a partir da base do canteiro

    def __init__(self, plot) -> None:
        super().__init__()
        self.plot = plot
        self.pos = pygame.Vector2(plot.pos)  # base, sobre o canteiro
        self.stage = "seedling"
        self.timer = 0.0
        self.cast_shadow = True
        self.flash = 0.0  # feedback visual breve ao avançar de estágio
        self.image = _make_tree_surface(self.stage)

    @property
    def depth(self) -> float:
        # Empata com o canteiro; a cena desenha a árvore depois (à frente).
        return self.pos.y

    @property
    def WIDTH(self) -> int:  # usado pela sombra na cena
        return _SIZES[self.stage][0]

    def _advance(self, stage: str, plot_state: str) -> None:
        self.stage = stage
        self.image = _make_tree_surface(stage)
        self.plot.state = plot_state
        self.timer = 0.0
        self.flash = 0.6

    def update(self, dt: float) -> None:
        if self.flash > 0:
            self.flash = max(0.0, self.flash - dt)
        if self.plot.state == "ripe":
            return  # madura: aguarda colheita (Sprint 3)
        self.timer += dt
        if self.plot.state == "planted" and self.timer >= TEMPO_PARA_JOVEM:
            self._advance("young", "growing")
        elif self.plot.state == "growing" and self.timer >= TEMPO_PARA_MADURA:
            self._advance("ripe", "ripe")
