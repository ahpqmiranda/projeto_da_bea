# REPORT_03 — S5-03 — UI/HUD completo, menu inicial e tutorial educativo das etapas

## Resumo
Entregue a camada de apresentação e o valor educativo: HUD completo com todos os recursos +
`money` + `factory_level`, `MainMenu` com Jogar/Instruções/Créditos e um **tutorial educativo**
de 9 telas que mapeia cada etapa real da produção do cacau ao chocolate.

## O que foi feito
- `ui/hud.py` — todos os contadores padronizados (fonte pixel, ícones): seeds, pods, raw_beans,
  dried_beans, roasted_mass, chocolate, money, factory_level + carga + "Levando: …". Camada UI.
- `scenes/main_menu.py` — `MainMenu` finalizado: botões "Jogar", "Instrucoes" (abre o tutorial)
  e "Creditos" (tela de créditos); navegação por mouse e teclado; música de fundo.
- `ui/tutorial.py` — `Tutorial`: overlay de 9 telas (uma por etapa real), com título, texto
  educativo (quebrado em linhas), paginação `x/9` e navegação ←/→, Espaço/Enter, ESC (pular).
  Cobre Plantio → Crescimento → Colheita → Quebra → Fermentação/Secagem → Torra/Moagem →
  Conchagem/Temperagem/Moldagem → Venda → Crescimento da fábrica, citando as classes do jogo.
- `scenes/game_scene.py` — o tutorial dispara na 1ª entrada na `GameScene`
  (`GameScene._tutorial_seen`) e pausa o gameplay; também acessível por "Instruções" no MainMenu.

## Como testar (passo a passo)
1. `uv run chocolate-factory`: o MainMenu mostra Jogar/Instruções/Créditos.
2. "Instruções" abre o tutorial; navegar com ←/→ e Espaço; "Créditos" abre e volta com ESC.
3. "Jogar" entra na GameScene e, na 1ª vez, exibe o tutorial (pausa o jogo).
4. O HUD exibe todos os recursos + money + factory_level.
5. `uv run pytest`.

## Critérios de aceitação
[x] HUD exibe todos os recursos + money + factory_level (fonte pixel, sem sobrepor o gameplay).
[x] MainMenu tem "Jogar", "Instruções" e "Créditos" funcionais.
[x] "Jogar" leva à GameScene; "Instruções"/"Créditos" abrem e retornam.
[x] Tutorial cobre TODAS as etapas reais, cada uma mapeada à mecânica/classe.
[x] Tutorial dispara na 1ª vez na GameScene e é acessível por "Instruções".
[x] Navegação avançar/voltar/pular entre as telas.
[x] HUD, MainMenu e tutorial compartilham a estética 8-bit.
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- S5-04 sonoriza menus/tutorial, balanceia e exporta a build web.
