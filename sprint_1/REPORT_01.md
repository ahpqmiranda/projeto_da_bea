# REPORT_01 — S1-01 — Setup do projeto Python/pygame, cenas e camadas

## Resumo
Estruturado o projeto sobre a infraestrutura existente (`game.py`/`scene.py`): criadas as
cenas `MainMenu` e `GameScene`, com a `MainMenu` substituindo a `BootScene` como cena inicial
e o botão "Jogar" levando à `GameScene`. As três camadas de desenho (Ground/Objects/UI) foram
organizadas como ordem de desenho na `GameScene`.

## O que foi feito
- `scenes/main_menu.py` — classe `MainMenu` (subclasse de `Scene`): título "Fábrica de
  Chocolate", botão "Jogar" (clique do mouse ou Enter/Espaço) → `game.replace_scene(GameScene)`;
  ESC encerra. Import tardio de `GameScene` para evitar ciclo de importação.
- `scenes/game_scene.py` — classe `GameScene` com a estrutura das três camadas de desenho:
  Ground (fundo) → Objects (meio) → UI (topo, sem câmera). ESC retorna ao `MainMenu`.
- `__main__.py` — entrypoint agora inicia em `MainMenu` (substitui a `BootScene`).
- `settings.py` — confirmados resolução 1280×720, FPS e `PALETTE` 8-bit; adicionadas
  constantes de grade e gameplay (`GRID_COLS/ROWS`, `PLAYER_SPEED`, `INTERACT_RADIUS`) e
  cores `player`/`prop`/`panel`.
- Renderização pixel: o jogo desenha com `pygame.draw`/`blit` sem suavização (não usa
  `smoothscale`). Pastas `assets/sprites/` e `assets/fonts/` em uso; fonte via
  `pygame.font.SysFont("monospace")` como placeholder de fonte pixel.

## Como testar (passo a passo)
1. `uv run chocolate-factory`
2. O jogo abre no `MainMenu` com o título e o botão "Jogar".
3. Clicar em "Jogar" (ou Enter) → entra na `GameScene` sem traceback.
4. Na `GameScene`, ESC volta ao menu; no menu, ESC encerra.
5. `uv run pytest` para a suíte (7 testes).

## Critérios de aceitação
[x] `uv run chocolate-factory` abre e roda sem traceback no console.
[x] `uv run pytest` passa.
[x] O jogo inicia pela cena MainMenu (BootScene substituída).
[x] O título "Fábrica de Chocolate" aparece no MainMenu.
[x] Clicar em "Jogar" troca para a cena GameScene sem traceback.
[x] A classe GameScene existe e organiza as camadas Ground, Objects e UI.
[x] A ordem de desenho é Ground (fundo) → Objects → UI (topo).
[x] A resolução do jogo está em 1280×720.
[x] O escalonamento de imagens está sem suavização (não há `smoothscale`).
[x] Existe `assets/sprites/` e fonte carregável (SysFont monospace como placeholder).

## Pendências / observações
- A fonte pixel definitiva (arquivo `.ttf` em `assets/fonts/`) pode substituir o `SysFont`
  na Sprint 5 (polimento de UI). Não é bloqueante.
- `scenes/boot.py` foi mantido apenas como referência; não é mais usado pelo entrypoint.

## Impacto na próxima sprint/task
- S1-02 preenche a camada Ground com o grid isométrico.
- S1-03 coloca o `Player` na camada Objects.
- S1-04 usa a camada UI e a câmera da `GameScene`.
