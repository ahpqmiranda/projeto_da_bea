# Sprint 5 — Economia, crescimento da fábrica e build

> Leia `PLANO_DE_IMPLEMENTACAO.md` e `CLAUDE.md` antes de iniciar.

## Objetivo da sprint
Fechar o loop do jogo com **economia** (vender chocolate por dinheiro) e **crescimento
da fábrica** (desbloquear estações e expandir a área), além de **UI/tutorial educativo**,
**áudio 8-bit**, **balanceamento** e a **exportação** final para entrega/relatório.

## Entrega principal
Jogo completo e jogável de ponta a ponta: plantar → ... → moldar → **vender** → ganhar
dinheiro → **expandir a fábrica**, com HUD/menu/tutorial e build web (pygbag) exportada.

## Pré-requisitos
Sprint 4 concluída (existe `inventory.chocolate` produzível pela cadeia de estações).

## Tasks
| Task | Título | Prioridade |
|------|--------|-----------|
| TASK_01 | Dinheiro + venda de chocolate no mercado | P1 |
| TASK_02 | Crescimento da fábrica: desbloquear estações e expandir área | P1 |
| TASK_03 | UI/HUD completo, menu inicial e tutorial educativo das etapas | P2 |
| TASK_04 | Balanceamento, áudio 8-bit, testes e exportação (web) + relatório | P1 |

## Especificação resumida de cada task

### TASK_01 — Dinheiro + venda
- Usar o atributo `inventory.money` (dataclass `Inventory` em `core/inventory.py`), iniciando em 0.
  Criar a classe `Market(pygame.sprite.Sprite)` em `entities/market.py`.
- Ao levar `chocolate` ao `Market` e interagir: vender barras por um preço definido,
  zerando `inventory.chocolate` vendido e creditando `inventory.money`. Feedback visual da venda.
- A lógica de economia (`sell_price`) é PURA e vive em `core/economy.py`, com testes em `tests/`.

### TASK_02 — Crescimento da fábrica
- Atributo `inventory.factory_level` e um menu/UI de melhorias (`ui/upgrade_menu.py`).
- Gastar `inventory.money` para: desbloquear estações adicionais (duplicar capacidade de
  processamento), liberar novos canteiros e/ou expandir a área isométrica jogável.
- `upgrade_cost(nivel)` vive em `core/economy.py` (lógica pura, testável).
- Atualização visual da fábrica conforme cresce (representa o "crescimento da fábrica").

### TASK_03 — UI/HUD completo, menu e tutorial
- Polir o HUD (todos os recursos, dinheiro, nível da fábrica) em `ui/hud.py` com estética
  8-bit consistente.
- `MainMenu` finalizado em `scenes/main_menu.py` (jogar, instruções, créditos).
- **Tutorial educativo** (`ui/tutorial.py`): telas/diálogos explicando cada etapa real do
  cacau ao chocolate (valor central do relatório acadêmico).

### TASK_04 — Balanceamento, áudio, testes e build
- Balancear tempos, taxas de conversão, preços e custos para um ritmo de jogo agradável
  (constantes em `settings.py` / `core/economy.py`; tempo via `dt`).
- Adicionar áudio/efeitos 8-bit e música de fundo.
- Teste completo do loop (`uv run chocolate-factory` + `uv run pytest`); corrigir bugs encontrados.
- **Exportar build web** com pygbag (`uvx pygbag src/chocolate_factory` → `build/web/`) para
  entrega; documentar no relatório final como o jogo cobre cada etapa real
  (mapa etapa-real → mecânica) para o relatório da faculdade.

## Critérios de aceitação da sprint
- [ ] Vender chocolate no `Market` aumenta `inventory.money`.
- [ ] É possível gastar `inventory.money` para expandir a fábrica (estações/canteiros/área), com mudança visual.
- [ ] HUD, menu inicial e tutorial educativo estão completos e claros.
- [ ] O jogo está balanceado, com áudio, sem bugs bloqueantes.
- [ ] Build web (pygbag) exportada em `build/web/` e relatório final gerado mapeando etapas reais → mecânicas.
