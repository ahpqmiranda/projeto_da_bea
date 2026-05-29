"""Testes do inventário e capacidade de carga (core/inventory.py)."""

from chocolate_factory.core.inventory import Inventory


class FakePlayer:
    """Stub leve com a interface usada pelo Inventory (sem pygame)."""

    def __init__(self, pods_carried=0, max_carry=5):
        self.pods_carried = pods_carried
        self.max_carry = max_carry


def test_defaults():
    inv = Inventory()
    assert inv.seeds == 5
    assert inv.pods == 0 and inv.raw_beans == 0
    assert inv.factory_level == 1


def test_add_pods_respects_capacity_and_returns_fit():
    inv = Inventory()
    p = FakePlayer(pods_carried=0, max_carry=5)
    assert inv.add_pods(p, 3) == 3
    assert p.pods_carried == 3 and inv.pods == 3
    # só cabem mais 2 (limite 5)
    assert inv.add_pods(p, 4) == 2
    assert p.pods_carried == 5 and inv.pods == 5
    # cheio: não cabe mais nada
    assert inv.add_pods(p, 1) == 0
    assert p.pods_carried == 5


def test_remove_pods_never_negative():
    inv = Inventory(pods=2)
    p = FakePlayer(pods_carried=2)
    assert inv.remove_pods(p, 5) == 2
    assert p.pods_carried == 0 and inv.pods == 0
    assert inv.remove_pods(p, 1) == 0


def test_add_raw_beans():
    inv = Inventory()
    inv.add_raw_beans(6)
    assert inv.raw_beans == 6
    inv.add_raw_beans(-3)  # negativo é ignorado
    assert inv.raw_beans == 6


def test_is_carry_full():
    inv = Inventory()
    assert inv.is_carry_full(FakePlayer(pods_carried=5, max_carry=5)) is True
    assert inv.is_carry_full(FakePlayer(pods_carried=4, max_carry=5)) is False
