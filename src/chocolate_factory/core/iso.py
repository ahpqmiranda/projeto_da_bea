"""Conversão grid <-> tela isométrica 2:1.  [Sprint 1 / TASK_02]

A projeção usa tiles losango ``TILE_WIDTH``x``TILE_HEIGHT`` (64x32). As funções
são lógica pura (sem pygame/janela) e cobertas por testes em ``tests/``.

Fórmula:
    screen_x = (col - row) * (TILE_WIDTH  // 2)
    screen_y = (col + row) * (TILE_HEIGHT // 2)
"""

from __future__ import annotations

import math

from ..settings import TILE_HEIGHT, TILE_WIDTH

HALF_W = TILE_WIDTH // 2   # 32
HALF_H = TILE_HEIGHT // 2  # 16


def grid_to_screen(col: float, row: float) -> tuple[float, float]:
    """Centro do tile (col,row) em coordenadas de mundo/tela (sem câmera)."""
    return (col - row) * HALF_W, (col + row) * HALF_H


def screen_to_grid(x: float, y: float) -> tuple[float, float]:
    """Inversa de :func:`grid_to_screen`."""
    a = x / HALF_W   # col - row
    b = y / HALF_H   # col + row
    return (a + b) / 2.0, (b - a) / 2.0


def iso_move_vector(grid_dx: float, grid_dy: float) -> tuple[float, float]:
    """Converte uma direção em espaço de grid (dcol,drow) num vetor de tela unitário.

    Permite que o input WASD se alinhe às arestas dos losangos do piso. Retorna
    (0.0, 0.0) quando não há movimento.
    """
    sx = (grid_dx - grid_dy) * HALF_W
    sy = (grid_dx + grid_dy) * HALF_H
    length = math.hypot(sx, sy)
    if length == 0:
        return 0.0, 0.0
    return sx / length, sy / length
