"""Ponto de entrada do jogo (desktop).

Rodar com:  uv run chocolate-factory
        ou: uv run python -m chocolate_factory

Para a build web (pygbag), ver main.py.
"""

from __future__ import annotations

from .core.audio import Audio
from .game import Game
from .scenes.main_menu import MainMenu


def main() -> None:
    game = Game()
    game.audio = Audio()
    game.run(MainMenu(game))


if __name__ == "__main__":
    main()
