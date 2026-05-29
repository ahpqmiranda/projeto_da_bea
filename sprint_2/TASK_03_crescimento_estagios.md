# TASK_03 — S2-03 — Crescimento por estágios via timer + feedback visual

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S2-03 |
| Ciclo / Sprint | 2 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 1 concluída + **S2-01 e S2-02 concluídas** (`Plot` com `self.state`, `inventory.seeds`, ação de plantar criando `CacaoTree` em "seedling"). |
| Estimativa | ~4h |

---

## Objetivo

Fazer a `CacaoTree` recém-plantada **crescer por estágios ao longo do tempo** (muda →
árvore jovem → árvore madura com cabaças) usando um timer por árvore/canteiro, avançando
a imagem a cada estágio e atualizando `plot.state` na sequência `planted` → `growing`
→ `ripe`, com feedback visual claro de cada estágio.

---

## Contexto — por que esta task existe

Representa a **etapa real de crescimento** do cacaueiro, que na vida real leva tempo. No
jogo isso vira estágios visuais controlados por timer. É o que dá sentido educativo ao
plantio (S2-02) e prepara o canteiro para a colheita (Sprint 3), que só ocorre quando a
árvore está madura (`ripe`).

---

## Regra inviolável desta task

> **Implementar apenas o crescimento por estágios e seu feedback visual.**
> NÃO implementar colheita, extração de sementes nem reset do canteiro (Sprint 3).
> O estágio final entrega `plot.state == "ripe"` e a `CacaoTree` na imagem "madura".
> Mapeamento educativo: cada estágio = uma fase do crescimento real do cacaueiro.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md  — seções 3.2 (CacaoTree), 3.3 (Plot.state, station.timer), 3.4 (timer)
CLAUDE.md                  — convenções, feedback visual educativo
sprint_2/SPRINT_2_PLAN.md  — especificação resumida da TASK_03
sprint_2/TASK_01_canteiros.md — estados do Plot
sprint_2/TASK_02_acao_plantar.md — como a CacaoTree nasce ("seedling") e o vínculo Plot↔árvore
```

Em Python, abrir e inspecionar:
```
src/chocolate_factory/scenes/game_scene.py   — onde Plot e CacaoTree existem
src/chocolate_factory/entities/cacao_tree.py — classe criada em S2-02 (superfície "seedling")
src/chocolate_factory/entities/plot.py       — atributo self.state
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Completar as imagens da `CacaoTree` (estética 8-bit, visualmente distintas):
   - "seedling" — muda (já existe de S2-02).
   - "young"    — árvore jovem (sem frutos).
   - "ripe"     — árvore madura com cabaças (frutos visíveis).

2. Definir os atributos de controle de crescimento (por instância):
   - Na `CacaoTree`: atributo de instância `self.timer` (número, inicia em 0,0), acumulado
     com `dt` (segundos) no método `update(dt)`.
   - (Opcional) atributo `self.stage` (string: "seedling"/"young"/"ripe") para legibilidade.
   - Definir tempos de estágio como constantes claras, ex.:
       TEMPO_PARA_JOVEM   (planted → growing)  ex.: 8.0s
       TEMPO_PARA_MADURA  (growing → ripe)     ex.: 8.0s
     (Valores curtos para facilitar o teste; documentar no REPORT_03.)

3. Concentrar a lógica de crescimento em `CacaoTree.update(dt)`:
   - A cada frame, para a `CacaoTree` cujo `Plot` associado NÃO esteja "ripe":
       - Acumular o tempo: self.timer += dt   (dt em segundos do laço, nunca contagem de frames).
   - Transição 1 — muda → jovem:
       Condição: plot.state == "planted" AND self.timer >= TEMPO_PARA_JOVEM.
       Ações: trocar a imagem da CacaoTree para "young";
              mudar `plot.state` para "growing";
              zerar/reiniciar self.timer; feedback visual (flash/partícula/som curto).
   - Transição 2 — jovem → madura:
       Condição: plot.state == "growing" AND self.timer >= TEMPO_PARA_MADURA.
       Ações: trocar a imagem da CacaoTree para "ripe";
              mudar `plot.state` para "ripe";
              feedback visual de "pronto para colher" (ex.: brilho/ícone) e som.

4. Garantir associação correta Plot↔CacaoTree:
   - O avanço de estágio deve afetar APENAS a árvore e o canteiro corretos
     (usar a referência de atributo `plot.tree`/`arvore.plot` definida em S2-02). Plantar em
     vários Plots deve fazer cada um crescer independentemente (timers separados por instância).

5. Manter a sincronização visual do `Plot` (S2-01): a imagem do `Plot` acompanha
   planted/growing/ripe.

6. Parar de acumular tempo quando `plot.state == "ripe"` (a árvore permanece madura
   aguardando a colheita da Sprint 3).
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar colheita, geração de `pods`/cabaças no inventário, nem reset do Plot (Sprint 3).
- NÃO criar o HUD nem o indicador de estado sobre o Plot (S2-04).
- NÃO permitir crescimento sem plantio (a árvore só existe se foi plantada em S2-02).
- NÃO adicionar regressão de estágio (ripe não volta a growing).
- NÃO alterar a ação de plantar (S2-02), movimento, câmera ou depth sorting (Sprint 1).
```

---

## Critérios de aceitação (verificáveis rodando `uv run chocolate-factory`)

```
[ ] A `CacaoTree` possui 3 superfícies nomeadas: seedling, young, ripe (visualmente distintas).
[ ] Após plantar (S2-02), a árvore começa em "seedling" e `plot.state` == "planted".
[ ] Decorrido TEMPO_PARA_JOVEM: imagem vira "young" e `plot.state` == "growing".
[ ] Decorrido TEMPO_PARA_MADURA: imagem vira "ripe" (com cabaças) e `plot.state` == "ripe".
[ ] Há feedback visual claro em cada transição de estágio.
[ ] Plantando em 2+ canteiros, cada um cresce de forma independente (timers separados).
[ ] Quando madura, a árvore permanece em "ripe" sem avançar/regredir (aguarda Sprint 3).
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| S2-02 (plantar) | Recebe a `CacaoTree` em "seedling" para iniciar o ciclo | Pré-requisito |
| S2-04 (HUD/indicador) | Indicador sobre o Plot reflete planted/growing/ripe | Depende desta task |
| Sprint 3 (colheita) | Colhe quando `plot.state == "ripe"`; depois reseta para empty | Sem ação agora |

---

## Saída esperada

```
sprint_2/REPORT_03.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_2/REPORT_03.md` — relatório desta task (gerado ao finalizar)
- `sprint_2/SPRINT_2_PLAN.md` — especificação resumida (TASK_03)
- `sprint_2/TASK_02_acao_plantar.md` — origem da `CacaoTree`
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.2, 3.3, 3.4, 7 (glossário Crescimento)
- `CLAUDE.md` — instruções de operação e convenções
