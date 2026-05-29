# REPORT_03 — S3-03 — Estação de quebra: extração de sementes e polpa

## Resumo
Criada a `StationBreak`: ao interagir levando cabaças, deposita a carga, processa por um timer
e converte em `raw_beans` (sementes cruas) à taxa definida. Não inicia sem cabaças nem aceita
nova quebra enquanto ocupada.

## O que foi feito
- `entities/station.py` — `StationBreak(Interactable, pygame.sprite.Sprite)`:
  - Atributos `self.busy` (bool), `self.timer` (float, acumulado com `dt`), `self.input_pods`.
  - `start(pods)` inicia (busy=True, imagem "working"); `update(dt)` avança o timer e, ao
    concluir, retorna as sementes geradas e volta a ociosa; `progress` (0..1) para a barra.
  - Imagens 8-bit idle/working (placeholder); na camada Objects (depth sorting); sombra.
- Constantes documentadas: **BREAK_DURATION = 2.0s**, **BEANS_PER_POD = 3** (1 cabaça → 3 sementes).
- `scenes/game_scene.py`:
  - `_try_break()`: se ocupada → "Processando..."; sem cabaças → "Sem cabacas"; senão
    `remove_pods(player, carrying)` (deposita, carga → 0) e `station.start(pods)`.
  - `update`: `beans = station.update(dt)`; ao concluir, `add_raw_beans(beans)` e feedback.
  - Barra de progresso desenhada sobre a estação enquanto ocupada.
- `tests/test_station.py` — conversão após a duração, ociosa não faz nada, fração de progresso.

## Decisão (documentada)
- As cabaças são **depositadas ao iniciar** (carga zera nesse momento) e as `raw_beans` são
  creditadas ao concluir — torna o resultado determinístico e independe do que o jogador faça
  durante o processamento.

## Como testar (passo a passo)
1. `uv run chocolate-factory`; colher cabaças (S3-02) e ir até a estação.
2. Prompt "E quebrar"; apertar `E`: a carga zera, a barra de progresso enche por ~2s.
3. Ao concluir: `raw_beans` aumenta em `cabaças × 3`.
4. Apertar `E` sem cabaças → "Sem cabacas"; durante o processo → "Processando...".
5. `uv run pytest`.

## Critérios de aceitação
[x] A `StationBreak` existe na GameScene, na camada Objects (ordenada por Y).
[x] Aproximar mostra o prompt de quebra.
[x] Interagir com cabaças inicia a quebra (busy=True) com timer/barra.
[x] Interagir sem cabaças não inicia e dá feedback.
[x] Ao concluir, `pods`/carga zeram e `raw_beans` sobe conforme `BEANS_PER_POD`.
[x] Não é possível iniciar 2ª quebra enquanto ocupada.
[x] Após concluir, volta ao ocioso e pode ser usada de novo.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S3-04 mostra `pods` caindo e `raw_beans` subindo em tempo real.
- Sprint 4: `raw_beans` é a entrada da fermentação/secagem; o padrão de estação é generalizado
  em `core/processing.py`.
