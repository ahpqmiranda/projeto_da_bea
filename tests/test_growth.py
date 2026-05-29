"""Testes do crescimento por estágios (entities/cacao_tree.py + entities/plot.py).

Lógica de transição por dt, sem janela (cria Surfaces, que não exigem display).
"""

from chocolate_factory.entities.cacao_tree import (
    TEMPO_PARA_JOVEM,
    TEMPO_PARA_MADURA,
    CacaoTree,
)
from chocolate_factory.entities.plot import Plot


def _plant() -> tuple[Plot, CacaoTree]:
    plot = Plot((0, 0))
    plot.state = "planted"
    tree = CacaoTree(plot)
    plot.tree = tree
    return plot, tree


def test_stages_advance_with_time():
    plot, tree = _plant()
    assert tree.stage == "seedling" and plot.state == "planted"

    # ainda não atingiu o limiar
    tree.update(TEMPO_PARA_JOVEM - 0.1)
    assert tree.stage == "seedling" and plot.state == "planted"

    # passa para jovem/growing
    tree.update(0.2)
    assert tree.stage == "young" and plot.state == "growing"

    # passa para madura/ripe
    tree.update(TEMPO_PARA_MADURA + 0.1)
    assert tree.stage == "ripe" and plot.state == "ripe"


def test_ripe_does_not_regress():
    plot, tree = _plant()
    tree.update(TEMPO_PARA_JOVEM + TEMPO_PARA_MADURA + 1)  # força além
    tree.update(TEMPO_PARA_JOVEM)
    # estágios avançam um por vez; depois de madura, permanece madura
    while plot.state != "ripe":
        tree.update(TEMPO_PARA_JOVEM)
    before = tree.stage
    tree.update(100.0)
    assert tree.stage == before == "ripe" and plot.state == "ripe"


def test_independent_timers():
    p1, t1 = _plant()
    p2, t2 = _plant()
    t1.update(TEMPO_PARA_JOVEM + 0.1)   # só a árvore 1 cresce
    assert p1.state == "growing"
    assert p2.state == "planted"


def test_plot_image_syncs_on_state_change():
    plot = Plot((0, 0))
    img_empty = plot.image
    plot.state = "ripe"
    plot.update(0.016)
    assert plot.image is not img_empty  # imagem trocou ao mudar o estado
