# TASK_01 — S4-01 — Sistema de carregar/transportar itens entre estações

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S4-01 |
| Ciclo / Sprint | 4 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 3 concluída (existe `raw_beans` no inventário e a `StationBreak` funciona) |
| Estimativa | ~6h |

---

## Objetivo

Implementar a mecânica de "pegar/soltar" que permite ao jogador **pegar** o output de uma
estação concluída, vê-lo sobre o personagem (sprite `CarryItem`) e **transportá-lo** manualmente
até a próxima estação para depositar — a base de transporte ativo de toda a cadeia da Sprint 4.

---

## Contexto — por que esta task existe

O pilar "Ativo" do jogo exige que o jogador transporte fisicamente os itens entre estações em
vez de teletransportá-los por inventário. Esta task cria a classe `CarryItem` e o atributo
`Player.carrying`, que serão consumidos por todas as estações das TASK_02 a TASK_04. Sem este
sistema, nenhuma estação de processamento da sprint pode receber input. É, portanto, o fundamento
de toda a cadeia `raw_beans → dried_beans → roasted_mass → chocolate`.

---

## Regra inviolável desta task

> **Implementar apenas o sistema de pegar/transportar/soltar e a classe `CarryItem`.**
> Não criar as estações de processamento (`StationDry`, `StationRoast`, `StationMold`) —
> são as TASK_02 a TASK_04. Não alterar a lógica da `StationBreak` da Sprint 3 além do mínimo
> necessário para que ela entregue o `raw_beans` via `CarryItem`.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

Leia/inspecione os seguintes módulos do projeto e da documentação antes de implementar:

```
PLANO_DE_IMPLEMENTACAO.md   — seções 3.2 (CarryItem) e 3.3 (Player.carrying)
CLAUDE.md                   — convenções de nomenclatura e organização do código
sprint_4/SPRINT_4_PLAN.md   — especificação da TASK_01
src/chocolate_factory/scenes/game_scene.py   — cena principal; camadas "Objects" e "UI"
src/chocolate_factory/entities/player.py     — movimento isométrico e ponto de origem do Player
src/chocolate_factory/entities/station.py    — StationBreak: como hoje sinaliza output concluído (Sprint 3)
src/chocolate_factory/core/interactable.py   — proximidade Player + tecla de ação (Sprint 1)
src/chocolate_factory/ui/hud.py              — contadores de recursos da Sprint 3
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar a classe CarryItem(pygame.sprite.Sprite) em entities/carry_item.py,
   adicionada à camada "Objects" da GameScene.
   - Imagens/superfícies trocadas conforme o tipo de conteúdo: "raw_beans", "dried_beans",
     "roasted_mass", "chocolate" (placeholders desenhados com pygame.draw aceitáveis nesta sprint).
   - Origem/âncora ajustada para aparecer sobre a cabeça/mãos do Player.
   - Iniciar o item não-visível (não adicionado ao grupo de desenho ou via flag de visibilidade).

2. Garantir o atributo self.carrying do Player (string), inicializado com "none".
   - Valores válidos: "none", "raw_beans", "dried_beans", "roasted_mass", "chocolate".

3. Criar o módulo core/carry.py para concentrar a lógica de transporte
   (pickup/follow/drop). NÃO é uma folha de eventos — é um módulo de sistema chamado
   no update(dt) da GameScene.

4. PEGAR (pickup) — em core/carry.py:
   - Condição: Player próximo de uma estação CONCLUÍDA (output disponível, busy=False com output)
     E tecla de interação (pygame.K_e) pressionada E Player.carrying == "none".
   - Ação: definir Player.carrying com o tipo do output da estação; tornar o CarryItem visível;
     trocar a superfície do CarryItem para o tipo correspondente; marcar a estação como
     "output coletado" (limpar o output da estação, output = "none").

5. TRANSPORTAR (follow) — em core/carry.py:
   - A cada update(dt), enquanto Player.carrying != "none": posicionar o CarryItem em
     player.pos + offset, respeitando a ordenação por profundidade (depth sort).

6. SOLTAR/DEPOSITAR (drop) — em core/carry.py:
   - Condição: Player próximo de uma estação que ACEITA o tipo carregado (input compatível)
     E estação livre (busy=False) E tecla de interação (pygame.K_e) pressionada E
     Player.carrying != "none".
   - Ação: a estação consome o item carregado; definir Player.carrying = "none";
     ocultar o CarryItem.
   - N/A nesta task definir o que a estação faz após receber (isso é TASK_02 a TASK_04);
     aqui apenas entregar o item e zerar o carregamento.

7. CAPACIDADE / item único:
   - Impedir pegar um segundo item enquanto Player.carrying != "none"
     (cobrir via a condição do passo 4).

8. FEEDBACK ao jogador:
   - Reusar o InteractPrompt (Sprint 1) para indicar "pegar" quando há output e
     "soltar/depositar" quando há estação compatível livre.
   - Garantir que o CarryItem seja visualmente distinto por tipo (superfície correta).

9. Integrar com a StationBreak (Sprint 3):
   - Fazer a StationBreak expor seu output raw_beans para ser pego como CarryItem ("raw_beans"),
     em vez de (ou além de) ir direto ao contador — mínimo necessário para testar o transporte.

10. Adicionar/ajustar testes em tests/ quando a lógica for pura (sem janela)
    — ex.: regras de pickup/drop (compatibilidade de tipo, item único) testáveis isoladamente.
```

---

## O que NÃO fazer nesta task

```
- NÃO criar StationDry (task S4-02), StationRoast (S4-03) nem StationMold (S4-04).
- NÃO implementar timer/busy de processamento das novas estações (tasks seguintes).
- NÃO criar o sistema de venda/dinheiro (Sprint 5).
- NÃO alterar o movimento isométrico do Player nem a ordenação por profundidade.
- NÃO adicionar tipos de CarryItem fora dos quatro listados.
- NÃO permitir carregar mais de um item por vez.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] Ao concluir a StationBreak, o jogador consegue pegar o output: CarryItem aparece sobre o Player.
[ ] A superfície do CarryItem corresponde ao tipo carregado (raw_beans).
[ ] O CarryItem segue o Player ao andar, respeitando a profundidade (passa atrás/na frente correto).
[ ] Com Player.carrying != "none", não é possível pegar um segundo item.
[ ] Ao chegar em uma estação compatível e livre, o jogador deposita o item e Player.carrying volta a "none".
[ ] O CarryItem fica oculto quando Player.carrying == "none".
[ ] O InteractPrompt indica corretamente "pegar" vs "soltar/depositar".
[ ] O loop da Sprint 3 (plantar → colher → quebrar) continua funcionando (smoke test).
[ ] Lógica de transporte concentrada em core/carry.py.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S4-02 `StationDry` | Depende deste sistema para receber `raw_beans` | Consumir `Player.carrying == "raw_beans"` |
| S4-03 `StationRoast` | Depende deste sistema para receber `dried_beans` | Consumir `Player.carrying == "dried_beans"` |
| S4-04 `StationMold` | Depende deste sistema para receber `roasted_mass` | Consumir `Player.carrying == "roasted_mass"` |

---

## Saída esperada

```
sprint_4/REPORT_01.md    ← gerado ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_4/REPORT_01.md` — relatório desta task (gerado ao finalizar)
- `sprint_4/SPRINT_4_PLAN.md` — TASK_01, especificação resumida
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.2, 3.3, 3.4 — `CarryItem`, `Player.carrying`, sistemas em `core/`
- `CLAUDE.md` — instrução de operação e convenções
