# REPORT_03 — S1-03 — Personagem com movimento isométrico + ordenação por profundidade

## Resumo
Criada a classe `Player` com movimento isométrico em 8 direções (WASD/setas) usando `dt`,
direção/aparência por sentido, sombra simples sob os pés, e o sistema `core/depth_sort.py`
que ordena a camada Objects por `y` a cada frame — garantindo que o Player passe atrás/à
frente dos objetos corretamente.

## O que foi feito
- `entities/player.py` — `Player(pygame.sprite.Sprite)`:
  - Input WASD/setas mapeado para uma direção em espaço de grid; convertido em vetor de tela
    por `iso_move_vector` (movimento alinhado às arestas dos losangos).
  - Velocidade `PLAYER_SPEED` aplicada com `dt` (independente de FPS).
  - Âncora na base (`pos` = pés) → `depth = pos.y` para a ordenação.
  - 8 direções (E/SE/S/SW/W/NW/N/NE) calculadas por `atan2`; a aparência (placeholder 8-bit:
    corpo + cabeça + marcador de direção) é regenerada só quando a direção muda; idle mantém
    a última direção.
- `core/depth_sort.py` — `sort_by_depth(objects)` ordena por `obj.depth` crescente.
- `scenes/game_scene.py` — a camada Objects (Player + objetos de teste) é desenhada na ordem
  de profundidade; cada objeto recebe uma sombra (elipse translúcida) ancorada nos pés,
  desenhada logo antes do corpo.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. Andar com WASD/setas nas 8 direções: o movimento segue a projeção isométrica e o marcador
   de direção do Player muda; ao soltar, fica idle na última direção.
3. Caminhar em torno dos dois objetos de teste: o Player passa **atrás** do que tem `y` menor
   e **à frente** do que tem `y` maior (atualiza a cada frame).
4. Observar a sombra acompanhando o Player.
5. `uv run pytest`.

## Critérios de aceitação
[x] `uv run chocolate-factory` abre e roda sem traceback no console.
[x] `uv run pytest` passa.
[x] O Player aparece na GameScene sobre o piso isométrico (camada Objects).
[x] O Player anda em 8 direções com WASD/setas, alinhado à projeção isométrica.
[x] O movimento usa `dt` (independente de FPS) e velocidade parametrizável (`PLAYER_SPEED`).
[x] A animação/direção do Player muda conforme a direção do movimento.
[x] Quando parado, o Player exibe a direção idle da última direção.
[x] O depth sorting funciona (passa atrás/à frente conforme `y`, a cada frame).
[x] Há uma sombra simples ancorada sob o Player, acompanhando o movimento.
[x] O ponto de origem do Player está na base (pés), coerente com a ordenação por `y`.

## Pendências / observações
- Sprites de animação por direção (idle/walk) em `assets/sprites/` substituem o placeholder
  desenhado por código quando a arte estiver pronta, sem mudar a lógica de movimento.
- Verificado em smoke test headless: mover D por 30 frames desloca ~106px e define direção "E".

## Impacto na próxima sprint/task
- S1-04 segue o `Player` com a câmera e mede distância Player↔objeto para a interação.
- Sprint 2+ inclui Plot/CacaoTree/estações na mesma ordenação (`core/depth_sort.py`).
