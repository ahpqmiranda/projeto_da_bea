"""Constantes globais do projeto.

Fonte única de verdade para resolução, grid isométrico, FPS e paleta 8-bit.
Os módulos de jogo importam daqui em vez de espalhar "números mágicos".
"""

# --- Janela / render ---------------------------------------------------------
GAME_TITLE = "Fábrica de Chocolate"
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# --- Grid isométrico 2:1 -----------------------------------------------------
# Tile losango em proporção 2:1 (ver PLANO seção 4). Conversão em core/iso.py.
TILE_WIDTH = 64
TILE_HEIGHT = 32

# Dimensões da grade de teste (Sprint 1).
GRID_COLS = 12
GRID_ROWS = 12

# --- Gameplay (Sprint 1) -----------------------------------------------------
PLAYER_SPEED = 220.0      # px/s em espaço de tela
INTERACT_RADIUS = 90.0    # raio de proximidade para interação

# --- Inventário (Sprint 3) ---------------------------------------------------
PLAYER_MAX_CARRY = 5      # máximo de cabaças carregáveis pelo jogador

# --- Paleta 8-bit (referência limitada) --------------------------------------
# Poucas cores, contornos definidos. Sprints podem estender com moderação.
PALETTE = {
    "bg": (24, 20, 37),          # fundo escuro
    "ground": (94, 64, 41),      # terra/cacau
    "ground_alt": (120, 84, 56),
    "outline": (15, 12, 20),
    "accent": (224, 168, 83),    # dourado/cacau maduro
    "text": (240, 230, 214),
    "shadow": (0, 0, 0),
    "player": (212, 92, 72),     # personagem (placeholder)
    "prop": (96, 150, 196),      # objeto de teste interagível (placeholder)
    "panel": (44, 38, 64),       # painéis/UI
}

# Cor de fundo padrão usada quando uma cena não desenha o chão.
BG_COLOR = PALETTE["bg"]
