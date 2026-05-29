"""Fábrica de Chocolate — jogo educativo isométrico 8-bit em pygame.

Pacote raiz do jogo. A estrutura segue as convenções do CLAUDE.md:

- ``settings``  — constantes globais (resolução, grid isométrico, paleta, FPS).
- ``game``      — laço principal e gerenciador de cenas (infraestrutura).
- ``scenes/``   — cenas do jogo (MainMenu, GameScene). [Sprint 1+]
- ``core/``     — sistemas reutilizáveis (iso, depth sort, interação,
                  carregar, processamento, inventário, economia). [Sprint 1+]
- ``entities/`` — objetos de jogo (Player, Plot, CacaoTree, estações...). [Sprint 1+]
- ``ui/``       — HUD, menus e tutorial. [Sprint 2+]
"""

__version__ = "0.1.0"
