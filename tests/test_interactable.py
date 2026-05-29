"""Testes do sistema de interação por proximidade (core/interactable.py)."""

import math

from chocolate_factory.core.interactable import distance, in_range


def test_distance():
    assert distance((0, 0), (3, 4)) == 5.0
    assert math.isclose(distance((1, 1), (1, 1)), 0.0)


def test_in_range_boundaries():
    assert in_range((0, 0), (0, 50), 100) is True
    assert in_range((0, 0), (0, 150), 100) is False
    # exatamente no raio conta como dentro
    assert in_range((0, 0), (0, 100), 100) is True
