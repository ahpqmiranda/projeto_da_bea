# TASK_03 — S4-03 — Estação de torra e moagem (timer)

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S4-03 |
| Ciclo / Sprint | 4 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 3 concluída; TASK_01 (S4-01) concluída — sistema de transporte; TASK_02 (S4-02) cria `ProcessingStation` e produz `dried_beans` |
| Estimativa | ~4h |

---

## Objetivo

Criar a estação `StationRoast` que recebe `dried_beans`, executa um timer com feedback de
**torra (torrefação) + moagem** e produz `roasted_mass` (massa/líquor de cacau), pronta para ser
transportada à estação de conchagem/moldagem.

---

## Contexto — por que esta task existe

A torra desenvolve o aroma e sabor das sementes secas; a moagem transforma os nibs torrados em
massa/líquor de cacau. São etapas reais e sequenciais, agrupadas aqui em `StationRoast` para
manter o jogo jogável. Esta é a segunda estação de processamento e segue exatamente o **padrão
comum de estação** (`ProcessingStation`) estabelecido na TASK_02 (apenas mudam input/output,
duração e feedback).

---

## Regra inviolável desta task

> **Implementar apenas a `StationRoast` (dried_beans → roasted_mass).**
> Reusar o padrão `ProcessingStation` da TASK_02 e o sistema de transporte da TASK_01 sem alterá-los.
> Não criar `StationMold`. Manter o valor educativo: o feedback deve remeter a torra e moagem.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md   — seções 2 (etapas 7-8: torra/moagem), 3.2, 3.3, 3.4, 8
CLAUDE.md                   — convenções, glossário (Torra+Moagem → StationRoast)
sprint_4/SPRINT_4_PLAN.md   — especificação da TASK_03 e "padrão comum às estações"
sprint_4/TASK_01_transporte_itens.md — CarryItem e Player.carrying
sprint_4/TASK_02_estacao_fermentacao_secagem.md — padrão de estação a reusar (busy/timer/output)
src/chocolate_factory/core/processing.py     — ProcessingStation (padrão a reusar)
src/chocolate_factory/entities/station.py    — StationDry / StationBreak de referência
src/chocolate_factory/core/carry.py          — sistema de transporte de referência
src/chocolate_factory/core/inventory.py      — dataclass Inventory (contadores globais)
src/chocolate_factory/scenes/game_scene.py   — camadas "Objects" e "UI"
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar a classe StationRoast em entities/station.py, herdando/usando ProcessingStation
   de core/processing.py, e adicioná-la à camada "Objects" da GameScene.
   - Superfícies/estados: "idle", "working" (torrando/moendo), "done" trocados conforme self.busy/self.done.
   - Atributos: self.busy (bool, False), self.timer (float, 0.0, acumulado com dt),
     self.output (string, "none").
   - Usar core/interactable.py.

2. Definir a duração do processamento ROAST_DURATION (~8s) — representação comprimida
   da torrefação + moagem. Documentar o valor no REPORT.

3. Reusar ProcessingStation (não duplicar lógica): a StationRoast é o mesmo padrão da
   StationDry, só mudando input_type/output_type/duração/feedback.

4. DEPOSITAR INPUT (mesmo padrão da TASK_02 / core/carry.py):
   - Condição: Player próximo de StationRoast E Player.carrying == "dried_beans"
     E self.busy == False E tecla de interação (pygame.K_e) pressionada.
   - Ação: consumir o item carregado (Player.carrying = "none", ocultar CarryItem);
     self.busy = True; self.timer = 0.0; estado "working".

5. PROCESSAR (timer):
   - Enquanto self.busy == True: incrementar self.timer com dt
     e exibir feedback de progresso (barra/estado "working").

6. CONCLUIR:
   - Condição: self.busy == True E self.timer >= ROAST_DURATION.
   - Ação: self.busy = False; self.output = "roasted_mass";
     estado "done"; feedback de conclusão.

7. PEGAR OUTPUT (reusar padrão da TASK_01):
   - O jogador pega "roasted_mass"; StationRoast volta a "idle", self.output = "none".
   - Incrementar inventory.roasted_mass (dataclass Inventory) e/ou HUD conforme o padrão de inventário.

8. FEEDBACK de progresso e conclusão (barra acima do sprite/estado + sinal de "pronto").

9. Adicionar/ajustar testes em tests/ se a configuração da StationRoast (input/output/duração)
   for testável isoladamente via ProcessingStation.
```

---

## O que NÃO fazer nesta task

```
- NÃO criar StationMold (S4-04).
- NÃO alterar core/carry.py nem a lógica de transporte da TASK_01.
- NÃO alterar a StationDry da TASK_02.
- NÃO aceitar input com tipo diferente de "dried_beans".
- NÃO permitir novo processamento enquanto busy == True.
- NÃO adicionar venda/dinheiro/expansão (Sprint 5).
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] Com "dried_beans" carregado, depositar em StationRoast consome o item.
[ ] Ao depositar, self.busy == True e o estado muda para "working".
[ ] Há feedback de progresso visível durante o timer.
[ ] Ao fim de ROAST_DURATION, self.busy == False e há feedback claro de conclusão.
[ ] Não é possível depositar novo input enquanto a estação está busy.
[ ] O jogador consegue pegar o output como CarryItem "roasted_mass".
[ ] inventory.roasted_mass reflete a produção.
[ ] A estação não trava: aceita um novo ciclo após o output ser coletado.
[ ] A cadeia parcial funciona: raw_beans → (Dry) dried_beans → (Roast) roasted_mass.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S4-02 `StationDry` | Consome `dried_beans` produzidos lá | Nenhuma — reuso |
| S4-04 `StationMold` | Recebe `roasted_mass` produzido aqui; reusa `ProcessingStation` | Consumir `Player.carrying == "roasted_mass"` |

---

## Saída esperada

```
sprint_4/REPORT_03.md    ← gerado ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_4/REPORT_03.md` — relatório desta task (gerado ao finalizar)
- `sprint_4/SPRINT_4_PLAN.md` — TASK_03 e "padrão comum às estações"
- `PLANO_DE_IMPLEMENTACAO.md` seções 2 (etapas 7-8), 3.3, 3.4, 8
- `CLAUDE.md` — glossário (Torra+Moagem → `StationRoast`)
