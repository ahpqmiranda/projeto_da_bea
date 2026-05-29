"""Testes da economia (core/economy.py) — lógica pura."""

from chocolate_factory.core.economy import (
    PRECO_BARRA,
    sell_price,
    upgrade_cost,
)


def test_sell_price_chocolate():
    assert sell_price("chocolate", 1) == PRECO_BARRA
    assert sell_price("chocolate", 3) == 3 * PRECO_BARRA


def test_sell_price_zero_and_invalid():
    assert sell_price("chocolate", 0) == 0
    assert sell_price("chocolate", -2) == 0
    assert sell_price("raw_beans", 5) == 0  # só chocolate vende


def test_upgrade_cost_monotonic():
    assert upgrade_cost(1) > 0
    assert upgrade_cost(2) > upgrade_cost(1)
    assert upgrade_cost(3) > upgrade_cost(2)
    assert upgrade_cost(0) == upgrade_cost(1)  # protege nível < 1
