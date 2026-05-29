# REPORT_03 — S4-03 — Estação de torra e moagem (timer)

## Resumo
Criada a `StationRoast` reusando `ProcessingStation`: recebe `dried_beans`, processa (torra +
moagem) por um timer e produz `roasted_mass` (massa/líquor de cacau) para ser transportada.

## O que foi feito
- `entities/station.py` — `StationRoast(ProcessingStation)`: `dried_beans` → `roasted_mass`,
  `ROAST_DURATION = 8.0s`, cor própria (laranja/torra). Sem nova lógica: só parâmetros.
- `scenes/game_scene.py` — instanciada e incluída na cadeia; depósito/coleta via o sistema da
  TASK_01; ao pegar, `inventory.roasted_mass++`.
- `tests/test_station.py::test_full_chain_types` cobre input/output de `StationRoast`.

## Como testar (passo a passo)
1. `uv run chocolate-factory`; produzir `dried_beans` (S4-02).
2. Levar à `StationRoast` (laranja) → "E depositar"; barra enche por ~8s.
3. Ao concluir, "E pegar" → carrega `roasted_mass`; `inventory.roasted_mass` sobe.
4. `uv run pytest`.

## Critérios de aceitação
[x] Com `dried_beans` carregado, depositar em `StationRoast` consome o item.
[x] Ao depositar, `busy=True` e muda para "working".
[x] Há feedback de progresso durante o timer.
[x] Ao fim de `ROAST_DURATION`, conclui com output pronto.
[x] Não aceita novo input enquanto ocupada.
[x] O jogador pega o output como CarryItem `roasted_mass`.
[x] `inventory.roasted_mass` reflete a produção.
[x] A estação não trava: aceita novo ciclo.
[x] A cadeia parcial funciona: raw_beans → (Dry) dried_beans → (Roast) roasted_mass.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S4-04 (`StationMold`) recebe `roasted_mass` e fecha a cadeia produzindo `chocolate`.
