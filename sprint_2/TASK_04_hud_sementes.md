# TASK_04 — S2-04 — HUD de sementes + indicador de estado do canteiro

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S2-04 |
| Ciclo / Sprint | 2 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P2 — Importante |
| Pré-requisitos | Sprint 1 concluída + **S2-01, S2-02 e S2-03 concluídas** (`Plot`/`self.state`, `inventory.seeds`, plantio e crescimento por estágios funcionando). |
| Estimativa | ~2,5h |

---

## Objetivo

Adicionar à interface: (1) um HUD na camada UI que mostra o estoque atual de
`inventory.seeds` sempre atualizado, e (2) um indicador visual sobre cada `Plot`
(ícone/cor) que sinaliza o estado atual do canteiro (plantado / crescendo / maduro),
dando leitura imediata do progresso ao jogador.

---

## Contexto — por que esta task existe

O jogador precisa saber quantas sementes tem (para decidir plantar) e em que fase está
cada canteiro (especialmente quando está "maduro" e pronto para colher na Sprint 3).
Esta task fecha o feedback visual da Sprint 2, reforçando o valor educativo de acompanhar
o ciclo plantio → crescimento.

---

## Regra inviolável desta task

> **Implementar apenas o HUD de sementes e o indicador de estado do Plot.**
> NÃO alterar a lógica de plantio (S2-02) nem a de crescimento (S2-03) — apenas LER
> `inventory.seeds` e `plot.state` para exibir. Esta é uma camada de apresentação (UI).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md  — seções 3.1 (camada UI), 3.2 (Hud), 3.3 (seeds, Plot.state)
CLAUDE.md                  — convenções, fonte pixel para HUD, feedback visual
sprint_2/SPRINT_2_PLAN.md  — especificação resumida da TASK_04
sprint_2/TASK_02_acao_plantar.md — onde inventory.seeds é definido/consumido
sprint_2/TASK_03_crescimento_estagios.md — quando plot.state muda para growing/ripe
```

Em Python, abrir e inspecionar:
```
src/chocolate_factory/scenes/game_scene.py   — camada UI já desenhada por último na Sprint 1
src/chocolate_factory/entities/plot.py       — atributo self.state
src/chocolate_factory/core/inventory.py      — Inventory.seeds (estoque de sementes)
src/chocolate_factory/ui/hud.py              — HUD (criar/usar aqui)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. HUD de sementes (camada UI):
   - Criar classe/funções em ui/hud.py que desenham o texto na camada UI
     (a camada UI é desenhada por último, sem deslocamento de câmera — verificar Sprint 1).
   - Posicionar em um canto (ex.: superior esquerdo), com fonte estilo pixel 8-bit
     (carregada de assets/fonts/ ou SysFont monospace como placeholder).
   - (Opcional) ícone de semente ao lado do número, estética 8-bit.
   - Atualizar no draw/update lendo `inventory.seeds`, montando o texto com f-string Python:
       f"Sementes: {inventory.seeds}"

2. Indicador de estado sobre o `Plot`:
   - Criar um pequeno sprite/desenho posicionado acima do `Plot` (offset Y negativo),
     com cor/ícone conforme `plot.state`.
   - Definir um visual distinto por estado (ícone e/ou cor):
       empty   -> sem indicador (ou ícone neutro discreto)
       planted -> indicador "plantado" (ex.: broto/cor verde-claro)
       growing -> indicador "crescendo" (ex.: cor amarela / relógio)
       ripe    -> indicador "maduro/pronto" (ex.: cor verde forte / ícone de colheita)
   - Sincronizar a cada frame (ou ao mudar o estado): posicionar o indicador sobre o `Plot`
     correspondente e ajustar seu ícone/cor conforme `plot.state`.
   - Garantir 1 indicador por `Plot` e que ele acompanhe a posição do canteiro.

3. Coerência visual:
   - O indicador deve respeitar a profundidade/offset quando na camada `Objects` (ficar acima
     do canteiro/árvore sem ser ocultado de forma confusa) — ajustar ordem de desenho / offset Y.
```

---

## O que NÃO fazer nesta task

```
- NÃO alterar o consumo de `inventory.seeds` nem a regra de bloqueio (S2-02) — apenas exibir.
- NÃO alterar os timers/transições de crescimento (S2-03) — apenas ler `plot.state`.
- NÃO criar HUD de outros recursos (pods, money, etc.) — fora do escopo da Sprint 2.
- NÃO adicionar botões/menu de UI além do contador de sementes e do indicador de estado.
- NÃO alterar movimento, câmera ou depth sorting da Sprint 1.
```

---

## Critérios de aceitação (verificáveis rodando `uv run chocolate-factory`)

```
[ ] Há um contador de `inventory.seeds` visível na camada `UI`, fixo na tela (não se move com a câmera).
[ ] Ao plantar (S2-02), o contador do HUD diminui imediatamente e bate com o valor real de `inventory.seeds`.
[ ] Cada `Plot` exibe um indicador de estado coerente com `plot.state`:
    - planted, growing e ripe têm aparências/cores claramente distintas;
    - "empty" não mostra indicador de progresso (ou mostra um neutro discreto).
[ ] Ao longo do crescimento (S2-03), o indicador de um canteiro muda planted→growing→ripe
    em sincronia com o `state`.
[ ] Com vários canteiros, cada indicador reflete o estado do seu próprio `Plot`.
[ ] O HUD usa fonte estilo pixel e estética 8-bit coerente com o jogo.
[ ] `uv run chocolate-factory` abre e roda sem traceback no console; o loop da Sprint 2 continua funcional.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| S2-02 (plantar) | HUD lê o `inventory.seeds` consumido | Pré-requisito |
| S2-03 (crescimento) | Indicador lê `plot.state` | Pré-requisito |
| Sprint 3 (colheita) | Indicador "ripe" sinaliza canteiro pronto para colher; HUD será expandido | Sem ação agora |

---

## Saída esperada

```
sprint_2/REPORT_04.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_2/REPORT_04.md` — relatório desta task (gerado ao finalizar)
- `sprint_2/SPRINT_2_PLAN.md` — especificação resumida (TASK_04)
- `sprint_2/TASK_02_acao_plantar.md` e `sprint_2/TASK_03_crescimento_estagios.md` — fontes de `inventory.seeds` e `plot.state`
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.1, 3.2, 3.3, 4 (estética 8-bit / fonte pixel)
- `CLAUDE.md` — instruções de operação e convenções
