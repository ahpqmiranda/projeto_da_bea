# TASK_02 — S4-02 — Estação de fermentação e secagem (timer)

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S4-02 |
| Ciclo / Sprint | 4 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 3 concluída; TASK_01 (S4-01) concluída — sistema de transporte com `CarryItem`/`Player.carrying` funcionando |
| Estimativa | ~5h |

---

## Objetivo

Criar o padrão de estação `ProcessingStation` (em `core/processing.py`) e a primeira estação
concreta `StationDry`, que recebe `raw_beans` (sementes cruas), executa um timer com feedback de
**fermentação + secagem** e produz `dried_beans` (sementes fermentadas/secas) prontas
para serem pegas e transportadas à próxima estação.

---

## Contexto — por que esta task existe

Fermentação (5–7 dias) e secagem ao sol são etapas reais e indispensáveis da produção de cacau:
sem elas, as sementes não desenvolvem sabor nem deixam de apodrecer. No jogo, agrupamos as duas
em `StationDry` para manter o ritmo jogável sem perder o valor educativo. Esta é a primeira
estação de processamento da cadeia da Sprint 4 e estabelece o **padrão comum de estação**
(`ProcessingStation`) que as TASK_03 e TASK_04 vão reusar.

---

## Regra inviolável desta task

> **Implementar o padrão `ProcessingStation` e apenas a `StationDry` (raw_beans → dried_beans).**
> Não criar `StationRoast` nem `StationMold`. Reusar o sistema de transporte da TASK_01 sem
> alterá-lo. Manter o valor educativo: o feedback deve remeter a fermentação e secagem.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md   — seções 2 (etapas 5-6: fermentação/secagem), 3.2, 3.3, 3.4, 8
CLAUDE.md                   — convenções, glossário (Fermentação+Secagem → StationDry)
sprint_4/SPRINT_4_PLAN.md   — especificação da TASK_02 e "padrão comum às estações"
sprint_4/TASK_01_transporte_itens.md — como funcionam CarryItem e Player.carrying
src/chocolate_factory/core/carry.py          — sistema de transporte (pickup/drop) da TASK_01
src/chocolate_factory/entities/station.py    — StationBreak: referência do padrão de estação (Sprint 3)
src/chocolate_factory/core/inventory.py      — dataclass Inventory (contadores globais, Sprint 3)
src/chocolate_factory/core/interactable.py   — proximidade Player + tecla de ação (Sprint 1)
src/chocolate_factory/scenes/game_scene.py   — camadas "Objects" e "UI"
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar a classe-base ProcessingStation em core/processing.py com parâmetros
   input_type, output_type, duration e estados idle/busy/done. Concentra a lógica
   comum (depositar input → busy → timer com dt → done → output disponível) para ser
   reusada pelas três estações da sprint.

2. Criar a classe StationDry em entities/station.py (junto da StationBreak da Sprint 3),
   herdando/usando ProcessingStation, e adicioná-la à camada "Objects" da GameScene.
   - Superfícies/estados: "idle" (livre), "working" (fermentando/secando), "done" (output pronto)
     trocados conforme self.busy/self.done.
   - Atributos: self.busy (bool, False), self.timer (float, 0.0, acumulado com dt em segundos),
     self.output (string, "none").
   - Usar core/interactable.py (proximidade Player + tecla de ação).

3. Definir a duração do processamento DRY_DURATION (~8s) — valor de tempo de jogo,
   representando de forma comprimida os dias reais de fermentação + secagem.
   Documentar o valor escolhido no REPORT.

4. DEPOSITAR INPUT (reusar padrão da TASK_01 / core/carry.py):
   - Condição: Player próximo de StationDry E Player.carrying == "raw_beans"
     E self.busy == False E tecla de interação (pygame.K_e) pressionada.
   - Ação: consumir o item carregado (Player.carrying = "none", ocultar CarryItem);
     self.busy = True; self.timer = 0.0; estado para "working".

5. PROCESSAR (timer):
   - Enquanto self.busy == True: incrementar self.timer com dt (delta-time em segundos)
     e exibir feedback de progresso (barra/estado "working").

6. CONCLUIR:
   - Condição: self.busy == True E self.timer >= DRY_DURATION.
   - Ação: self.busy = False; self.output = "dried_beans";
     estado para "done"; sinalizar output pronto (feedback de conclusão).

7. PEGAR OUTPUT (reusar padrão da TASK_01):
   - Quando o jogador pega o output "dried_beans", a StationDry volta para "idle",
     self.output = "none", e Player passa a carregar "dried_beans".
   - Incrementar inventory.dried_beans (dataclass Inventory de core/inventory.py)
     e/ou o HUD conforme o padrão de inventário.

8. FEEDBACK de progresso e conclusão:
   - Barra de progresso desenhada acima do sprite (retângulo timer/DRY_DURATION)
     OU estado "working" perceptível.
   - Indicação visual clara de "pronto" quando o output está disponível.

9. Adicionar/ajustar testes em tests/ para a lógica pura de ProcessingStation
   (transição idle→busy→done por dt, output gerado, não aceitar input incompatível).
```

---

## O que NÃO fazer nesta task

```
- NÃO criar StationRoast (S4-03) nem StationMold (S4-04).
- NÃO alterar core/carry.py nem a lógica de transporte da TASK_01.
- NÃO permitir aceitar input com tipo diferente de "raw_beans".
- NÃO permitir iniciar novo processamento enquanto busy == True.
- NÃO adicionar venda/dinheiro/expansão (Sprint 5).
- NÃO usar dias reais; usar duração de jogo comprimida (representativa) via dt.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] Com "raw_beans" carregado, depositar em StationDry consome o item (Player.carrying == "none").
[ ] Ao depositar, self.busy == True e o estado muda para "working".
[ ] Há feedback de progresso visível durante o timer (barra ou estado).
[ ] Ao fim de DRY_DURATION, self.busy == False e há feedback claro de conclusão ("done").
[ ] Não é possível depositar novo input enquanto a estação está busy.
[ ] O jogador consegue pegar o output como CarryItem "dried_beans".
[ ] inventory.dried_beans reflete a produção.
[ ] A estação não trava: aceita um novo ciclo após o output ser coletado.
[ ] Lógica concentrada em core/processing.py + entities/station.py; nomes conforme convenção (StationDry, busy, etc.).
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S4-01 transporte | Consome `CarryItem`/`Player.carrying` | Nenhuma — reuso |
| S4-03 `StationRoast` | Recebe `dried_beans` produzidos aqui; reusa `ProcessingStation` | Consumir `Player.carrying == "dried_beans"` |

---

## Saída esperada

```
sprint_4/REPORT_02.md    ← gerado ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_4/REPORT_02.md` — relatório desta task (gerado ao finalizar)
- `sprint_4/SPRINT_4_PLAN.md` — TASK_02 e "padrão comum às estações"
- `PLANO_DE_IMPLEMENTACAO.md` seções 2 (etapas 5-6), 3.3, 3.4, 8
- `CLAUDE.md` — glossário (Fermentação+Secagem → `StationDry`)
