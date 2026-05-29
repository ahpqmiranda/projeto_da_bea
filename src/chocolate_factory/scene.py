"""Classe base de cena (equivalente às "Cenas" do antigo projeto GDevelop).

Uma cena recebe eventos, atualiza sua lógica e se desenha. O gerenciador de
cenas (``game.Game``) mantém uma pilha de cenas e delega o frame à do topo.

Sprint 1 (TASK_01) cria as cenas concretas ``MainMenu`` e ``GameScene`` em
``scenes/`` herdando desta classe.
"""

from __future__ import annotations

import pygame


class Scene:
    """Base de todas as cenas. Subclasses sobrescrevem os ganchos abaixo."""

    def __init__(self, game: "object") -> None:
        # ``game`` é o objeto chocolate_factory.game.Game (gerenciador).
        self.game = game

    def handle_event(self, event: pygame.event.Event) -> None:
        """Trata um evento de input (teclado/mouse/janela)."""

    def update(self, dt: float) -> None:
        """Atualiza a lógica da cena. ``dt`` é o tempo do frame em segundos."""

    def draw(self, surface: pygame.Surface) -> None:
        """Desenha a cena na ``surface`` (a tela)."""

    def on_enter(self) -> None:
        """Chamado quando a cena passa a ser a ativa."""

    def on_exit(self) -> None:
        """Chamado quando a cena deixa de ser a ativa."""
