# TASK_03 — S5-03 — UI/HUD completo, menu inicial e tutorial educativo das etapas

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S5-03 |
| Ciclo / Sprint | 5 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P2 — Importante |
| Pré-requisitos | Sprint 4 concluída; recomendável após TASK_01/TASK_02 (HUD exibe `money` e `factory_level`) |
| Estimativa | ~5h |

---

## Objetivo

Entregar a camada de apresentação e o valor educativo do jogo: polir o HUD com estética
8-bit consistente, finalizar a cena `MainMenu` e construir um **tutorial educativo** que
explica cada etapa real da produção, do cacau ao chocolate.

---

## Contexto — por que esta task existe

O jogo já é jogável de ponta a ponta após as TASK_01/02, mas falta clareza e o componente
educativo, que é o valor central do relatório acadêmico (CLAUDE.md seções 1 e 4). Esta task
torna a interface legível e coesa (8-bit), oferece um ponto de entrada (`MainMenu`) e, sobretudo,
ensina ao jogador o que cada etapa do jogo representa no processo real do cacau → chocolate.

---

## Regra inviolável desta task

> **Implementar apenas o escopo descrito.** Esta task é de UI/menu/tutorial — NÃO alterar
> a lógica de gameplay/economia/expansão das tasks anteriores. **Cada etapa do tutorial
> deve mapear uma etapa real** da produção de cacau (valor educativo — CLAUDE.md seção 4).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md       — etapas reais (seção 2), estética 8-bit (seção 4), cenas (3.1)
CLAUDE.md                       — seção 7 (glossário etapa real → mecânica) e seção 4 (regras)
sprint_5/SPRINT_5_PLAN.md       — especificação resumida da TASK_03
sprint_5/TASK_01_dinheiro_venda.md — HUD de money e feedback de venda já criados
sprint_5/TASK_02_crescimento_fabrica.md — HUD de factory_level e menu de melhorias já criados
src/chocolate_factory/scenes/main_menu.py — estado atual da cena de menu inicial
src/chocolate_factory/scenes/game_scene.py (camada "UI") — contadores/HUD existentes a polir
src/chocolate_factory/ui/hud.py — fonte pixel, contadores de recursos
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. HUD completo (ui/hud.py, camada "UI" desenhada sem câmera):
   - Padronizar todos os contadores com a fonte pixel de assets/fonts/ (ou SysFont
     monospace como placeholder) e uma paleta consistente:
     seeds, pods, raw_beans, dried_beans, roasted_mass, chocolate, money, factory_level.
   - Layout legível e não sobreposto ao gameplay; ícones 8-bit por recurso quando possível.
   - Garantir que o HUD não é afetado pela câmera (camada "UI").

2. MainMenu finalizado (scenes/main_menu.py — classe MainMenu):
   - Botão "Jogar" → inicia/transiciona para a GameScene.
   - "Instruções" → tela com controles e objetivo do jogo (estética 8-bit).
   - "Créditos" → tela de créditos do projeto (faculdade/autoria).
   - Visual coeso com o restante do jogo (fonte pixel, paleta limitada, título do jogo).
   - Navegação por teclado/mouse entre as opções/telas.

3. Tutorial educativo das etapas (ui/tutorial.py — módulo/cena de telas/diálogos):
   - Criar uma sequência de telas/diálogos que explica CADA etapa real do cacau ao
     chocolate, mapeando-a à mecânica correspondente no jogo. Cobrir, na ordem
     (conforme PLANO_DE_IMPLEMENTACAO.md seção 2 e CLAUDE.md seção 7):
       1) Plantio              → plantar semente no Plot
       2) Crescimento          → estágios via timer no CacaoTree
       3) Colheita das cabaças → interagir com CacaoTree madura
       4) Quebra/extração      → StationBreak
       5) Fermentação + Secagem→ StationDry
       6) Torra + Moagem       → StationRoast
       7) Conchagem+Temperagem+Moldagem → StationMold (barra de chocolate)
       8) Venda                → Market (ganhar money)
       9) Crescimento da fábrica→ gastar money para expandir (factory_level)
   - Cada tela deve ter um texto curto e educativo explicando o que aquela etapa é
     na produção real e onde ela acontece no jogo.
   - Disparo do tutorial: ao iniciar a GameScene pela primeira vez (flag persistida —
     ex.: atributo/estado — acessível pelo MainMenu) e também acessível pelo botão
     "Instruções" do MainMenu.
   - Navegação clara entre telas (avançar/voltar/pular) por teclado/mouse usando UI 8-bit.

4. Coerência visual:
   - Reutilizar a mesma fonte pixel, paleta e estilo de botão em HUD, MainMenu e tutorial.
```

---

## O que NÃO fazer nesta task

```
- NÃO alterar a lógica de venda/money (TASK_01) nem de expansão/factory_level (TASK_02).
- NÃO criar novas mecânicas de gameplay nem novas etapas de produção.
- NÃO produzir/adicionar áudio 8-bit nem fazer balanceamento (TASK_04).
- NÃO exportar a build (TASK_04).
- NÃO inventar etapas reais fora das listadas em PLANO_DE_IMPLEMENTACAO.md seção 2.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] O HUD exibe todos os recursos + money + factory_level com fonte pixel 8-bit consistente
    e sem sobreposição prejudicial ao gameplay.
[ ] O MainMenu tem "Jogar", "Instruções" e "Créditos" funcionais.
[ ] "Jogar" leva à GameScene; "Instruções" e "Créditos" abrem suas telas e retornam.
[ ] O tutorial educativo cobre TODAS as etapas reais listadas (plantio → ... → venda →
    crescimento), cada uma mapeada à sua mecânica no jogo.
[ ] O tutorial dispara na primeira vez na GameScene e é acessível por "Instruções".
[ ] É possível navegar (avançar/voltar/pular) entre as telas do tutorial.
[ ] HUD, MainMenu e tutorial compartilham a mesma estética 8-bit (fonte/paleta/botões).
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| TASK_01/02 (S5-01/02) | Exibe seus dados (money/factory_level) no HUD | Concluir antes (recomendado) |
| TASK_04 (S5-04) | Áudio dos menus/tutorial e build incluirão estas telas | Nenhuma |

---

## Saída esperada

```
sprint_5/REPORT_03.md    ← gerado pelo Claude Code ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_5/REPORT_03.md` — relatório desta task (gerado ao finalizar)
- `sprint_5/SPRINT_5_PLAN.md` — especificação resumida da TASK_03 (S5-03)
- `PLANO_DE_IMPLEMENTACAO.md` seção 2 (etapas reais), seção 3.1 (cenas), seção 4 (estética)
- `CLAUDE.md` seção 7 — glossário etapa real → mecânica (base do tutorial educativo)
