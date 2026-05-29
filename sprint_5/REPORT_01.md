# REPORT_01 — S5-01 — Dinheiro + venda de chocolate no mercado

## Resumo
Fechada a ponta econômica: o jogador leva as barras de `chocolate` ao `Market` e vende por
`money`, com preço calculado por `core/economy.sell_price`. HUD mostra o dinheiro; feedback de
venda na tela.

## O que foi feito
- `core/economy.py` — `sell_price(item, qty)` (pura, testada) + `PRECO_BARRA = 15`.
- `entities/market.py` — `Market(Interactable, Sprite)` (balcão 8-bit com toldo), na camada
  Objects e no depth sorting.
- `scenes/game_scene.py` — `Market` instanciado; alvo "sell" no `_pick_target` quando o Player
  está perto e `inventory.chocolate > 0`; `_try_sell()` credita `money` e zera `chocolate`;
  prompt "E vender"; mensagem "Vendeu! +$X".
- `ui/hud.py` — linha de `money` (`$`) adicionada.
- `tests/test_economy.py` — preço por barra, soma, qty 0/inválida, item não-vendável.

## Como testar (passo a passo)
1. `uv run chocolate-factory`; produzir chocolate (cadeia completa da Sprint 4).
2. Ir ao `Market` → prompt "E vender"; apertar `E`: `chocolate` zera e `money` sobe (qtd × 15).
3. Sem chocolate, o Market não oferece venda.
4. `uv run pytest`.

## Critérios de aceitação
[x] `inventory.money` existe e inicia em 0.
[x] `Market` na camada Objects respeita o depth sorting.
[x] Sem chocolate, não é possível vender.
[x] Com `chocolate > 0`, o prompt aparece e a venda credita `money = sell_price` e zera `chocolate`.
[x] HUD mostra `money` em tempo real.
[x] Feedback visual claro da venda ("+$X").
[x] Loop plantar → ... → moldar → vender jogável de ponta a ponta.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S5-02 gasta `inventory.money` nas melhorias (reusa `core/economy`).
