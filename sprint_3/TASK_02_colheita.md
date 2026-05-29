# TASK_02 — S3-02 — Colheita de cabaças maduras + reset do canteiro

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S3-02 |
| Ciclo / Sprint | 3 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | TASK_01 (S3-01) concluída; Sprint 2 concluída (CacaoTree chega a `ripe`) |
| Estimativa | ~3h |

---

## Objetivo

Permitir que o jogador colha cabaças de um `CacaoTree` no estado `ripe`: ao interagir, somar
`pods` ao inventário respeitando a capacidade de carga, dar feedback, e resetar o `Plot`/árvore
(`Plot.state` volta a `empty` ou a um estágio de rebrota). Representa a etapa real de **colheita
das cabaças maduras** do cacaueiro.

---

## Contexto — por que esta task existe

Na Sprint 2 o cacaueiro cresce até o estado `ripe`, mas não há nada a fazer com ele. Esta task
fecha a etapa real de colheita: o jogador recolhe as cabaças (frutos) maduras e o canteiro fica
livre para um novo ciclo. É a primeira mecânica que consome o inventário criado na TASK_01,
incluindo o bloqueio quando o jogador não pode carregar mais cabaças.

---

## Regra inviolável desta task

> **Cada etapa do jogo mapeia uma etapa real.** A colheita só ocorre com a árvore madura (`ripe`)
> e deve resetar o canteiro de forma coerente com a Sprint 2. Não criar quebra/extração de
> sementes aqui (isso é a TASK_03 — a cabaça colhida ainda é fruto inteiro, não semente).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
sprint_3/TASK_01_inventario.md          — métodos add_pods e is_carry_full
sprint_3/SPRINT_3_PLAN.md               — especificação resumida da TASK_02
sprint_2/SPRINT_2_PLAN.md               — estados do Plot e do CacaoTree, em especial `ripe`/`empty`
PLANO_DE_IMPLEMENTACAO.md               — seção 3.2 (entidades Plot, CacaoTree) e seção 7 (glossário)
CLAUDE.md                               — convenções e regra "não quebrar a sprint anterior"
src/chocolate_factory/core/inventory.py — métodos de inventário consumidos aqui
src/chocolate_factory/core/interactable.py — sistema de interação por proximidade (Sprint 1)
src/chocolate_factory/entities/cacao_tree.py — estados/estágios de crescimento
src/chocolate_factory/entities/plot.py  — atributo Plot.state
```

> Inspecionar a classe `CacaoTree` (estágios/estado de crescimento), o `Plot`
> (atributo `Plot.state`) e o sistema de interação por proximidade (`core/interactable.py`)
> criado na Sprint 1.

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Detecção de colhível:
   1.1 Reutilizar o sistema de interação por proximidade (core/interactable.py, Sprint 1) para
       detectar quando o Player está perto de um CacaoTree no estado `ripe`.
   1.2 Exibir o InteractPrompt ("aperte E para colher") apenas quando a árvore mais próxima
       estiver em `ripe`.

2. Ação de colheita (lógica na GameScene, agrupada num método "Colheita (S3-02)"):
   2.1 Condição: tecla de interação (pygame.K_e) pressionada + Player em proximidade com um
       CacaoTree em `ripe`.
   2.2 Definir quantas cabaças a árvore rende por colheita (ex.: `PODS_PER_TREE` = 1; documentar
       no REPORT). Chamar inventory.add_pods(PODS_PER_TREE).

3. Bloqueio por inventário cheio:
   3.1 Antes de colher, verificar inventory.is_carry_full() (TASK_01).
   3.2 Se cheio: NÃO colher, NÃO resetar a árvore, e mostrar feedback "carga cheia"
       (texto rápido no HUD/InteractPrompt ou som). A árvore permanece `ripe`.

4. Reset do canteiro/árvore (somente se a colheita ocorreu):
   4.1 Definir e documentar o destino: `Plot.state` volta a `empty` (canteiro livre) OU
       a um estágio de rebrota (ex.: volta ao estágio inicial de crescimento). Escolher UMA
       opção e registrar no REPORT.
   4.2 Trocar o sprite/estado do CacaoTree de acordo (ex.: remover a árvore e deixar o
       Plot vazio, ou reiniciar o timer de crescimento da Sprint 2).

5. Feedback de colheita:
   5.1 Feedback visual e/ou sonoro ao colher com sucesso (ex.: pequena animação/partícula,
       som 8-bit, atualização imediata do valor de pods).

6. Agrupar a lógica em método bem nomeado / docstring "Colheita (S3-02)".
```

---

## O que NÃO fazer nesta task

```
- NÃO criar nem mexer na StationBreak nem converter pods em raw_beans (é a TASK_03 / S3-03).
- NÃO desenhar os contadores do HUD (é a TASK_04 / S3-04) — apenas um feedback simples é ok.
- NÃO reescrever a lógica de crescimento da Sprint 2; apenas reiniciá-la se optar por rebrota.
- NÃO permitir colheita de árvore que não esteja em `ripe`.
- NÃO duplicar a regra de capacidade de carga: usar os métodos de core/inventory.py (TASK_01).
```

---

## Critérios de aceitação

Verifique cada item rodando `uv run chocolate-factory`:

```
[ ] Aproximar-se de um CacaoTree em `ripe` mostra o prompt de colheita.
[ ] Interagir com a árvore madura aumenta `pods` (e `player.carrying`) na quantidade definida.
[ ] Após colher, o Plot/árvore reseta para `empty` (ou rebrota), conforme documentado no REPORT.
[ ] Com o inventário cheio (player.carrying == max_carry), a colheita é bloqueada e há feedback;
    a árvore continua `ripe`.
[ ] Não é possível colher uma árvore que ainda não está madura.
[ ] Há feedback (visual e/ou sonoro) ao colher com sucesso.
[ ] O loop da Sprint 2 (plantar → crescer) continua funcionando (smoke test).
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| TASK_01 (S3-01) | Consome add_pods e is_carry_full | Nenhuma (dependência) |
| TASK_03 (S3-03) Estação de quebra | Recebe as `pods` colhidas aqui | Consumir pods do inventário |
| TASK_04 (S3-04) HUD | Mostra o aumento de pods em tempo real | Ler atributos |
| Sprint 4 | Cacaueiro pode replantar/rebrotar após colheita | Reaproveitar reset definido aqui |

---

## Saída esperada

```
sprint_3/REPORT_02.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_3/REPORT_02.md` — relatório desta task (gerado ao finalizar)
- `sprint_3/TASK_01_inventario.md` — métodos de inventário consumidos aqui
- `sprint_2/SPRINT_2_PLAN.md` — estados de Plot e CacaoTree
- `sprint_3/SPRINT_3_PLAN.md` — especificação resumida da TASK_02
- `CLAUDE.md` — instruções de operação e glossário (Colheita)
