"""Cena de boot — verificação do ambiente.

Apenas confirma que o pygame inicializa, a janela abre e o loop roda. NÃO é
gameplay: a Sprint 1 (TASK_01) substitui esta cena pelo ``MainMenu`` real.
Sai com ESC ou fechando a janela.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..scene import Scene


class BootScene(Scene):
    def on_enter(self) -> None:
        self.font_big = pygame.font.SysFont("monospace", 40, bold=True)
        self.font_small = pygame.font.SysFont("monospace", 18)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.running = False

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(settings.BG_COLOR)
        title = self.font_big.render(
            settings.GAME_TITLE, True, settings.PALETTE["accent"]
        )
        sub = self.font_small.render(
            "Ambiente uv + pygame configurado. (ESC para sair)",
            True,
            settings.PALETTE["text"],
        )
        cx = settings.SCREEN_WIDTH // 2
        surface.blit(title, title.get_rect(center=(cx, 320)))
        surface.blit(sub, sub.get_rect(center=(cx, 380)))
