# REPORT_01 — S2-01 — Canteiros (`Plot`) interativos com estados

## Resumo
Criada a classe `Plot` (canteiro de plantio) com atributo `self.state`
(empty/planted/growing/ripe), imagem 8-bit distinta por estado (refeita só quando o estado
muda), posicionada no grid isométrico da `GameScene` e selecionável pela interação por
proximidade da Sprint 1.

## O que foi feito
- `entities/plot.py` — `Plot(Interactable, pygame.sprite.Sprite)`:
  - `self.state` inicia "empty"; `self.tree = None` (vínculo com a `CacaoTree`, usado na S2-02).
  - 4 superfícies de estado (losango de terra com marcas distintas) via `_make_plot_surface`.
  - `update(dt)` troca `self.image` apenas quando `self.state` muda (`_rendered_state`).
  - `anchor = "center"` (canteiro centrado no tile); `depth = pos.y` para o depth sorting.
- `scenes/game_scene.py` — 4 instâncias de `Plot` posicionadas por `grid_to_screen`
  (`_PLOT_CELLS`), incluídas na camada Objects e na ordenação por profundidade; o objeto de
  teste (`Prop`) da Sprint 1 foi substituído pelos canteiros. O `InteractPrompt` aparece sobre
  o canteiro mais próximo; `E` seleciona o canteiro (a ação real de plantar é a S2-02).

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. Andar entre os 4 canteiros: aparecem como losangos de terra (estado "empty") e o Player
   passa corretamente atrás/à frente deles (depth sorting).
3. Aproximar de um canteiro → surge o prompt; apertar `E` seleciona (mensagem com o estado).
4. `uv run pytest` (inclui `test_growth.py::test_plot_image_syncs_on_state_change`).

## Critérios de aceitação
[x] A classe `Plot` existe em `entities/plot.py` com as 4 superfícies de estado.
[x] `Plot` possui `self.state` com valor inicial "empty".
[x] Há 4 instâncias de `Plot` na GameScene, na camada Objects, alinhadas ao grid iso.
[x] Os `Plot` aparecem "empty" e respeitam a profundidade.
[x] Ao aproximar o Player de um `Plot`, o `InteractPrompt` aparece.
[x] Apertar `E` perto de um `Plot` dispara a seleção (mensagem com o `self.state`).
[x] Forçando `self.state` para growing/ripe, a imagem do `Plot` muda (testado).
[x] `uv run chocolate-factory` roda sem traceback; o loop da Sprint 1 continua funcional.
[x] `uv run pytest` passa.

## Pendências / observações
- A arte definitiva do canteiro pode substituir os placeholders sem mudar a lógica de estado.

## Impacto na próxima sprint/task
- S2-02 usa `plot.state == "empty"` como alvo do plantio e cria a `CacaoTree` ligada a `plot.tree`.
