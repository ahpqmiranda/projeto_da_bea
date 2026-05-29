"""Sistema de carregar/transportar itens.  [Sprint 4 / TASK_01]

Concentra as regras de pegar (pickup), transportar (follow) e soltar (drop) do
item único da cadeia de processamento. NÃO é uma folha de eventos: é chamado no
update/draw da GameScene. As regras puras (compatibilidade de tipo, item único)
são testáveis sem janela.
"""

from __future__ import annotations

# Tipos válidos para o item transportado (S4-01). "pods" NÃO é carregado assim
# (a perna colheita→quebra usa contagem em Player.pods_carried).
CARRY_TYPES = ("none", "raw_beans", "dried_beans", "roasted_mass", "chocolate")

# Rótulos legíveis e mapeamento tipo → atributo do Inventory creditado ao pegar.
TYPE_LABELS = {
    "raw_beans": "sementes cruas",
    "dried_beans": "sementes secas",
    "roasted_mass": "massa de cacau",
    "chocolate": "chocolate",
}
INVENTORY_ATTR = {
    "raw_beans": "raw_beans",
    "dried_beans": "dried_beans",
    "roasted_mass": "roasted_mass",
    "chocolate": "chocolate",
}


def can_pickup(player_carry: str, station_has_output: bool) -> bool:
    """Só pega se não estiver carregando nada e a estação tiver output (item único)."""
    return player_carry == "none" and station_has_output


def can_deposit(station, player_carry: str) -> bool:
    """Só deposita se carrega algo e a estação aceita esse tipo agora."""
    return player_carry != "none" and station.accepts(player_carry)


def follow(player, carry_item, head_offset: float) -> None:
    """Posiciona o CarryItem sobre a cabeça do Player (ou o oculta)."""
    if player.carrying == "none":
        carry_item.visible = False
        return
    carry_item.visible = True
    carry_item.set_type(player.carrying)
    carry_item.pos.update(player.pos.x, player.pos.y - head_offset)
    carry_item.sort_y = player.pos.y
