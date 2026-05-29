# REPORT_01 — S4-01 — Sistema de carregar/transportar itens entre estações

## Resumo
Implementado o transporte ativo: o `CarryItem` flutua sobre o Player e `Player.carrying`
(string) guarda o tipo do item único transportado. A lógica de pegar/transportar/soltar fica
em `core/carry.py`. A `StationBreak` foi integrada ao sistema (entrega `raw_beans` para ser pego).

## O que foi feito
- `entities/carry_item.py` — `CarryItem`: superfície por tipo ("raw_beans"/"dried_beans"/
  "roasted_mass"/"chocolate"); `visible` controla a exibição; `depth` usa o y dos pés do Player.
- `core/carry.py` — regras puras `can_pickup` (item único) e `can_deposit` (tipo compatível +
  estação livre), `follow()` (posiciona o CarryItem sobre a cabeça), mapas `TYPE_LABELS` e
  `INVENTORY_ATTR`.
- `entities/player.py` — **transição documentada**: a contagem de cabaças virou
  `self.pods_carried`; `self.carrying` agora é a string do item da cadeia (default "none").
- `core/inventory.py` — `add_pods`/`remove_pods`/`is_carry_full` passaram a usar `pods_carried`
  (mudança mínima para acomodar a transição prevista na Sprint 3).
- `entities/station.py` — `StationBreak` refatorada para `ProcessingStation` (mínimo necessário):
  em vez de creditar `raw_beans` direto, expõe `output="raw_beans"` para ser pego como CarryItem.
- `scenes/game_scene.py` — `carry.follow` no update; pickup/deposit via `_pick_target`/dispatch;
  CarryItem entra no depth sorting; HUD mostra "Levando: …".
- Testes: `tests/test_carry.py` (pickup/deposit/único) e `tests/test_inventory.py` atualizado
  para `pods_carried`.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → colher cabaça(s) e quebrar na estação de quebra.
2. Com o output pronto, aproximar → prompt "E pegar"; apertar `E`: o CarryItem aparece sobre o
   Player e segue ao andar (respeitando profundidade).
3. Tentar pegar um 2º item enquanto carrega: não é permitido.
4. Levar a uma estação compatível livre → prompt "E depositar"; depositar zera `carrying`.
5. `uv run pytest`.

## Critérios de aceitação
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.
[x] Ao concluir a StationBreak, o jogador pega o output: CarryItem aparece sobre o Player.
[x] A superfície do CarryItem corresponde ao tipo carregado (raw_beans).
[x] O CarryItem segue o Player ao andar, respeitando a profundidade.
[x] Com `carrying != "none"`, não é possível pegar um segundo item.
[x] Ao chegar numa estação compatível e livre, deposita e `carrying` volta a "none".
[x] O CarryItem fica oculto quando `carrying == "none"`.
[x] O InteractPrompt indica "pegar" vs "depositar".
[x] O loop da Sprint 3 (plantar → colher → quebrar) continua funcionando.
[x] Lógica de transporte concentrada em `core/carry.py`.

## Impacto na próxima sprint/task
- S4-02/03/04 reusam o transporte para receber `raw_beans`/`dried_beans`/`roasted_mass`.
