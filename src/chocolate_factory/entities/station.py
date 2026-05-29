"""Estações de processamento concretas.

Todas herdam de ``core/processing.ProcessingStation`` (input → timer → output):

- StationBreak  — Quebra/extração:        pods   → raw_beans     [Sprint 3 / S3-03]
- StationDry    — Fermentação + Secagem:  raw_beans  → dried_beans   [Sprint 4 / S4-02]
- StationRoast  — Torra + Moagem:         dried_beans → roasted_mass [Sprint 4 / S4-03]
- StationMold   — Conchagem+Temperagem+Moldagem: roasted_mass → chocolate [Sprint 4 / S4-04]

Na Sprint 4 a `StationBreak` foi integrada ao sistema de transporte (core/carry):
em vez de creditar `raw_beans` direto no inventário, ela expõe um `output` "raw_beans"
que o jogador **pega** como `CarryItem` e leva à próxima estação. O depósito de cabaças
é por contagem (1 cabaça por ciclo); as demais estações recebem o item carregado (string).
"""

from __future__ import annotations

from .. import settings
from ..core.processing import ProcessingStation

# Durações de processamento (segundos de jogo). Ajustáveis no balanceamento (Sprint 5).
BREAK_DURATION = 2.0
DRY_DURATION = 8.0
ROAST_DURATION = 8.0
MOLD_DURATION = 10.0


class StationBreak(ProcessingStation):
    """Quebra a cabaça e extrai as sementes cruas (1 cabaça → 1 raw_beans por ciclo)."""

    def __init__(self, world_pos) -> None:
        super().__init__(world_pos, input_type="pods", output_type="raw_beans",
                         duration=BREAK_DURATION, color=settings.PALETTE["panel"],
                         tag="QB")


class StationDry(ProcessingStation):
    """Fermentação + secagem das sementes cruas."""

    def __init__(self, world_pos) -> None:
        super().__init__(world_pos, input_type="raw_beans", output_type="dried_beans",
                         duration=DRY_DURATION, color=(86, 122, 170), tag="FS")


class StationRoast(ProcessingStation):
    """Torra + moagem das sementes secas → massa de cacau."""

    def __init__(self, world_pos) -> None:
        super().__init__(world_pos, input_type="dried_beans", output_type="roasted_mass",
                         duration=ROAST_DURATION, color=(176, 96, 60), tag="TM")


class StationMold(ProcessingStation):
    """Conchagem + temperagem + moldagem → barra de chocolate."""

    def __init__(self, world_pos) -> None:
        super().__init__(world_pos, input_type="roasted_mass", output_type="chocolate",
                         duration=MOLD_DURATION, color=(92, 60, 44), tag="CM")
