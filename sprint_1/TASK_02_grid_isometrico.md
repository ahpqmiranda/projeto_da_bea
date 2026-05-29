# TASK_02 — S1-02 — Grid/tilemap isométrico e baseline visual 8-bit

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S1-02 |
| Ciclo / Sprint | 1 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | TASK_01 (S1-01) |
| Estimativa | ~4h |

---

## Objetivo

Montar o piso isométrico da `GameScene` na camada `Ground`: criar o sprite de tile isométrico
2:1 com paleta 8-bit (classe `Tile`), implementar o módulo `core/iso.py` com a conversão grid
(col,row) → tela (screenX,screenY) — coberto por testes — e preencher uma grade de tiles
alinhados, sem buracos nem sobreposição incorreta.

---

## Contexto — por que esta task existe

O "3D isométrico" em pygame é simulado com sprites 2:1 e posicionamento por fórmula.
Sem um chão isométrico corretamente alinhado e uma fórmula de conversão confiável, o
personagem (S1-03) não terá referência espacial e a ordenação por profundidade não fará
sentido. Esta task entrega o tabuleiro visual sobre o qual o jogador andará, e isola a
matemática isométrica em `core/iso.py` (testável sem janela).

---

## Regra inviolável desta task

> **Implementar apenas o piso isométrico, o módulo `core/iso.py` e a baseline visual.** Não
> criar personagem, câmera nem interação. A grade é estática (não há movimento nem lógica de
> jogo aqui).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md                         — seção 4 (projeção isométrica 2:1, paleta) e 3.2/3.4 (Tile, iso.py)
CLAUDE.md                                         — seção 3 (arte: tiles 2:1, paleta limitada)
sprint_1/SPRINT_1_PLAN.md                         — especificação resumida da TASK_02
sprint_1/REPORT_01.md                             — confirmar estrutura de cenas/camadas entregue na S1-01
src/chocolate_factory/scenes/game_scene.py        — cena onde o piso é desenhado (camada Ground)
src/chocolate_factory/settings.py                 — TILE_WIDTH=64, TILE_HEIGHT=32, PALETTE (já existem)
src/chocolate_factory/entities/tile.py            — classe Tile (a criar)
src/chocolate_factory/core/iso.py                 — conversão grid↔tela (a criar)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar o sprite do tile isométrico (classe Tile em entities/tile.py,
   subclasse de pygame.sprite.Sprite):
   - Formato losango (diamond) em proporção 2:1, TILE_WIDTH×TILE_HEIGHT = 64×32 px.
   - Paleta 8-bit limitada (poucas cores, contorno definido) coerente com a S1-01.
   - Pode ser sprite carregado de assets/sprites/ ou placeholder desenhado com
     pygame.draw (polígono losango), nomeado por função.

2. Implementar o módulo core/iso.py com as funções de conversão grid↔tela:
   - grid_to_screen(col, row):
       screenX = (col - row) * (TILE_WIDTH // 2)
       screenY = (col + row) * (TILE_HEIGHT // 2)
   - screen_to_grid(x, y): inversa de grid_to_screen.
   - iso_move_vector(dx, dy): vetor de movimento ajustado à projeção isométrica.
   - Usar TILE_WIDTH=64 e TILE_HEIGHT=32 de settings.py.
   - Definir/usar uma origem (offset) na tela para centralizar o grid na GameScene.

3. Adicionar testes em tests/ para core/iso.py (lógica pura, sem janela):
   - grid_to_screen em pontos conhecidos (ex.: (0,0), (1,0), (0,1)).
   - round-trip: screen_to_grid(grid_to_screen(col,row)) == (col,row).
   - Rodar com `uv run pytest`.

4. Definir as dimensões da grade (ex.: 10×10 ou 12×12 tiles) — escolher um tamanho
   pequeno e suficiente para a navegação de teste da sprint.

5. Preencher o piso na camada "Ground" da GameScene:
   - No setup da cena, dois loops (col 0..N, row 0..M) criando uma instância de Tile
     no grupo Ground e posicionando cada uma via grid_to_screen do passo 2.
   - Garantir que cada tile use a origem/ponto correto para encaixar como losango.

6. Ajustar o ponto de origem (origin/rect) do Tile para que os losangos
   encaixem sem buracos nem sobreposição visível.

7. Verificar o alinhamento visual percorrendo a grade rodando `uv run chocolate-factory`
   (cantos, centro e bordas).
```

---

## O que NÃO fazer nesta task

```
- NÃO criar a classe Player nem qualquer movimento (task S1-03).
- NÃO implementar ordenação por profundidade (task S1-03).
- NÃO configurar câmera follow (task S1-04).
- NÃO adicionar objetos de gameplay (Plot, CacaoTree, estações — sprints futuras).
- NÃO alterar a paleta/estilo definidos na S1-01.
- NÃO usar a grade para lógica de jogo; ela é apenas o piso visual nesta task.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa (incluindo os testes de core/iso.py).
[ ] O piso isométrico é desenhado na GameScene na camada Ground.
[ ] Os tiles formam losangos 2:1 alinhados, sem buracos entre eles.
[ ] Não há sobreposição/encaixe errado dos tiles (ordem/origem corretas).
[ ] O Tile respeita a paleta 8-bit (poucas cores, contorno).
[ ] A fórmula grid→tela está em core/iso.py, documentada no relatório e produz o alinhamento visto.
[ ] A grade está centralizada/visível na resolução 1280×720.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S1-03 | O Player anda sobre este piso e usa core/iso.py | Reutilizar grid_to_screen / iso_move_vector |
| S1-04 | A câmera enquadra o grid; o objeto de teste fica sobre o piso | Nenhuma |

---

## Saída esperada

```
sprint_1/REPORT_02.md    ← gerado ao finalizar a task
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6 e incluir a fórmula
grid→tela usada.

---

## Referências

- `sprint_1/REPORT_02.md` — relatório desta task (gerado ao finalizar)
- `sprint_1/SPRINT_1_PLAN.md` — especificação resumida da TASK_02
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.2, 3.4 e 4 — Tile, core/iso.py e estética isométrica
- `CLAUDE.md` — instrução de operação do projeto
