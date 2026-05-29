# REPORT_02 — S4-02 — Estação de fermentação e secagem (timer)

## Resumo
Criada a classe-base reutilizável `ProcessingStation` (`core/processing.py`) e a primeira
estação da cadeia, `StationDry`, que recebe `raw_beans`, processa por um timer (fermentação +
secagem) e produz `dried_beans` para ser pego e transportado.

## O que foi feito
- `core/processing.py` — `ProcessingStation(Interactable, Sprite)`: padrão input → timer → output.
  - `input_type`, `output_type`, `duration`; estados idle/working/done.
  - `accepts(carry_type)`, `begin()`, `update(dt)` (timer com `dt`), `has_output()`,
    `take_output()`, `progress`. Imagem placeholder colorida por estado (sem fonte).
- `entities/station.py` — `StationDry(ProcessingStation)`: `raw_beans` → `dried_beans`,
  `DRY_DURATION = 8.0s` (representa fermentação 5-7 dias + secagem, comprimidas).
- `scenes/game_scene.py` — `StationDry` instanciada e incluída na lista de estações; depósito do
  item carregado e coleta do output usam o sistema da TASK_01; ao pegar, `inventory.dried_beans++`;
  barra de progresso desenhada enquanto ocupada.
- `tests/test_station.py` — idle/working/done, `accepts` só com tipo certo, progresso.

## Como testar (passo a passo)
1. `uv run chocolate-factory`; obter `raw_beans` (colher → quebrar → pegar).
2. Levar à `StationDry` (azul) → "E depositar"; a barra enche por ~8s.
3. Ao concluir, "E pegar" → passa a carregar `dried_beans` e `inventory.dried_beans` sobe.
4. Não aceita depósito enquanto ocupada nem tipo diferente de `raw_beans`.
5. `uv run pytest`.

## Critérios de aceitação
[x] Com `raw_beans` carregado, depositar em `StationDry` consome o item (`carrying`="none").
[x] Ao depositar, `busy=True` e há feedback de "working" (cor/borda).
[x] Há feedback de progresso visível (barra) durante o timer.
[x] Ao fim de `DRY_DURATION`, `busy=False` e há sinal de conclusão (output pronto).
[x] Não é possível depositar novo input enquanto ocupada.
[x] O jogador pega o output como CarryItem `dried_beans`.
[x] `inventory.dried_beans` reflete a produção.
[x] A estação não trava: aceita novo ciclo após o output ser coletado.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S4-03 e S4-04 reusam `ProcessingStation` mudando apenas input/output/duração.
