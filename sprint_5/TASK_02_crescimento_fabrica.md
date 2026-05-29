# TASK_02 — S5-02 — Crescimento da fábrica: desbloquear estações e expandir área

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S5-02 |
| Ciclo / Sprint | 5 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 4 concluída; **TASK_01 (S5-01)** concluída (existe `inventory.money` e venda no `Market`) |
| Estimativa | ~5h |

---

## Objetivo

Permitir que o jogador gaste `inventory.money` para fazer a fábrica crescer: desbloquear
estações adicionais (duplicar a capacidade de processamento), liberar novos canteiros e/ou
expandir a área isométrica jogável, com a fábrica mudando visualmente conforme evolui.

---

## Contexto — por que esta task existe

Com a economia da TASK_01, o jogador acumula `inventory.money` mas não tem onde investi-lo. O pilar
"Progressão" do projeto (PLANO_DE_IMPLEMENTACAO.md seção 1.1) pede que a fábrica cresça
conforme a produção e a venda evoluem. Esta task fecha o loop econômico — vender gera
dinheiro, dinheiro compra expansão, expansão aumenta a produção — e dá a sensação de
"crescimento da fábrica" central ao tema do jogo.

---

## Regra inviolável desta task

> **Implementar apenas o escopo descrito.** Entregar gastar `inventory.money` para expandir a fábrica
> (estações / canteiros / área) com mudança visual. NÃO reescrever a economia da TASK_01
> nem criar o tutorial/menu inicial (TASK_03). Recurso novo = task nova.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md       — pilar "Progressão" (1.1), estado/dados (3.3), objetos (3.2)
CLAUDE.md                       — convenções de nomenclatura e regras invioláveis
sprint_5/SPRINT_5_PLAN.md       — especificação resumida da TASK_02
sprint_5/TASK_01_dinheiro_venda.md — entender money e a interação de venda já criadas
src/chocolate_factory/scenes/game_scene.py — camadas, instâncias de estações e canteiros existentes
core/inventory.py (inventory.money) — saldo gasto nas melhorias
entities/plot.py, entities/station.py — como canteiros e estações são instanciados/funcionam
core/processing.py              — entender capacidade/timer para duplicar capacidade
src/chocolate_factory/ui/hud.py — onde inserir o botão/menu de melhorias
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Nível da fábrica no inventário (core/inventory.py):
   - Usar/confirmar o atributo inventory.factory_level (número), iniciando em 1.

2. UI/menu de melhorias (ui/upgrade_menu.py, camada "UI"):
   - Criar um painel/menu de melhorias (ex.: ui/upgrade_menu.py) acessível por um botão no
     HUD (estética 8-bit), desenhado na camada UI.
   - Listar as melhorias compráveis com seus custos em money (custos provisórios;
     balanceamento final na TASK_04). Exemplos de itens (apenas os abaixo, sem inventar):
     a. Desbloquear estação adicional (duplicar capacidade de processamento).
     b. Liberar novos canteiros (Plot).
     c. Expandir a área isométrica jogável.
   - Abrir/fechar o painel deve pausar/retomar de forma coerente o input de gameplay
     enquanto o menu está aberto (ex.: flag de estado na GameScene, sem quebrar o controle
     do Player).

3. Lógica de compra (core/economy.py + GameScene/menu):
   - Criar a função upgrade_cost(nivel) em core/economy.py (lógica pura, testável em tests/).
   - Para cada melhoria: condição = inventory.money >= custo E botão da melhoria clicado
     (tratar pygame.MOUSEBUTTONDOWN sobre os Rects dos botões).
   - Ações: inventory.money -= custo; aplicar o efeito da melhoria; incrementar
     inventory.factory_level quando fizer sentido (ex.: marcos de expansão).
   - Impedir compra quando inventory.money < custo (feedback de "saldo insuficiente").

4. Efeito (a) — Desbloquear estação adicional / duplicar capacidade:
   - Instanciar/ativar uma estação extra OU aumentar a capacidade de processamento da
     cadeia (ex.: processar dois itens em paralelo / reduzir o gargalo), reutilizando a
     lógica de timer/capacidade existente (core/processing.py + entities/station.py da
     Sprint 4). NÃO criar tipos de estação novos fora da cadeia existente.

5. Efeito (b) — Liberar novos canteiros:
   - Tornar visíveis/ativos Plots adicionais na área já mapeada para plantio.

6. Efeito (c) — Expandir a área isométrica jogável:
   - Ampliar a área navegável (tiles de chão + limites de câmera/colisão), revelando o
     espaço onde as estações/canteiros extras são posicionados.

7. Atualização visual da fábrica:
   - A fábrica deve mudar visualmente conforme cresce (novos tiles, estações/canteiros
     visíveis, decoração), mantendo o depth sorting correto na camada "Objects".

8. HUD:
   - Exibir factory_level no HUD (ui/hud.py, camada "UI"), junto aos demais contadores.

9. Testes (tests/):
   - Adicionar testes para upgrade_cost (lógica pura): custo por nível, monotonicidade.
```

---

## O que NÃO fazer nesta task

```
- NÃO alterar o atributo money nem a interação de venda criados na TASK_01.
- NÃO criar o MainMenu nem o tutorial educativo (TASK_03).
- NÃO criar novas etapas de produção fora da cadeia existente (cacau→chocolate).
- NÃO produzir/adicionar áudio 8-bit (TASK_04).
- NÃO fazer o balanceamento final de custos (custos provisórios bastam).
- NÃO quebrar o loop existente plantar → ... → vender.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] O atributo inventory.factory_level existe e inicia em 1.
[ ] O menu de melhorias abre e fecha pelo HUD sem travar o controle do Player.
[ ] Com money suficiente, comprar uma melhoria debita money corretamente.
[ ] Com money insuficiente, a compra é bloqueada e há feedback de saldo insuficiente.
[ ] Comprar "estação adicional/capacidade" aumenta de fato a capacidade de processamento
    (testável: mais itens processados no mesmo tempo ou em paralelo).
[ ] Comprar "novos canteiros" disponibiliza Plots adicionais utilizáveis para plantio.
[ ] Comprar "expandir área" amplia a área navegável (Player anda no novo espaço).
[ ] A fábrica muda visualmente conforme cresce, com depth sorting preservado.
[ ] factory_level é exibido no HUD.
[ ] O loop completo plantar → ... → vender → expandir é jogável de ponta a ponta.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| TASK_01 (S5-01) | Consome `inventory.money` produzido pela venda | Concluir TASK_01 antes |
| TASK_03 (S5-03) | Menu de melhorias e HUD de factory_level serão polidos | Nenhuma |
| TASK_04 (S5-04) | Custos de melhoria serão balanceados; áudio adicionado | Nenhuma |

---

## Saída esperada

```
sprint_5/REPORT_02.md    ← gerado pelo Claude Code ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_5/REPORT_02.md` — relatório desta task (gerado ao finalizar)
- `sprint_5/SPRINT_5_PLAN.md` — especificação resumida da TASK_02 (S5-02)
- `sprint_5/TASK_01_dinheiro_venda.md` — pré-requisito (money + venda)
- `PLANO_DE_IMPLEMENTACAO.md` seções 1.1, 3.2 e 3.3 — progressão, objetos e estado/dados
- `CLAUDE.md` — convenções e regras invioláveis
