# REPORT_03 — S2-03 — Crescimento por estágios via timer + feedback visual

## Resumo
A `CacaoTree` recém-plantada cresce por estágios ao longo do tempo (seedling → young → ripe)
acumulando `dt`, trocando a imagem e avançando `plot.state` (planted → growing → ripe), com
feedback visual a cada transição. Cada árvore tem seu próprio timer.

## O que foi feito
- `entities/cacao_tree.py`:
  - 3 superfícies por estágio (seedling/young/ripe); a "ripe" mostra cabaças (cor accent).
  - `self.timer` acumulado com `dt` em `update(dt)`.
  - Transições: `planted & timer>=TEMPO_PARA_JOVEM` → "young"/"growing" (reseta timer);
    `growing & timer>=TEMPO_PARA_MADURA` → "ripe"/"ripe". Não regride após "ripe".
  - `self.flash` (0,6s) ao avançar de estágio → a cena desenha um anel accent acima da árvore.
  - Constantes documentadas: **TEMPO_PARA_JOVEM = 8.0s**, **TEMPO_PARA_MADURA = 8.0s**
    (curtas para teste; ajustáveis no balanceamento da Sprint 5).
- `scenes/game_scene.py` — chama `tree.update(dt)` para todas as árvores; desenha o `flash`.
- O `Plot` (S2-01) continua sincronizando a imagem com `plot.state`.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar"; plantar em um canteiro.
2. Aguardar ~8s: a muda vira árvore jovem e `plot.state` = "growing" (anel de feedback).
3. Aguardar mais ~8s: vira árvore madura (com cabaças) e `plot.state` = "ripe".
4. Plantar em 2+ canteiros em momentos diferentes: cada um cresce de forma independente.
5. `uv run pytest` (testa transições, timers independentes e não-regressão).

## Critérios de aceitação
[x] A `CacaoTree` tem 3 superfícies distintas: seedling, young, ripe.
[x] Após plantar, começa "seedling" e `plot.state` = "planted".
[x] Decorrido TEMPO_PARA_JOVEM: vira "young" e `plot.state` = "growing".
[x] Decorrido TEMPO_PARA_MADURA: vira "ripe" (com cabaças) e `plot.state` = "ripe".
[x] Há feedback visual claro em cada transição (anel accent).
[x] Plantando em 2+ canteiros, cada um cresce de forma independente (testado).
[x] Madura permanece "ripe" sem avançar/regredir (testado).
[x] `uv run chocolate-factory` roda sem traceback.
[x] `uv run pytest` passa.

## Pendências / observações
- Os tempos de 8s são propositalmente curtos para teste; o balanceamento final é da Sprint 5.

## Impacto na próxima sprint/task
- S2-04 lê `plot.state` (planted/growing/ripe) para o indicador visual sobre o canteiro.
- Sprint 3 colhe quando `plot.state == "ripe"`.
