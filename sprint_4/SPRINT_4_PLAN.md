# Sprint 4 — Processamento até chocolate

> Leia `PLANO_DE_IMPLEMENTACAO.md` e `CLAUDE.md` antes de iniciar.

## Objetivo da sprint
Implementar o **núcleo industrial** do jogo: as estações que transformam as sementes cruas
em barra de chocolate, replicando as etapas reais de **fermentação/secagem**, **torra/moagem**
e **conchagem/temperagem/moldagem**. O jogador transporta ativamente os itens entre estações.

## Entrega principal
Cadeia de processamento jogável: `raw_beans` → (fermentar/secar) `dried_beans` →
(torrar/moer) `roasted_mass` → (conchar/temperar/moldar) `chocolate`, com transporte
manual entre estações e timers/feedback visual em cada uma.

## Pré-requisitos
Sprint 3 concluída (existe `raw_beans` no inventário e a estação de quebra `StationBreak` funciona).

## Tasks
| Task | Título | Prioridade |
|------|--------|-----------|
| TASK_01 | Sistema de carregar/transportar itens entre estações | P1 |
| TASK_02 | Estação de fermentação e secagem (timer) | P1 |
| TASK_03 | Estação de torra e moagem (timer) | P1 |
| TASK_04 | Estação de conchagem, temperagem e moldagem → barra de chocolate | P1 |

## Especificação resumida de cada task

### TASK_01 — Carregar/transportar itens
- Mecânica "pegar/soltar": ao interagir com uma estação concluída, o jogador **pega** o output
  (sprite `CarryItem` visível sobre o personagem) e o **leva** até a próxima estação para depositar.
- `Player.carrying` controla o tipo de item carregado; visual do `CarryItem` muda conforme o tipo.
- Impedir pegar um segundo item enquanto já carrega um (ou definir capacidade).

### TASK_02 — Estação de fermentação e secagem
- Criar a classe-base `ProcessingStation` (em `core/processing.py`) e a estação `StationDry`.
  Depositar `raw_beans` → estação fica `busy`, timer roda, feedback de fermentação/secagem →
  gera `dried_beans`. Representa as etapas reais de fermentação (5-7 dias) e secagem ao sol,
  agrupadas.
- Feedback de progresso (barra/estado) e de conclusão.

### TASK_03 — Estação de torra e moagem
- Criar `StationRoast`. Depositar `dried_beans` → timer/feedback de torra e moagem →
  gera `roasted_mass` (massa/líquor de cacau). Representa torrefação + moagem.
- Mesmo padrão `busy`/timer/output (reusa `ProcessingStation`) da estação anterior.

### TASK_04 — Estação de conchagem, temperagem e moldagem
- Criar `StationMold`. Depositar `roasted_mass` → timer/feedback de conchagem +
  temperagem + moldagem → gera `chocolate` (barra pronta). Produto final do loop.
- Feedback claro de "barra de chocolate pronta".

> Padrão comum às estações (reusar via `ProcessingStation`): condição "Player próximo + tem input
> + estação livre" → consome input, `busy=True`, inicia timer; ao fim do timer → `busy=False`,
> gera output, jogador pode pegar o output.

## Critérios de aceitação da sprint
- [ ] O jogador transporta itens entre estações (pegar/soltar com `CarryItem` visível).
- [ ] `StationDry` converte `raw_beans` → `dried_beans` com timer e feedback.
- [ ] `StationRoast` converte `dried_beans` → `roasted_mass`.
- [ ] `StationMold` converte `roasted_mass` → `chocolate` (barra pronta).
- [ ] A cadeia completa funciona de ponta a ponta sem travar estações.
- [ ] `uv run chocolate-factory` abre e roda sem traceback no console.
- [ ] `uv run pytest` passa.
