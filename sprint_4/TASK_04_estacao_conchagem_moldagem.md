# TASK_04 — S4-04 — Estação de conchagem, temperagem e moldagem → barra de chocolate

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S4-04 |
| Ciclo / Sprint | 4 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 3 concluída; TASK_01 (S4-01) — transporte; TASK_03 (S4-03) produz `roasted_mass` |
| Estimativa | ~5h |

---

## Objetivo

Criar a estação `StationMold` que recebe `roasted_mass`, executa um timer com feedback de
**conchagem + temperagem + moldagem** e produz `chocolate` (barra pronta) — o produto final do
loop de processamento da Sprint 4, com feedback claro de "barra de chocolate pronta".

---

## Contexto — por que esta task existe

Conchagem (refino da textura e do sabor), temperagem (cristalização correta da manteiga de cacau,
que dá brilho e quebra) e moldagem (dar forma à barra) são as etapas finais reais da produção de
chocolate. Agrupadas em `StationMold`, fecham a cadeia educativa do jogo: ao fim desta task,
o jogador consegue levar uma semente crua até uma barra de chocolate, de ponta a ponta. É a
entrega que completa o objetivo central da Sprint 4.

---

## Regra inviolável desta task

> **Implementar apenas a `StationMold` (roasted_mass → chocolate).**
> Reusar o padrão `ProcessingStation` das TASK_02/03 e o sistema de transporte da TASK_01 sem alterá-los.
> Não criar venda/dinheiro/expansão (Sprint 5). Manter o valor educativo: o feedback deve remeter
> a conchagem, temperagem e moldagem, terminando em uma barra reconhecível.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md   — seções 2 (etapas 9-11: conchagem/temperagem/moldagem), 3.2, 3.3, 3.4, 8
CLAUDE.md                   — convenções, glossário (Conchagem+Temperagem+Moldagem → StationMold)
sprint_4/SPRINT_4_PLAN.md   — especificação da TASK_04 e "padrão comum às estações"
sprint_4/TASK_01_transporte_itens.md — CarryItem e Player.carrying
sprint_4/TASK_02_estacao_fermentacao_secagem.md — padrão de estação (busy/timer/output)
sprint_4/TASK_03_estacao_torra_moagem.md — padrão de estação a reusar
src/chocolate_factory/core/processing.py     — ProcessingStation (padrão a reusar)
src/chocolate_factory/entities/station.py    — StationDry / StationRoast de referência
src/chocolate_factory/core/carry.py          — sistema de transporte de referência
src/chocolate_factory/core/inventory.py      — dataclass Inventory (contadores globais)
src/chocolate_factory/scenes/game_scene.py   — camadas "Objects" e "UI"
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar a classe StationMold em entities/station.py, herdando/usando ProcessingStation
   de core/processing.py, e adicioná-la à camada "Objects" da GameScene.
   - Superfícies/estados: "idle", "working" (conchando/temperando/moldando), "done"
     trocados conforme self.busy/self.done.
   - Atributos: self.busy (bool, False), self.timer (float, 0.0, acumulado com dt),
     self.output (string, "none").
   - Usar core/interactable.py.

2. Definir a duração do processamento MOLD_DURATION (~10s) — representação comprimida
   da conchagem + temperagem + moldagem. Documentar o valor no REPORT.

3. Reusar ProcessingStation (não duplicar lógica): a StationMold é o mesmo padrão das
   estações anteriores, só mudando input_type/output_type/duração/feedback.

4. DEPOSITAR INPUT (mesmo padrão das TASK_02/03 / core/carry.py):
   - Condição: Player próximo de StationMold E Player.carrying == "roasted_mass"
     E self.busy == False E tecla de interação (pygame.K_e) pressionada.
   - Ação: consumir o item carregado (Player.carrying = "none", ocultar CarryItem);
     self.busy = True; self.timer = 0.0; estado "working".

5. PROCESSAR (timer):
   - Enquanto self.busy == True: incrementar self.timer com dt
     e exibir feedback de progresso (barra/estado "working").
   - Opcional educativo: comentar/segmentar o estado "working" nas três fases
     (conchagem → temperagem → moldagem) para reforçar o valor educativo, sem mudar o escopo.

6. CONCLUIR:
   - Condição: self.busy == True E self.timer >= MOLD_DURATION.
   - Ação: self.busy = False; self.output = "chocolate";
     estado "done"; FEEDBACK claro de "barra de chocolate pronta".

7. PEGAR OUTPUT (reusar padrão da TASK_01):
   - O jogador pega "chocolate"; StationMold volta a "idle", self.output = "none".
   - Incrementar inventory.chocolate (dataclass Inventory) e/ou HUD conforme o padrão de inventário.

8. FEEDBACK de conclusão destacado (a barra é o produto final do loop):
   - Sinal visual/sonoro de conclusão mais evidente do que nas estações intermediárias
     (ex.: brilho/ícone de barra), dentro do estilo 8-bit.

9. Adicionar/ajustar testes em tests/ para a cadeia/configuração da StationMold via
   ProcessingStation (input/output/duração) quando testável isoladamente.
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar venda da barra, dinheiro nem expansão da fábrica (Sprint 5).
- NÃO alterar core/carry.py nem a lógica das estações anteriores (TASK_01/02/03).
- NÃO aceitar input com tipo diferente de "roasted_mass".
- NÃO permitir novo processamento enquanto busy == True.
- NÃO adicionar áudio elaborado fora de um feedback simples 8-bit (polimento é Sprint 5).
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] Com "roasted_mass" carregado, depositar em StationMold consome o item.
[ ] Ao depositar, self.busy == True e o estado muda para "working".
[ ] Há feedback de progresso visível durante o timer.
[ ] Ao fim de MOLD_DURATION, self.busy == False e há feedback claro de "barra pronta".
[ ] Não é possível depositar novo input enquanto a estação está busy.
[ ] O jogador consegue pegar o output como CarryItem "chocolate".
[ ] inventory.chocolate reflete a produção.
[ ] A estação não trava: aceita um novo ciclo após o output ser coletado.
[ ] CADEIA COMPLETA de ponta a ponta funciona sem travar nenhuma estação:
    raw_beans → (Dry) dried_beans → (Roast) roasted_mass → (Mold) chocolate.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S4-03 `StationRoast` | Consome `roasted_mass` produzido lá | Nenhuma — reuso |
| Sprint 5 (venda) | `chocolate` será o item vendido no `Market` | Consumir `inventory.chocolate` |

---

## Saída esperada

```
sprint_4/REPORT_04.md    ← gerado ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_4/REPORT_04.md` — relatório desta task (gerado ao finalizar)
- `sprint_4/SPRINT_4_PLAN.md` — TASK_04 e critérios de aceitação da sprint
- `PLANO_DE_IMPLEMENTACAO.md` seções 2 (etapas 9-11), 3.3, 3.4, 8
- `CLAUDE.md` — glossário (Conchagem+Temperagem+Moldagem → `StationMold`)
