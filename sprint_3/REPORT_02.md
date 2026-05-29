# REPORT_02 — S3-02 — Colheita de cabaças maduras + reset do canteiro

## Resumo
Implementada a colheita: ao interagir (`E`) com um cacaueiro `ripe`, soma-se `pods` ao
inventário (respeitando a capacidade), o canteiro reseta para `empty` e a árvore é removida.
Colheita bloqueada quando a carga está cheia.

## O que foi feito
- `scenes/game_scene.py`:
  - `_pick_target()` unifica a seleção do alvo mais próximo em alcance: **plantar** (canteiro
    vazio), **colher** (árvore `ripe`) ou **quebrar** (estação). O `InteractPrompt` mostra o
    rótulo certo ("E colher").
  - `_try_harvest(tree)`: se `is_carry_full` → "Carga cheia!" e nada muda; senão
    `add_pods(player, PODS_PER_TREE)`, reseta `plot.state = "empty"`, `plot.tree = None`,
    remove a árvore de `self.trees`, feedback "Colheu N cabaça(s)".
- Constante documentada: **PODS_PER_TREE = 1**.
- **Decisão de reset (documentada): o canteiro volta a `empty`** (fica livre para um novo
  ciclo de plantio), em vez de rebrota.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar"; plantar e esperar a árvore ficar madura (S2-03).
2. Aproximar da árvore madura → prompt "E colher"; apertar `E`: `pods`/carga +1 e o canteiro
   volta a "empty" (a árvore some).
3. Encher a carga (5/5) e tentar colher: surge "Carga cheia!" e a árvore continua madura.
4. Árvore não-madura não oferece colheita.
5. `uv run pytest`.

## Critérios de aceitação
[x] Aproximar de um `CacaoTree` em `ripe` mostra o prompt de colheita.
[x] Colher a árvore madura aumenta `pods` e `player.carrying` na quantidade definida.
[x] Após colher, o `Plot` reseta para `empty` (documentado).
[x] Com carga cheia, a colheita é bloqueada com feedback; a árvore continua `ripe`.
[x] Não é possível colher árvore que não esteja `ripe`.
[x] Há feedback ao colher com sucesso.
[x] O loop da Sprint 2 (plantar → crescer) continua funcionando.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S3-03 recebe as `pods` colhidas para a quebra; S3-04 mostra `pods`/carga no HUD.
- O reset para `empty` permite replantio (loop), reusado na Sprint 4.
