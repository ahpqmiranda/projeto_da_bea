# Sprint 1 — Fundação isométrica + personagem

> Leia `PLANO_DE_IMPLEMENTACAO.md` e `CLAUDE.md` antes de iniciar.

## Objetivo da sprint
Entregar um **mundo isométrico navegável**: projeto Python/pygame estruturado, chão isométrico
com estética 8-bit, personagem controlável com movimento isométrico e ordenação por
profundidade, câmera que segue o jogador e um sistema de interação por proximidade.
É a base sobre a qual todas as mecânicas seguintes serão construídas.

## Entrega principal
Cena `GameScene` jogável: o jogador anda em 8 direções sobre um piso isométrico, passa
corretamente atrás/na frente de objetos, e vê um indicador de interação ao se aproximar
de um objeto de teste.

## Pré-requisitos
Nenhum (primeira sprint).

## Tasks
| Task | Título | Prioridade |
|------|--------|-----------|
| TASK_01 | Setup do projeto Python/pygame, cenas e camadas | P1 |
| TASK_02 | Grid/tilemap isométrico e baseline visual 8-bit | P1 |
| TASK_03 | Personagem com movimento isométrico + ordenação por profundidade | P1 |
| TASK_04 | Câmera follow + sistema de interação por proximidade | P1 |

## Especificação resumida de cada task

### TASK_01 — Setup do projeto, cenas e camadas
- Usar a infraestrutura existente (`src/chocolate_factory/game.py` e `scene.py`); confirmar resolução 1280×720 (já em `settings.py`) e nome do jogo.
- Criar as cenas `MainMenu` (`scenes/main_menu.py`) e `GameScene` (`scenes/game_scene.py`), substituindo a `BootScene` (`scenes/boot.py`).
- Em `GameScene`, organizar as camadas de desenho `Ground`, `Objects`, `UI` (grupos de sprites / ordem de desenho).
- `MainMenu` com botão "Jogar" que troca para `GameScene`.
- Confirmar paleta/estilo do projeto (`settings.PALETTE`) e a pasta de assets (`assets/sprites/`, `assets/fonts/`).

### TASK_02 — Grid isométrico e baseline visual 8-bit
- Criar sprite de tile isométrico 2:1 (64×32) com paleta 8-bit (classe `Tile` em `entities/tile.py`).
- Montar o piso isométrico na camada `Ground` (grade de tiles posicionada por fórmula).
- Implementar o módulo `core/iso.py` com a conversão grid→tela isométrica (screenX, screenY a partir de col,row) e cobri-lo com testes em `tests/`.
- Garantir alinhamento visual dos tiles (sem buracos/sobreposição errada).

### TASK_03 — Personagem com movimento isométrico + depth sorting
- Criar a classe `Player` (`entities/player.py`) com animações por direção (mín. 4, ideal 8; placeholders com `pygame.draw` aceitáveis).
- Movimento por teclado (WASD/setas) com vetores ajustados à projeção isométrica, usando `dt`.
- Implementar **ordenação por profundidade** (`core/depth_sort.py`): na camada `Objects`, desenhar os sprites em ordem crescente de `y` a cada frame.
- Adicionar sombra simples sob o personagem.

### TASK_04 — Câmera follow + interação por proximidade
- Câmera da camada de gameplay centraliza/segue o `Player` (offset de câmera; leve suavização opcional).
- Criar objeto de teste interagível e `InteractPrompt`.
- Detectar proximidade (distância `Player`↔objeto) via `core/interactable.py` → mostrar `InteractPrompt`.
- Tecla de ação (`E` / `pygame.K_e`) dispara uma interação de teste (`print()` e/ou feedback visual breve).

## Critérios de aceitação da sprint
- [ ] O jogo abre no `MainMenu` e o botão "Jogar" leva à `GameScene`.
- [ ] O piso isométrico é exibido corretamente e alinhado.
- [ ] O `Player` anda em 8 direções e respeita a profundidade (passa atrás/frente de objetos).
- [ ] A câmera segue o personagem.
- [ ] Ao se aproximar do objeto de teste, surge o prompt; apertar `E` dispara a interação.
- [ ] `uv run chocolate-factory` abre e roda sem traceback.
- [ ] `uv run pytest` passa.
