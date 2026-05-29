"""Teste fumaça: o pacote importa e as constantes existem."""

from chocolate_factory import settings


def test_settings_resolution():
    assert settings.SCREEN_WIDTH == 1280
    assert settings.SCREEN_HEIGHT == 720


def test_iso_tile_ratio_2_to_1():
    assert settings.TILE_WIDTH == 2 * settings.TILE_HEIGHT
