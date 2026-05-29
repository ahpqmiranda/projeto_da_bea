"""Laço principal e gerenciador de cenas (infraestrutura, não-gameplay).

``Game`` inicializa o pygame, abre a janela, mantém uma pilha de cenas e roda
o loop fixo: eventos -> update(dt) -> draw. As mecânicas do jogo vivem nas
cenas/entidades; aqui só está a fundação reutilizável.
"""

from __future__ import annotations

import asyncio

import pygame

from . import settings
from .scene import Scene


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )
        pygame.display.set_caption(settings.GAME_TITLE)
        self.clock = pygame.time.Clock()
        self.running = False
        # Pilha de cenas: a do topo recebe eventos/update/draw.
        self._scenes: list[Scene] = []

    # --- Gerenciamento de cenas ---------------------------------------------
    @property
    def scene(self) -> Scene | None:
        return self._scenes[-1] if self._scenes else None

    def push_scene(self, scene: Scene) -> None:
        if self.scene:
            self.scene.on_exit()
        self._scenes.append(scene)
        scene.on_enter()

    def replace_scene(self, scene: Scene) -> None:
        if self._scenes:
            self._scenes.pop().on_exit()
        self._scenes.append(scene)
        scene.on_enter()

    def pop_scene(self) -> None:
        if self._scenes:
            self._scenes.pop().on_exit()
        if self.scene:
            self.scene.on_enter()

    # --- Loop ----------------------------------------------------------------
    def _step(self) -> None:
        dt = self.clock.tick(settings.FPS) / 1000.0  # segundos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif self.scene:
                self.scene.handle_event(event)
        if self.scene:
            self.scene.update(dt)
            self.scene.draw(self.screen)
        pygame.display.flip()

    def run(self, initial_scene: Scene) -> None:
        """Loop síncrono (desktop)."""
        self.replace_scene(initial_scene)
        self.running = True
        while self.running:
            self._step()
        pygame.quit()

    async def run_async(self, initial_scene: Scene) -> None:
        """Loop assíncrono (necessário para a build web/pygbag)."""
        self.replace_scene(initial_scene)
        self.running = True
        while self.running:
            self._step()
            await asyncio.sleep(0)
        pygame.quit()
