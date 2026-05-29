# Sprint 3 — Colheita e armazenamento

> Leia `PLANO_DE_IMPLEMENTACAO.md` e `CLAUDE.md` antes de iniciar.

## Objetivo da sprint
Implementar as etapas reais de **colheita** das cabaças maduras e **quebra/extração**
das sementes, com um sistema de **inventário/recursos** e capacidade de carga, exibido
no HUD.

## Entrega principal
O jogador colhe cabaças de cacaueiros maduros, leva-as à estação de quebra para extrair
as sementes cruas, e tudo é contabilizado num inventário com contadores no HUD.

## Pré-requisitos
Sprint 2 concluída (cacaueiros chegam ao estado `ripe`).

## Tasks
| Task | Título | Prioridade |
|------|--------|-----------|
| TASK_01 | Sistema de inventário/recursos + capacidade de carga | P1 |
| TASK_02 | Colheita de cabaças maduras + reset do canteiro | P1 |
| TASK_03 | Estação de quebra: extração de sementes e polpa | P1 |
| TASK_04 | HUD de inventário (contadores) | P2 |

## Especificação resumida de cada task

### TASK_01 — Sistema de inventário/recursos
- Criar/consolidar o módulo `core/inventory.py` com uma dataclass `Inventory` contendo os
  atributos de recurso: `pods` (cabaças) e `raw_beans` (sementes cruas), entre os demais campos.
- Definir capacidade de carga do jogador (ex.: máximo de cabaças carregáveis) com
  atributos `self.carrying` e `self.max_carry` em `entities/player.py`.
- Métodos utilitários para adicionar/remover recurso respeitando limites
  (`add_pods`, `remove_pods`, `add_raw_beans`, `is_carry_full`).

### TASK_02 — Colheita de cabaças maduras
- Ao interagir (tecla E) com `CacaoTree` em estado `ripe` (Sprint 2): adicionar `pods` ao
  inventário (respeitando capacidade), tocar feedback, e resetar o `Plot`/árvore
  (`Plot.state` volta a `empty` ou a um estágio de rebrota — definir e documentar).
- Bloquear colheita se inventário cheio (feedback).

### TASK_03 — Estação de quebra (extração)
- Criar a classe `StationBreak(pygame.sprite.Sprite)` em `entities/station.py`.
- Ao interagir levando `pods`: converter cabaças em `raw_beans` (taxa definida, ex.: 1 cabaça → N sementes),
  com timer/animação de quebra. Representa a etapa real de quebrar a cabaça e extrair sementes+polpa.
- Zerar `pods` consumidas e creditar `raw_beans`.

### TASK_04 — HUD de inventário
- Exibir no HUD (camada `UI`, sem câmera) os contadores de `pods` e `raw_beans`
  (e capacidade de carga) em `ui/hud.py`.
- Ícones 8-bit para cada recurso (placeholders com `pygame.draw` aceitáveis). Atualização em tempo real.

## Critérios de aceitação da sprint
- [ ] Colher um cacaueiro maduro aumenta `pods` e reseta o canteiro/árvore.
- [ ] A capacidade de carga é respeitada (colheita bloqueada quando cheio).
- [ ] A `StationBreak` converte `pods` em `raw_beans` corretamente.
- [ ] O HUD mostra `pods`, `raw_beans` e capacidade atualizados em tempo real.
- [ ] `uv run chocolate-factory` abre e roda sem traceback.
- [ ] `uv run pytest` passa.
