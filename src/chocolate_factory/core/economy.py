"""Economia: preço de venda e custo de melhorias.  [Sprint 5 / S5-01 e S5-02]

Lógica pura (sem janela), testável em ``tests/``. As constantes são pontos de
balanceamento (ajustadas na S5-04).
"""

from __future__ import annotations

PRECO_BARRA = 15          # money por barra de chocolate vendida (S5-01)
UPGRADE_BASE_COST = 50    # custo-base das melhorias (S5-02)


def sell_price(item: str, qty: int) -> int:
    """Ganho ao vender `qty` unidades de `item`. Só o chocolate tem valor aqui."""
    if item != "chocolate" or qty <= 0:
        return 0
    return qty * PRECO_BARRA


def upgrade_cost(level: int) -> int:
    """Custo da próxima melhoria, dado quantas já foram compradas (`level` >= 1).

    Cresce de forma monotônica para o jogo não ficar trivial.
    """
    level = max(1, level)
    return UPGRADE_BASE_COST * level
