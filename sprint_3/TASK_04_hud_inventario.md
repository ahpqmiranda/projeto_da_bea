# TASK_04 — S3-04 — HUD de inventário (contadores)

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S3-04 |
| Ciclo / Sprint | 3 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P2 — Importante |
| Pré-requisitos | TASK_01 (S3-01); idealmente TASK_02 e TASK_03 para ver os valores mudando |
| Estimativa | ~2h |

---

## Objetivo

Exibir no HUD (camada `UI`, sem câmera) os contadores em tempo real de `pods` e `raw_beans`, mais
a capacidade de carga do jogador (`player.carrying` / `player.max_carry`), com ícones 8-bit para
cada recurso, em `ui/hud.py`.

---

## Contexto — por que esta task existe

As Sprints 3 movimentam recursos (cabaças, sementes cruas) e uma capacidade de carga limitada,
mas sem um HUD o jogador não enxerga esses números nem entende quando está cheio. Esta task dá
visibilidade ao inventário criado na TASK_01 e validado pelas TASK_02/03, fechando o feedback
visual da sprint.

---

## Regra inviolável desta task

> **Implementar apenas a exibição.** O HUD apenas lê os atributos existentes (`pods`, `raw_beans`,
> `player.carrying`, `player.max_carry`); não altera valores nem cria nova lógica de inventário.
> Tudo deve ser desenhado na camada `UI` (não afetada pela câmera).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
sprint_3/TASK_01_inventario.md          — nomes exatos: pods, raw_beans, player.carrying, player.max_carry
sprint_3/SPRINT_3_PLAN.md               — especificação resumida da TASK_04
PLANO_DE_IMPLEMENTACAO.md               — seção 3.1 (camada UI), 3.2 (Hud), seção 4 (fonte pixel)
sprint_2/SPRINT_2_PLAN.md               — como o HUD de seeds da Sprint 2 foi montado (mesmo padrão)
CLAUDE.md                               — convenções de nomenclatura e arte 8-bit
src/chocolate_factory/ui/hud.py         — módulo a criar/estender
src/chocolate_factory/core/inventory.py — atributos lidos no HUD
```

> Inspecionar como a camada `UI` da GameScene é desenhada e o HUD de sementes feito na Sprint 2
> (`ui/hud.py`), para manter consistência visual e de posicionamento.

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Ícones 8-bit:
   1.1 Adicionar/usar um ícone para pods (cabaça) e um para raw_beans (semente crua),
       em estilo 8-bit coerente com o restante do HUD (placeholders com pygame.draw aceitáveis).
   1.2 Posicionar os ícones na camada "UI" da GameScene, sem sobrepor o HUD de seeds.

2. Contadores de texto (desenhados na camada "UI", sem câmera):
   2.1 Texto de pods: exibir f"{inventory.pods}" ao lado do ícone de cabaça.
   2.2 Texto de raw_beans: exibir f"{inventory.raw_beans}" ao lado do ícone de semente.
   2.3 Texto da capacidade de carga: exibir no formato f"Carga: {player.carrying}/{player.max_carry}"
       (ex.: "Carga: 3/5").
   2.4 Usar a fonte estilo pixel definida para HUD/menus (seção 4 do plano).

3. Atualização em tempo real (no update/draw, agrupado em "HUD Inventário (S3-04)"):
   3.1 A cada frame, montar o texto de pods a partir de inventory.pods (f-string).
   3.2 A cada frame, montar o texto de raw_beans a partir de inventory.raw_beans (f-string).
   3.3 A cada frame, montar o texto de carga a partir de player.carrying e player.max_carry.

4. Indicação de carga cheia (feedback leve):
   4.1 Quando player.carrying >= player.max_carry, destacar o texto de carga
       (ex.: trocar cor/opacidade) para reforçar o bloqueio de colheita da TASK_02.

5. Garantir que todos os elementos do HUD são desenhados na camada "UI" e visíveis ao rodar o jogo.

6. Agrupar a lógica em método bem nomeado / docstring "HUD Inventário (S3-04)".
```

---

## O que NÃO fazer nesta task

```
- NÃO alterar os valores de pods, raw_beans, player.carrying ou max_carry (somente leitura).
- NÃO criar lógica de colheita ou de estação (TASK_02 e TASK_03).
- NÃO adicionar contadores de recursos de sprints futuras (dried_beans, chocolate, money).
- NÃO desenhar elementos do HUD em outra camada que não seja "UI" (sem câmera).
- NÃO refazer o HUD de seeds da Sprint 2 (apenas manter consistência ao lado dele).
```

---

## Critérios de aceitação

Verifique cada item rodando `uv run chocolate-factory`:

```
[ ] O HUD mostra um ícone 8-bit + contador para `pods` e outro para `raw_beans`.
[ ] O HUD mostra a capacidade de carga no formato carrying/max_carry (ex.: "Carga: 3/5").
[ ] Colher cabaças (TASK_02) atualiza o contador de pods e a carga em tempo real.
[ ] Quebrar na StationBreak (TASK_03) faz pods/carga caírem e raw_beans subir, em tempo real.
[ ] Quando a carga atinge o máximo, há destaque visual indicando "cheio".
[ ] Todos os elementos do HUD são desenhados na camada "UI" e não se movem com a câmera.
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| TASK_01 (S3-01) | Lê os atributos de inventário | Nenhuma (dependência) |
| TASK_02 / TASK_03 | Reflete colheita e quebra em tempo real | Nenhuma |
| Sprint 4 / Sprint 5 | HUD será estendido com novos recursos | Reaproveitar o padrão de contador criado aqui |

---

## Saída esperada

```
sprint_3/REPORT_04.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_3/REPORT_04.md` — relatório desta task (gerado ao finalizar)
- `sprint_3/TASK_01_inventario.md` — atributos exibidos no HUD
- `PLANO_DE_IMPLEMENTACAO.md` seção 3.1/3.2/4 — camada UI, Hud e estética 8-bit
- `sprint_3/SPRINT_3_PLAN.md` — especificação resumida da TASK_04
- `CLAUDE.md` — instruções de operação e convenções
