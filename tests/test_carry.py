"""Testes das regras de transporte (core/carry.py)."""

from chocolate_factory.core.carry import (
    CARRY_TYPES,
    INVENTORY_ATTR,
    can_deposit,
    can_pickup,
)


class FakeStation:
    def __init__(self, input_type, busy=False, output="none"):
        self.input_type = input_type
        self.busy = busy
        self.output = output

    def accepts(self, carry_type):
        return (carry_type == self.input_type and not self.busy
                and self.output == "none")


def test_can_pickup_only_when_empty_handed_and_output_ready():
    assert can_pickup("none", True) is True
    assert can_pickup("none", False) is False     # nada para pegar
    assert can_pickup("raw_beans", True) is False  # já carregando (item único)


def test_can_deposit_requires_compatible_free_station():
    dry = FakeStation("raw_beans")
    assert can_deposit(dry, "raw_beans") is True
    assert can_deposit(dry, "dried_beans") is False   # tipo incompatível
    assert can_deposit(dry, "none") is False          # não carrega nada
    busy = FakeStation("raw_beans", busy=True)
    assert can_deposit(busy, "raw_beans") is False    # estação ocupada


def test_inventory_attr_covers_chain():
    for t in ("raw_beans", "dried_beans", "roasted_mass", "chocolate"):
        assert t in CARRY_TYPES
        assert t in INVENTORY_ATTR
