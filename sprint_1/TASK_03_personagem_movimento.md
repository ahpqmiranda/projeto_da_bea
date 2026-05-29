# TASK_03 — S1-03 — Personagem com movimento isométrico + ordenação por profundidade

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S1-03 |
| Ciclo / Sprint | 1 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | TASK_02 (S1-02) |
| Estimativa | ~5h |

---

## Objetivo

Criar a classe `Player` com animações por direção, movimento por teclado ajustado à projeção
isométrica (usando `dt`), ordenação por profundidade (`core/depth_sort.py`, por `y`) na camada
`Objects` e uma sombra simples sob o personagem.

---

## Contexto — por que esta task existe

O pilar "ativo" do jogo depende de um personagem que ande pelo mundo isométrico e que passe
corretamente atrás/na frente dos objetos. A ordenação por profundidade é obrigatória (CLAUDE.md
seção 4): sem ela, o personagem aparece sempre por cima ou por baixo, quebrando a ilusão
isométrica. Esta task entrega o personagem navegável, base de todas as interações futuras.

---

## Regra inviolável desta task

> **Implementar apenas o personagem, seu movimento, depth sorting e sombra.** Não criar
> câmera follow nem sistema de interação (task S1-04). **Não pular a ordenação por
> profundidade** dos objetos da camada Objects (regra geral do CLAUDE.md).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md                         — seção 3.2 (Player), 3.4 (movimento iso, depth_sort por y) e 4 (direções/sombra)
CLAUDE.md                                         — seção 3 (nomenclatura/arte) e 4 (não pular depth sorting)
sprint_1/SPRINT_1_PLAN.md                         — especificação resumida da TASK_03
sprint_1/REPORT_02.md                             — reutilizar core/iso.py (grid_to_screen / iso_move_vector)
src/chocolate_factory/core/iso.py                 — conversão e vetor de movimento isométrico (já existe)
src/chocolate_factory/scenes/game_scene.py        — cena onde o Player é desenhado (camada Objects)
src/chocolate_factory/entities/player.py          — classe Player (a criar)
src/chocolate_factory/core/depth_sort.py          — ordenação por profundidade (a criar)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar os sprites do Player com paleta 8-bit:
   - Animações por direção: mínimo 4 (NE, NO, SE, SO), ideal 8 direções.
   - Para cada direção, animação de "parado" (idle) e "andando" (walk).
   - Carregar de assets/sprites/ nomeados por função (ex.: player_walk_se.png);
     placeholders desenhados com pygame.draw são aceitáveis nesta sprint.

2. Criar a classe Player em entities/player.py (subclasse de pygame.sprite.Sprite)
   com as animações nomeadas por direção/estado.
   - Ajustar o ponto de origem para os "pés" do personagem (base), de modo que
     a posição no chão (ex.: .rect.bottom / .pos.y) represente o valor usado no depth sorting.

3. Adicionar uma instância de Player no grupo "Objects" da GameScene,
   posicionada sobre o piso isométrico.

4. Configurar o movimento por teclado (no handle_event/update do Player):
   - Entradas: WASD e/ou setas, lidas com pygame.key.get_pressed().
   - 8 direções com vetores ajustados à projeção isométrica via core/iso.py
     (eixos diagonais alinhados às arestas dos losangos do piso).
   - Velocidade parametrizável (constante/atributo) e aplicada com dt (delta-time
     em segundos), para movimento independente de FPS.
   - Atualizar a animação/direção do Player conforme o vetor de movimento;
     usar a animação idle correspondente quando parado.

5. Implementar a ordenação por profundidade (core/depth_sort.py) para a camada Objects:
   - A cada frame, desenhar os sprites da camada Objects em ordem crescente de y
     (atributo .rect.bottom ou .pos.y) — maior y = mais à frente.
   - Garantir que o Player seja incluído nessa ordenação.
   - Manter a lógica concentrada em core/depth_sort.py (sistema reutilizável),
     não espalhada pela cena.

6. Adicionar a sombra simples sob o Player:
   - Desenho de elipse/losango ancorado na base do personagem.
   - Seguir a posição do Player a cada frame, renderizada abaixo do corpo.

7. Validar rodando `uv run chocolate-factory`: andar nas 8 direções e atravessar a área
   onde haverá objetos (pode-se usar uma instância extra de Tile ou um placeholder na
   camada Objects apenas para conferir que o Player passa atrás/na frente conforme o y).
```

---

## O que NÃO fazer nesta task

```
- NÃO configurar câmera follow (task S1-04).
- NÃO criar InteractPrompt nem detecção de proximidade (task S1-04).
- NÃO criar Plot, CacaoTree, estações nem Market (sprints futuras).
- NÃO adicionar estado de economia (seeds, money, Player.carrying — sprints futuras).
- NÃO usar movimento que ignore a projeção isométrica (sem ajuste de vetores = errado).
- NÃO pular a ordenação por profundidade.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] O Player aparece na GameScene sobre o piso isométrico (camada Objects).
[ ] O Player anda em 8 direções com WASD/setas, alinhado à projeção isométrica.
[ ] O movimento usa dt (independente de FPS) e velocidade parametrizável.
[ ] A animação/direção do Player muda conforme a direção do movimento.
[ ] Quando parado, o Player exibe a animação idle da última direção.
[ ] O depth sorting funciona: o Player passa atrás de objetos com y menor que o seu
    e na frente de objetos com y maior, atualizando a cada frame.
[ ] Há uma sombra simples ancorada sob o Player, acompanhando o movimento.
[ ] O ponto de origem do Player está na base (pés), coerente com a ordenação por y.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S1-04 | A câmera segue o Player; a interação mede distância Player↔objeto | Reutilizar o Player e o depth sorting |
| Sprint 2+ | Plot/CacaoTree/estações entram na ordenação já existente | Incluir novos objetos em core/depth_sort.py |

---

## Saída esperada

```
sprint_1/REPORT_03.md    ← gerado ao finalizar a task
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_1/REPORT_03.md` — relatório desta task (gerado ao finalizar)
- `sprint_1/SPRINT_1_PLAN.md` — especificação resumida da TASK_03
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.2, 3.4 e 4 — Player, depth sorting e direções
- `CLAUDE.md` — instrução de operação do projeto
