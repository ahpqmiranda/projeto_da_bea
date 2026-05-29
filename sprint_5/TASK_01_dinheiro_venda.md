# TASK_01 — S5-01 — Dinheiro + venda de chocolate no mercado

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S5-01 |
| Ciclo / Sprint | 5 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 4 concluída (existe `inventory.chocolate` produzível pela cadeia de estações) |
| Estimativa | ~4h |

---

## Objetivo

Fechar a ponta econômica do loop: permitir que o jogador leve as barras de chocolate
produzidas até o `Market`, venda-as por um preço definido e receba `money`, com feedback
visual claro da venda.

---

## Contexto — por que esta task existe

Ao fim da Sprint 4 o jogador já produz `chocolate` percorrendo toda a cadeia (plantar →
colher → processar → moldar), mas o produto final não tem destino: não há como convertê-lo
em valor. Esta task introduz a economia mínima (`inventory.money` + `Market`), transformando a
produção em progresso e habilitando a TASK_02 (gastar dinheiro para expandir a fábrica).
Representa a etapa real de **Venda** do glossário (CLAUDE.md seção 7).

---

## Regra inviolável desta task

> **Implementar apenas o escopo descrito.** Esta task entrega vender `chocolate` por `money`.
> NÃO implementar expansão/melhorias da fábrica (isso é a TASK_02). Recurso novo = task nova.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md       — visão, loop de gameplay e estado/dados do jogo (seção 3.3)
CLAUDE.md                       — convenções de nomenclatura e glossário etapa→mecânica
sprint_5/SPRINT_5_PLAN.md       — especificação resumida da TASK_01
src/chocolate_factory/scenes/game_scene.py — entender camadas Ground/Objects/UI já existentes
core/inventory.py (inventory.chocolate) — como é incrementado pela StationMold (Sprint 4)
core/interactable.py            — como Player detecta proximidade + tecla de ação (Sprint 1)
Player.carrying (atributo)      — como o transporte de itens funciona (Sprint 4)
src/chocolate_factory/ui/hud.py — como os contadores de recurso são exibidos
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Dinheiro no inventário (core/inventory.py):
   - Usar/confirmar o atributo inventory.money (dataclass Inventory, criada na Sprint 3),
     iniciando em 0.

2. Função de economia pura (core/economy.py):
   - Criar a função sell_price(item, qtd) que calcula o ganho da venda.
   - Definir a constante PRECO_BARRA (ex.: 10; valor provisório, balanceado na TASK_04),
     usada por sell_price.
   - Esta lógica é PURA (sem janela) e DEVE ter testes em tests/ (ver passo 7).

3. Classe Market (entities/market.py):
   - Criar a classe Market(pygame.sprite.Sprite) (balcão de venda) com estética 8-bit
     isométrica e sombra simples, conforme demais estações.
   - Posicionar uma instância de Market na camada "Objects" da GameScene.
   - Garantir que Market participa da ordenação por profundidade (depth sort por y).

4. Interação de venda (entities/market.py + GameScene):
   - Condição: Player próximo de Market (usar core/interactable.py existente)
     E tecla de ação pressionada (E = pygame.K_e) E inventory.chocolate > 0.
   - Ações da venda:
     a. ganho = economy.sell_price("chocolate", inventory.chocolate).
     b. inventory.money += ganho.
     c. inventory.chocolate = 0 (zerar o estoque vendido).
   - Garantir que a venda só ocorre quando há chocolate (inventory.chocolate > 0), evitando
     vendas vazias.

5. Prompt de interação no Market:
   - Exibir o InteractPrompt ("aperte E para vender") quando o Player estiver próximo
     do Market e tiver inventory.chocolate > 0; ocultar caso contrário.

6. HUD de dinheiro (ui/hud.py):
   - Adicionar um contador de money no HUD (camada "UI"), com a fonte pixel 8-bit,
     atualizado a cada frame a partir de inventory.money. Usar f-strings para o texto.

7. Feedback visual da venda:
   - Ao vender, exibir um feedback claro: texto flutuante "+$X" desenhado sobre o Market
     e/ou uma animação curta no balcão. Reutilizar recursos 8-bit existentes.
   - (Opcional, se já houver áudio no projeto) tocar um efeito existente; o áudio
     dedicado de venda é escopo da TASK_04.

8. Testes (tests/):
   - Adicionar testes para sell_price (lógica pura): preço por barra, soma correta,
     qtd 0 → ganho 0.
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar factory_level nem menu de melhorias/expansão (TASK_02).
- NÃO criar novas estações de processamento.
- NÃO alterar a lógica de produção da StationMold ou das estações anteriores.
- NÃO criar o tutorial educativo nem o MainMenu (TASK_03).
- NÃO adicionar/produzir os assets de áudio 8-bit dedicados (TASK_04).
- NÃO fazer o balanceamento final de preços (definir um PRECO_BARRA provisório basta).
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] O atributo inventory.money existe e inicia em 0.
[ ] A classe Market existe na camada "Objects" e respeita o depth sorting (Player passa
    corretamente atrás/na frente dele).
[ ] Ao aproximar do Market sem chocolate, NÃO é possível vender (sem efeito).
[ ] Com inventory.chocolate > 0, o prompt de interação aparece no Market.
[ ] Ao interagir, inventory.chocolate vai a 0 e inventory.money aumenta no valor esperado
    (economy.sell_price com PRECO_BARRA).
[ ] O HUD mostra o valor de money atualizado em tempo real.
[ ] Há feedback visual claro da venda (ex.: "+$X" ou animação).
[ ] O loop completo plantar → ... → moldar → vender é jogável de ponta a ponta.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| TASK_02 (S5-02) | Depende desta — usa `inventory.money` para pagar expansões | Nenhuma além de concluir esta |
| TASK_03 (S5-03) | HUD de money será polido junto ao restante do HUD | Nenhuma |
| TASK_04 (S5-04) | PRECO_BARRA será balanceado; áudio de venda adicionado | Nenhuma |

---

## Saída esperada

```
sprint_5/REPORT_01.md    ← gerado pelo Claude Code ao finalizar
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_5/REPORT_01.md` — relatório desta task (gerado ao finalizar)
- `sprint_5/SPRINT_5_PLAN.md` — especificação resumida da TASK_01 (S5-01)
- `PLANO_DE_IMPLEMENTACAO.md` seções 1.2, 3.2 e 3.3 — loop, objetos e estado/dados
- `CLAUDE.md` seção 7 — glossário etapa real → mecânica (Venda → `Market`)
