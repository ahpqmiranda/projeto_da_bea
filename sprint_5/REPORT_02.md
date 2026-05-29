# REPORT_02 — S5-02 — Crescimento da fábrica: desbloquear estações e expandir área

## Resumo
O jogador gasta `money` num menu de melhorias para fazer a fábrica crescer: aumentar a
capacidade (estações mais rápidas), liberar novos canteiros e expandir a área isométrica.
A fábrica muda visualmente e `factory_level` sobe.

## O que foi feito
- `core/economy.py` — `upgrade_cost(level)` (pura, testada; monotônica), `UPGRADE_BASE_COST = 50`.
- `ui/upgrade_menu.py` — `UpgradeMenu`: painel 8-bit na camada UI, lista as 3 melhorias com
  custo e estado (acessível/cara/MAX); detecta cliques (devolve o índice). Aberto por `U`,
  fechado por `U`/`ESC`.
- `scenes/game_scene.py`:
  - `_upgrade_options()` e `_buy(idx)` (debita `money`, aplica efeito, `factory_level += 1`,
    bloqueia sem saldo com feedback).
  - **(a) Capacidade**: multiplica a `duration` de todas as estações por 0.6 (até 3×).
  - **(b) Canteiros**: ativa um `Plot` da reserva (`locked_plots`).
  - **(c) Área**: aumenta `area_margin` e reconstrói o chão (grade isométrica maior).
  - Menu aberto **pausa o gameplay** (`_paused`), sem travar o controle.
- `ui/hud.py` — linha de `factory_level` ("Fabrica Lv").
- `tests/test_economy.py` — `upgrade_cost` monotônico e protegido para nível < 1.

## Como testar (passo a passo)
1. `uv run chocolate-factory`; vender chocolate para juntar `money`.
2. Apertar `U` → menu de melhorias; comprar:
   - Capacidade → estações processam mais rápido;
   - Novos canteiros → surge um `Plot` extra plantável;
   - Expandir área → o piso isométrico cresce.
3. Sem saldo, a compra é bloqueada ("Saldo insuficiente").
4. `uv run pytest`.

## Critérios de aceitação
[x] `inventory.factory_level` existe e inicia em 1.
[x] O menu abre/fecha pelo HUD (tecla U) sem travar o Player (gameplay pausado).
[x] Com saldo, comprar debita `money` corretamente.
[x] Sem saldo, compra bloqueada com feedback.
[x] "Capacidade" aumenta a capacidade de processamento (durations menores — testado).
[x] "Novos canteiros" disponibiliza Plots adicionais (testado).
[x] "Expandir área" amplia a área (mais tiles — testado).
[x] A fábrica muda visualmente, com depth sorting preservado.
[x] `factory_level` exibido no HUD.
[x] Loop plantar → ... → vender → expandir jogável de ponta a ponta.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S5-03 pole o HUD (money/factory_level) e o estilo do menu; S5-04 balanceia os custos.
