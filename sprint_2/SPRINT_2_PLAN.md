# Sprint 2 — Plantio e crescimento do cacau

> Leia `PLANO_DE_IMPLEMENTACAO.md` e `CLAUDE.md` antes de iniciar.

## Objetivo da sprint
Implementar as etapas reais de **plantio** e **crescimento** do cacaueiro: o jogador
planta sementes em canteiros e acompanha o crescimento por estágios visuais ao longo
do tempo, até a árvore ficar madura (pronta para colheita na Sprint 3).

## Entrega principal
Canteiros interativos onde o jogador planta uma semente (consumindo recurso) e vê a
muda evoluir por estágios (muda → árvore jovem → árvore madura com cabaças) via timer,
com HUD mostrando o estoque de sementes.

## Pré-requisitos
Sprint 1 concluída (mundo isométrico, `Player`, interação por proximidade).

## Tasks
| Task | Título | Prioridade |
|------|--------|-----------|
| TASK_01 | Canteiros (`Plot`) interativos com estados | P1 |
| TASK_02 | Ação de plantar (semente → muda) consumindo recurso | P1 |
| TASK_03 | Crescimento por estágios via timer + feedback visual | P1 |
| TASK_04 | HUD de sementes + indicador de estado do canteiro | P2 |

## Especificação resumida de cada task

### TASK_01 — Canteiros interativos com estados
- Criar a classe `Plot(pygame.sprite.Sprite)` em `entities/plot.py` com atributo de
  instância `self.state` (string: `empty`, `planted`, `growing`, `ripe`).
- Posicionar alguns `Plot` na `GameScene` alinhados ao grid isométrico (camada de desenho
  "Objects", ordenados por profundidade por `y`).
- Reusar o sistema de interação por proximidade da Sprint 1 (`core/interactable.py`) para
  selecionar o `Plot`.
- A imagem/superfície do `Plot` muda conforme `self.state` (troca só quando o estado muda).

### TASK_02 — Ação de plantar
- Garantir o atributo `inventory.seeds` (estoque inicial > 0) na instância de `Inventory`
  mantida pela `GameScene` (`core/inventory.py` começa aqui de forma mínima).
- Ao interagir com um `Plot` em `empty` e havendo `inventory.seeds > 0`: consumir 1 semente,
  mudar `self.state` para `planted`, instanciar a `CacaoTree` no estágio inicial (muda).
- Bloquear plantio se `inventory.seeds == 0` (feedback ao jogador).

### TASK_03 — Crescimento por estágios via timer
- Criar a classe `CacaoTree` em `entities/cacao_tree.py` com imagens por estágio:
  muda → jovem → madura (com cabaças).
- Cada `CacaoTree` acumula tempo com `dt` (segundos); ao atingir o tempo de cada estágio,
  troca a imagem e atualiza `plot.state` (`planted`→`growing`→`ripe`).
- Feedback visual claro de cada estágio (educativo: representa o crescimento real).

### TASK_04 — HUD de sementes + indicador de estado
- HUD na camada UI (não afetada pela câmera) mostrando o contador de `inventory.seeds`
  (`ui/hud.py`).
- Indicador visual sobre o `Plot` (ícone/cor) sinalizando o estado atual
  (plantado/crescendo/maduro).

## Critérios de aceitação da sprint
- [ ] O jogador interage com um `Plot` vazio e planta uma semente (estoque diminui).
- [ ] A `CacaoTree` aparece e evolui por estágios ao longo do tempo.
- [ ] Quando madura, `plot.state == "ripe"` (pronta para a Sprint 3).
- [ ] O HUD mostra o estoque de sementes atualizado.
- [ ] Plantio bloqueado corretamente quando `inventory.seeds == 0`.
- [ ] `uv run chocolate-factory` abre e roda sem traceback.
- [ ] `uv run pytest` passa.
