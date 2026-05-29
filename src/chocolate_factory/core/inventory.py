"""Estado/recursos do jogo + capacidade de carga.  [Sprint 2 (seeds) / Sprint 3 (S3-01)]

Sistema de Inventário (S3-01): substitui as antigas "variáveis globais" do GDevelop por
atributos de uma dataclass. A `GameScene` mantém uma instância. Os métodos centralizam a
regra de capacidade de carga (evita duplicar limite em cada estação).

Decisões (S3-01 / atualizado na S4-01):
- A capacidade de carga de cabaças vive no `Player` (`pods_carried`/`max_carry`); os métodos
  recebem o `player` como parâmetro (mais explícito e testável que `add_pods(qtd)`).
  (Na Sprint 4, `Player.carrying` passou a ser o TIPO do item da cadeia de processamento;
  a contagem de cabaças virou `Player.pods_carried`.)
- `pods` e `player.pods_carried` são espelhados (o jogador carrega todas as cabaças colhidas).
- `raw_beans` (sementes cruas) NÃO ocupa a carga de cabaças — só `pods` conta na capacidade.
- Nesta sprint apenas `seeds`, `pods` e `raw_beans` são manipulados; os demais campos só
  são declarados (usados nas Sprints 4-5).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Inventory:
    seeds: int = 5          # sementes para plantar (Sprint 2)
    pods: int = 0           # cabaças colhidas (Sprint 3)
    raw_beans: int = 0      # sementes cruas extraídas (Sprint 3)
    dried_beans: int = 0    # fermentadas/secas (Sprint 4)
    roasted_mass: int = 0   # massa de cacau torrada/moída (Sprint 4)
    chocolate: int = 0      # barras prontas (Sprint 4)
    money: int = 0          # dinheiro (Sprint 5)
    factory_level: int = 1  # nível/expansão da fábrica (Sprint 5)

    # --- Cabaças (respeitam a capacidade de carga do Player) -----------------
    def add_pods(self, player, qty: int) -> int:
        """Adiciona até `qty` cabaças respeitando `max_carry`. Retorna quanto coube."""
        free = player.max_carry - player.pods_carried
        fit = max(0, min(qty, free))
        player.pods_carried += fit
        self.pods += fit
        return fit

    def remove_pods(self, player, qty: int) -> int:
        """Remove até `qty` cabaças (nunca abaixo de 0). Retorna quanto saiu."""
        amount = max(0, min(qty, player.pods_carried, self.pods))
        player.pods_carried -= amount
        self.pods -= amount
        return amount

    def is_carry_full(self, player) -> bool:
        return player.pods_carried >= player.max_carry

    # --- Sementes cruas (não ocupam a carga) ---------------------------------
    def add_raw_beans(self, qty: int) -> None:
        self.raw_beans += max(0, qty)
