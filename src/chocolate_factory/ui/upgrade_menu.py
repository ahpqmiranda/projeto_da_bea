"""Menu de melhorias da fábrica.  [Sprint 5 / TASK_02]

Painel de UI (sem câmera) que lista as melhorias compráveis. É "burro": só desenha
e detecta cliques; a lógica de compra/efeito fica na GameScene. Abrir/fechar é
controlado pela cena (pausa o gameplay enquanto aberto).
"""

from __future__ import annotations

import pygame

from .. import settings


class UpgradeMenu:
    def __init__(self) -> None:
        self.open = False
        self.font_title = pygame.font.SysFont("monospace", 24, bold=True)
        self.font = pygame.font.SysFont("monospace", 18, bold=True)
        self._rects: list[pygame.Rect] = []

    def toggle(self) -> None:
        self.open = not self.open

    def handle_event(self, event: pygame.event.Event) -> int | None:
        """Retorna o índice da melhoria clicada, ou None."""
        if not self.open:
            return None
        if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_u):
            self.open = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, rect in enumerate(self._rects):
                if rect.collidepoint(event.pos):
                    return i
        return None

    def draw(self, surface: pygame.Surface, options: list[dict]) -> None:
        """`options`: lista de {label, cost, affordable, enabled}."""
        if not self.open:
            return
        # fundo escurecido
        veil = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        veil.fill((0, 0, 0, 150))
        surface.blit(veil, (0, 0))

        w, h = 460, 80 + len(options) * 64
        panel = pygame.Rect(0, 0, w, h)
        panel.center = (settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2)
        pygame.draw.rect(surface, settings.PALETTE["panel"], panel, border_radius=8)
        pygame.draw.rect(surface, settings.PALETTE["accent"], panel, 3, border_radius=8)

        title = self.font_title.render("Melhorias da Fabrica", True,
                                       settings.PALETTE["accent"])
        surface.blit(title, title.get_rect(midtop=(panel.centerx, panel.top + 12)))

        self._rects = []
        y = panel.top + 56
        for opt in options:
            btn = pygame.Rect(panel.left + 20, y, w - 40, 52)
            self._rects.append(btn)
            if not opt["enabled"]:
                fill, border = (50, 46, 60), (90, 86, 100)
            elif opt["affordable"]:
                fill, border = (60, 80, 60), settings.PALETTE["accent"]
            else:
                fill, border = (80, 56, 56), (160, 90, 90)
            pygame.draw.rect(surface, fill, btn, border_radius=6)
            pygame.draw.rect(surface, border, btn, 2, border_radius=6)
            label = self.font.render(opt["label"], True, settings.PALETTE["text"])
            surface.blit(label, (btn.left + 12, btn.top + 6))
            cost_txt = "MAX" if not opt["enabled"] else f"${opt['cost']}"
            cost = self.font.render(cost_txt, True, settings.PALETTE["text"])
            surface.blit(cost, cost.get_rect(midright=(btn.right - 12, btn.centery)))
            y += 64

        hint = self.font.render("U/ESC: fechar", True, settings.PALETTE["text"])
        surface.blit(hint, hint.get_rect(midbottom=(panel.centerx, panel.bottom - 10)))
