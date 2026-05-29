# REPORT_01 — S3-01 — Sistema de inventário/recursos + capacidade de carga

## Resumo
Consolidado o módulo `core/inventory.py` com a dataclass `Inventory` (todos os recursos do
jogo declarados) e os métodos de capacidade de carga, mais os atributos `carrying`/`max_carry`
no `Player`. Lógica pura coberta por testes.

## O que foi feito
- `core/inventory.py` — `@dataclass Inventory` com campos: `seeds=5`, `pods=0`, `raw_beans=0`,
  `dried_beans=0`, `roasted_mass=0`, `chocolate=0`, `money=0`, `factory_level=1`
  (nesta sprint só seeds/pods/raw_beans são manipulados; os demais ficam declarados).
  Métodos:
  - `add_pods(player, qty) -> int` — adiciona respeitando `max_carry`; **retorna quanto coube**.
  - `remove_pods(player, qty) -> int` — nunca fica negativo.
  - `add_raw_beans(qty)` — soma sementes cruas (ignora negativo).
  - `is_carry_full(player) -> bool`.
- `entities/player.py` — `self.carrying = 0` e `self.max_carry = settings.PLAYER_MAX_CARRY` (=5).
- `settings.py` — `PLAYER_MAX_CARRY = 5`.
- `scenes/game_scene.py` — instancia `Inventory` na cena.
- `tests/test_inventory.py` — capacidade, retorno do que coube, não-negatividade, raw_beans, full.

## Decisões (documentadas)
- A capacidade de carga vive no `Player`; os métodos recebem `player` como parâmetro
  (`add_pods(player, qty)`) — mais explícito e testável que `add_pods(qtd)`.
- `pods` e `player.carrying` são espelhados; `raw_beans` NÃO ocupa a carga.
- `max_carry = 5` (valor inicial; ajustável no balanceamento da Sprint 5).

## Como testar (passo a passo)
1. `uv run pytest` → testes de inventário passam.
2. `uv run chocolate-factory` → o jogo abre sem traceback (o HUD desses valores é a S3-04).

## Critérios de aceitação
[x] A dataclass `Inventory` existe com `pods` e `raw_beans` (iniciando em 0).
[x] O `Player` possui `self.carrying` (=0) e `self.max_carry` (=5).
[x] `core/inventory.py` é importado/instanciado na GameScene.
[x] `add_pods` aumenta pods e carrying sem ultrapassar `max_carry` e retorna quanto coube.
[x] `remove_pods` diminui e nunca fica negativo.
[x] `add_raw_beans` incrementa corretamente.
[x] `is_carry_full()` retorna True no limite.
[x] `uv run chocolate-factory` roda sem traceback.
[x] `uv run pytest` passa (testes de inventário incluídos).
[x] Sem código de debug temporário.

## Impacto na próxima sprint/task
- S3-02 usa `add_pods`/`is_carry_full`; S3-03 usa `remove_pods`/`add_raw_beans`; S3-04 lê os atributos.
- Sprint 4: `Player.carrying` passará a representar o TIPO de item transportado (string).
