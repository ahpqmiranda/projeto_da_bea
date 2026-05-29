"""Entrypoint assíncrono para a build web (pygbag).  [Sprint 5 / TASK_04]

pygbag procura por um ``main.py`` e executa-o num loop asyncio (WebAssembly).
Para desktop, continue usando ``uv run chocolate-factory`` (ver __main__.py).

Build web:  uvx pygbag src/chocolate_factory   →   abre build/web/index.html
"""

from __future__ import annotations

import asyncio

from .core.audio import Audio
from .game import Game
from .scenes.main_menu import MainMenu


async def main() -> None:
    game = Game()
    game.audio = Audio()
    await game.run_async(MainMenu(game))


if __name__ == "__main__":
    asyncio.run(main())
