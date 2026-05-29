# REPORT_02 — S1-02 — Grid/tilemap isométrico e baseline visual 8-bit

## Resumo
Implementado o módulo `core/iso.py` (conversão grid↔tela 2:1, com testes), a classe `Tile`
(losango 8-bit desenhado por código) e o preenchimento de uma grade 12×12 na camada Ground
da `GameScene`, alinhada e sem buracos.

## O que foi feito
- `core/iso.py` — funções puras:
  - `grid_to_screen(col,row) = ((col-row)*32, (col+row)*16)` (centro do losango).
  - `screen_to_grid(x,y)` — inversa.
  - `iso_move_vector(dcol,drow)` — vetor de tela unitário a partir de uma direção de grid
    (usado pelo movimento em S1-03).
- `entities/tile.py` — classe `Tile(pygame.sprite.Sprite)`: superfície losango
  `TILE_WIDTH×TILE_HEIGHT` (64×32) com `pygame.draw.polygon`, contorno e alternância de cor
  (xadrez) para leitura da grade; `pos` é o centro do losango em coordenadas de mundo.
- `scenes/game_scene.py` — no `on_enter`, dois loops (col 0..11, row 0..11) criam `Tile`s
  posicionados por `grid_to_screen`, formando a camada Ground.
- `tests/test_iso.py` — pontos conhecidos, round-trip `screen_to_grid(grid_to_screen)` e
  propriedades de `iso_move_vector` (unitário/zero/direção).

## Fórmula grid → tela (documentação obrigatória)
```
HALF_W = TILE_WIDTH  // 2 = 32
HALF_H = TILE_HEIGHT // 2 = 16
screen_x = (col - row) * HALF_W
screen_y = (col + row) * HALF_H
```
Inversa: `col = (x/HALF_W + y/HALF_H)/2`, `row = (y/HALF_H - x/HALF_W)/2`.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar": a grade isométrica de losangos aparece centralizada.
2. Conferir cantos/centro/bordas: tiles encaixam sem buracos nem sobreposição errada.
3. `uv run pytest` → testes de `core/iso.py` passam.

## Critérios de aceitação
[x] `uv run chocolate-factory` abre e roda sem traceback no console.
[x] `uv run pytest` passa (incluindo os testes de `core/iso.py`).
[x] O piso isométrico é desenhado na GameScene na camada Ground.
[x] Os tiles formam losangos 2:1 alinhados, sem buracos entre eles.
[x] Não há sobreposição/encaixe errado dos tiles.
[x] O Tile respeita a paleta 8-bit (poucas cores, contorno).
[x] A fórmula grid→tela está em `core/iso.py`, documentada acima e produz o alinhamento visto.
[x] A grade está centralizada/visível na resolução 1280×720 (verificado por screenshot).

## Pendências / observações
- Arte definitiva de tile (sprite em `assets/sprites/`) pode substituir o placeholder
  desenhado por código a qualquer momento, sem mudar `core/iso.py`.

## Impacto na próxima sprint/task
- S1-03 reusa `grid_to_screen`/`iso_move_vector` para posicionar e mover o `Player`.
- S1-04 enquadra esta grade com a câmera.
