"""Testes da conversão isométrica (core/iso.py) — lógica pura, sem janela."""

import math

from chocolate_factory.core.iso import grid_to_screen, iso_move_vector, screen_to_grid
from chocolate_factory.settings import TILE_HEIGHT, TILE_WIDTH


def test_grid_to_screen_known_points():
    assert grid_to_screen(0, 0) == (0, 0)
    assert grid_to_screen(1, 0) == (TILE_WIDTH // 2, TILE_HEIGHT // 2)
    assert grid_to_screen(0, 1) == (-TILE_WIDTH // 2, TILE_HEIGHT // 2)
    # mesma linha+coluna -> direto para baixo, sem deslocamento horizontal
    assert grid_to_screen(1, 1) == (0, TILE_HEIGHT)


def test_round_trip():
    for col, row in [(0, 0), (3, 5), (11, 0), (7, 9), (2, 8)]:
        x, y = grid_to_screen(col, row)
        bc, br = screen_to_grid(x, y)
        assert math.isclose(bc, col, abs_tol=1e-9)
        assert math.isclose(br, row, abs_tol=1e-9)


def test_iso_move_vector_unit_and_zero():
    assert iso_move_vector(0, 0) == (0.0, 0.0)
    for gdx, gdy in [(1, 1), (-1, 1), (1, -1), (-1, -1), (0, 2), (2, 0)]:
        vx, vy = iso_move_vector(gdx, gdy)
        assert math.isclose(math.hypot(vx, vy), 1.0, abs_tol=1e-9)
    # mover em (1,1) no grid = reto para baixo na tela
    vx, vy = iso_move_vector(1, 1)
    assert math.isclose(vx, 0.0, abs_tol=1e-9)
    assert vy > 0
