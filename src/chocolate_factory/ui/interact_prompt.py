"""Indicador "aperte E para interagir".  [Sprint 1 / TASK_04]

Elemento de UI desenhado na tela (sem deslocamento de câmera), posicionado
acima do objeto-alvo. Inicia oculto; a cena controla ``visible``.
"""

from __future__ import annotations

import pygame

from .. import settings


class InteractPrompt:
    def __init__(self) -> None:
        self.visible = False
        self.font = pygame.font.SysFont("monospace", 14, bold=True)

    def draw(self, surface: pygame.Surface, screen_pos: tuple[float, float],
             text: str = "E  interagir") -> None:
        """Desenha o prompt centralizado horizontalmente em ``screen_pos``."""
        if not self.visible:
            return
        label = self.font.render(text, True, settings.PALETTE["text"])
        pad = 6
        box = label.get_rect()
        box.inflate_ip(pad * 2, pad * 2)
        box.center = (int(screen_pos[0]), int(screen_pos[1]))
        pygame.draw.rect(surface, settings.PALETTE["panel"], box, border_radius=4)
        pygame.draw.rect(surface, settings.PALETTE["accent"], box, 2, border_radius=4)
        surface.blit(label, label.get_rect(center=box.center))
