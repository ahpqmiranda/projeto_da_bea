# TASK_04 — S5-04 — Balanceamento, áudio 8-bit, testes e exportação (web) + relatório

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S5-04 |
| Ciclo / Sprint | 5 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 4 concluída; TASK_01, TASK_02 e TASK_03 da Sprint 5 concluídas |
| Estimativa | ~6h |

---

## Objetivo

Finalizar o jogo para entrega: balancear tempos/taxas/preços/custos para um ritmo agradável,
adicionar áudio/efeitos 8-bit e música de fundo, testar o loop completo corrigindo bugs,
**exportar a build web (pygbag)** e gerar o **relatório final** mapeando cada etapa real da
produção às mecânicas do jogo (valor central do relatório acadêmico).

---

## Contexto — por que esta task existe

Após TASK_01–03 o jogo tem todas as mecânicas, UI e tutorial, mas precisa de polimento final
para ser entregável: números equilibrados, trilha/efeitos sonoros, ausência de bugs bloqueantes,
um artefato distribuível (web) e a documentação que conecta o jogo às etapas reais do cacau →
chocolate — o entregável que sustenta o relatório de faculdade.

---

## Regra inviolável desta task

> **Implementar apenas o escopo descrito.** Esta é a task de polimento/entrega: balancear,
> sonorizar, testar/corrigir, exportar e documentar. NÃO adicionar novas mecânicas ou etapas.
> Correções de bug são permitidas; **features novas = task nova**.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md       — visão, etapas reais (seção 2), critérios globais (seção 6)
CLAUDE.md                       — seção 6 (template de REPORT) e seção 7 (glossário etapa→mecânica)
sprint_5/SPRINT_5_PLAN.md       — especificação resumida da TASK_04 e critérios da sprint
sprint_5/TASK_01_dinheiro_venda.md     — PRECO_BARRA e venda (money) a balancear
sprint_5/TASK_02_crescimento_fabrica.md— custos de melhoria (upgrade_cost) e factory_level a balancear
sprint_5/TASK_03_ui_menu_tutorial.md   — HUD, MainMenu e tutorial a sonorizar/testar
src/chocolate_factory/settings.py + core/economy.py — constantes (durations, taxas, preços, custos)
core/inventory.py (seeds..money) — fluxo de recursos do loop completo
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Balanceamento (constantes em settings.py / core/economy.py):
   - Ajustar tempos das estações (durations de fermentação/secagem, torra/moagem, moldagem),
     sempre acumulando tempo via dt.
   - Ajustar taxas de conversão entre recursos (pods→raw_beans→dried_beans→roasted_mass→chocolate).
   - Ajustar PRECO_BARRA (venda, TASK_01) e os custos de upgrade_cost (TASK_02) para um ritmo
     em que o jogador progride sem esperas excessivas nem dinheiro trivial.
   - Documentar os valores finais escolhidos (entram no relatório).

2. Áudio 8-bit:
   - Adicionar música de fundo (chiptune/8-bit) na GameScene e no MainMenu.
   - Adicionar efeitos sonoros 8-bit para ações-chave: plantar, colher, processar em estação,
     vender (feedback da TASK_01), comprar melhoria (TASK_02) e cliques de menu (TASK_03).
   - Garantir volume coerente e que o áudio não estoura/sobrepõe de forma incômoda.

3. Testes do loop completo:
   - Rodar `uv run chocolate-factory` e jogar o ciclo de ponta a ponta (plantar → ... →
     moldar → vender → expandir).
   - Rodar `uv run pytest` (lógica pura de economia/processamento/inventário).
   - Registrar bugs encontrados; corrigir os bloqueantes e os de impacto no loop.
   - Verificar depth sorting, prompts de interação, HUD, menu de melhorias e tutorial.

4. Exportação web com pygbag (build de entrega):
   - Rodar `uvx pygbag src/chocolate_factory`, gerando a build em build/web/.
   - Verificar que a build roda no navegador (abrir o index.html de build/web/) com o loop
     completo funcional e o áudio tocando.
   - Salvar/organizar o artefato exportado (pasta build/web/) para entrega.

5. Relatório final (mapa etapa real → mecânica):
   - No próprio REPORT_04.md (ou em seção dedicada dele), produzir o mapeamento completo
     de cada ETAPA REAL da produção de cacau → chocolate para a MECÂNICA correspondente
     no jogo (citando as classes Python), com base em PLANO_DE_IMPLEMENTACAO.md seção 2 e
     CLAUDE.md seção 7. Cobrir:
       Plantio, Crescimento, Colheita, Quebra/extração, Fermentação, Secagem, Torra,
       Moagem, Conchagem, Temperagem, Moldagem, Venda e Crescimento da fábrica.
   - Incluir os valores finais de balanceamento e instruções de como rodar a build pygbag
     (uvx pygbag src/chocolate_factory + abrir build/web/index.html no navegador).
```

---

## O que NÃO fazer nesta task

```
- NÃO adicionar novas mecânicas, estações ou etapas de produção.
- NÃO redesenhar UI/menu/tutorial além de correções de bug (escopo da TASK_03).
- NÃO alterar a estrutura econômica (apenas ajustar números de preço/custo/tempo).
- NÃO ignorar bugs bloqueantes do loop completo.
- NÃO inventar etapas reais fora das listadas no PLANO_DE_IMPLEMENTACAO.md seção 2.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` (e na build web via pygbag, no
navegador) antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` roda o loop completo sem bugs bloqueantes e sem traceback no console.
[ ] `uv run pytest` passa.
[ ] Tempos, taxas, PRECO_BARRA e custos de upgrade estão balanceados (ritmo agradável);
    os valores finais estão documentados.
[ ] Há música de fundo na GameScene e no MainMenu.
[ ] Há efeitos sonoros 8-bit para plantar, colher, processar, vender, comprar melhoria e menu.
[ ] A build web foi exportada com pygbag (uvx pygbag src/chocolate_factory → build/web/).
[ ] A build web abre e roda no navegador (build/web/index.html) com o loop completo funcional
    e áudio tocando.
[ ] O relatório final mapeia TODAS as etapas reais → mecânicas (cacau ao chocolate + venda
    + crescimento da fábrica).
[ ] O relatório inclui valores de balanceamento e instruções de execução da build.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| TASK_01/02/03 (S5-*) | Esta task balanceia, sonoriza e testa o que elas entregaram | Concluir todas antes |
| Entrega/relatório acadêmico | Produz a build web (pygbag) e o mapa etapa real → mecânica | Nenhuma |

---

## Saída esperada

```
sprint_5/REPORT_04.md    ← gerado pelo Claude Code ao finalizar (inclui o mapa etapa→mecânica
                            e instruções da build web/pygbag)
+ artefato da build web exportada (pasta build/web/ do pygbag)
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_5/REPORT_04.md` — relatório final desta task (gerado ao finalizar)
- `sprint_5/SPRINT_5_PLAN.md` — especificação resumida da TASK_04 (S5-04) e critérios da sprint
- `PLANO_DE_IMPLEMENTACAO.md` seção 2 (etapas reais) e seção 6 (critérios globais de qualidade)
- `CLAUDE.md` seção 6 (template de relatório) e seção 7 (glossário etapa real → mecânica)
