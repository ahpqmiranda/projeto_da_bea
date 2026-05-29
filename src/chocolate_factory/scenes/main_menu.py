"""Cena de menu inicial.  [Sprint 1 / TASK_01; finalizada na Sprint 5 / TASK_03]

Título + botões "Jogar", "Instruções" (abre o tutorial educativo) e "Créditos".
Navegação por mouse e teclado. Substitui a antiga BootScene como cena inicial.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..scene import Scene
from ..ui.tutorial import Tutorial

_BUTTONS = ["Jogar", "Instrucoes", "Creditos"]
_CREDITS = [
    "Fabrica de Chocolate",
    "",
    "Projeto educativo de faculdade",
    "Simulacao isometrica 8-bit em Python + pygame",
    "",
    "Do cacau a barra: plantio -> ... -> venda",
    "",
    "ESC / clique: voltar",
]


class MainMenu(Scene):
    def on_enter(self) -> None:
        self.font_title = pygame.font.SysFont("monospace", 52, bold=True)
        self.font_btn = pygame.font.SysFont("monospace", 26, bold=True)
        self.font_hint = pygame.font.SysFont("monospace", 16)
        cx = settings.SCREEN_WIDTH // 2
        self.buttons: list[tuple[str, pygame.Rect]] = []
        for i, label in enumerate(_BUTTONS):
            rect = pygame.Rect(0, 0, 280, 56)
            rect.center = (cx, 360 + i * 72)
            self.buttons.append((label, rect))
        self.mode = "menu"          # "menu" | "credits"
        self.tutorial: Tutorial | None = None
        self.audio = getattr(self.game, "audio", None)
        if self.audio:
            self.audio.play_music()

    # --- ações ---------------------------------------------------------------
    def _activate(self, label: str) -> None:
        if self.audio:
            self.audio.play("click")
        if label == "Jogar":
            from .game_scene import GameScene  # import tardio: evita ciclo
            self.game.replace_scene(GameScene(self.game))
        elif label == "Instrucoes":
            self.tutorial = Tutorial()
        elif label == "Creditos":
            self.mode = "credits"

    # --- input ---------------------------------------------------------------
    def handle_event(self, event: pygame.event.Event) -> None:
        if self.tutorial is not None:
            self.tutorial.handle_event(event)
            if self.tutorial.done:
                self.tutorial = None
            return
        if self.mode == "credits":
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) or \
               (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1):
                self.mode = "menu"
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.game.running = False
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._activate("Jogar")
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for label, rect in self.buttons:
                if rect.collidepoint(event.pos):
                    self._activate(label)

    # --- draw ----------------------------------------------------------------
    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(settings.PALETTE["bg"])
        cx = settings.SCREEN_WIDTH // 2

        if self.mode == "credits":
            y = 200
            for line in _CREDITS:
                img = self.font_hint.render(line, True, settings.PALETTE["text"])
                surface.blit(img, img.get_rect(center=(cx, y)))
                y += 36
            return

        title = self.font_title.render(settings.GAME_TITLE, True,
                                       settings.PALETTE["accent"])
        surface.blit(title, title.get_rect(center=(cx, 200)))

        mouse = pygame.mouse.get_pos()
        for label, rect in self.buttons:
            hover = rect.collidepoint(mouse)
            border = settings.PALETTE["text"] if hover else settings.PALETTE["accent"]
            pygame.draw.rect(surface, settings.PALETTE["panel"], rect, border_radius=8)
            pygame.draw.rect(surface, border, rect, 3, border_radius=8)
            img = self.font_btn.render(label, True, settings.PALETTE["text"])
            surface.blit(img, img.get_rect(center=rect.center))

        hint = self.font_hint.render("Enter: jogar   ESC: sair", True,
                                     settings.PALETTE["text"])
        surface.blit(hint, hint.get_rect(center=(cx, 620)))

        if self.tutorial is not None:
            self.tutorial.draw(surface)
