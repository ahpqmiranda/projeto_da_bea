# Plano de Implementação — Jogo "Fábrica de Chocolate" (Python + pygame)

> Documento mestre do projeto. Leia este arquivo e o `CLAUDE.md` antes de iniciar
> qualquer sprint. As tasks de cada sprint detalham a execução; este plano define
> a visão, a arquitetura e a ordem das fases.

---

## 1. Visão do projeto

Jogo de **simulação ativa** em **visão isométrica com estética 8-bit (pixel art de jogo 3D
isométrico)**, desenvolvido em **Python com a biblioteca pygame** (pygame-ce), no qual o
jogador controla um personagem que percorre uma fazenda/fábrica e executa, etapa por etapa,
todo o processo de transformação do **cacau em chocolate**. À medida que o jogador produz e
vende chocolate, a **fábrica cresce** (novas estações, área expandida, automação).

O objetivo acadêmico (projeto/relatório de faculdade) é **replicar fielmente o passo a passo
real** da cadeia produtiva do cacau, de forma educativa e interativa.

### 1.1 Pilares do jogo

| Pilar | Descrição |
|-------|-----------|
| Educativo | Cada etapa corresponde a uma fase real da produção de chocolate |
| Ativo | O jogador anda, interage e transporta itens manualmente entre estações |
| Progressão | A fábrica cresce conforme a produção e a venda evoluem |
| Visual | Estética isométrica 8-bit, com ordenação por profundidade (depth sorting) |

### 1.2 Loop de gameplay principal

```
Plantar  →  Crescer (tempo)  →  Colher cabaças  →  Quebrar/extrair sementes
   →  Fermentar + Secar  →  Torrar  →  Moer/Conchar  →  Temperar/Moldar
   →  Barra de chocolate  →  Vender  →  $$  →  Expandir a fábrica  →  (repete)
```

---

## 2. As etapas reais da produção de cacau → chocolate (referência educativa)

Estas são as fases reais que o jogo replica. Cada uma vira uma mecânica.

| # | Etapa real | Como aparece no jogo |
|---|-----------|----------------------|
| 1 | **Plantio** da muda de cacaueiro | Jogador planta sementes nos canteiros |
| 2 | **Crescimento** do cacaueiro | Estágios visuais ao longo do tempo (timer) |
| 3 | **Colheita** das cabaças (frutos) maduras | Interação com a árvore madura |
| 4 | **Quebra** da cabaça e **extração** das sementes + polpa | Estação de quebra |
| 5 | **Fermentação** das sementes (5–7 dias) | Estação de fermentação (timer) |
| 6 | **Secagem** ao sol | Estação/etapa de secagem (timer) |
| 7 | **Torra** (torrefação) das sementes secas | Estação de torra (timer) |
| 8 | **Moagem** → massa/líquor de cacau | Estação de moagem |
| 9 | **Conchagem** (refino da textura/sabor) | Etapa da estação de moagem/conchagem |
| 10 | **Temperagem** (cristalização do chocolate) | Estação de temperagem |
| 11 | **Moldagem** → barra de chocolate | Estação de moldagem (produto final) |

> No escopo Intermediário, etapas próximas são **agrupadas em estações** (ex.: fermentação+secagem;
> torra+moagem; conchagem+temperagem+moldagem) para manter o jogo jogável sem perder o valor educativo.

---

## 3. Arquitetura técnica em Python/pygame

pygame é uma biblioteca 2D baseada em **superfícies (`Surface`)**, **sprites
(`pygame.sprite.Sprite`)**, **grupos de sprites** e um **laço de jogo** (eventos →
`update(dt)` → `draw`). O "3D isométrico" é simulado com **sprites isométricos 2.5D** e
**ordenação por profundidade**. A infraestrutura base (laço + pilha de cenas) já existe em
`game.py`/`scene.py`.

### 3.1 Cenas (em `scenes/`)

```
MainMenu        — menu inicial, botão jogar, créditos        (scenes/main_menu.py)
GameScene       — cena principal: fazenda + fábrica iso       (scenes/game_scene.py)
  ├─ camada "Ground"  — tiles do chão isométrico
  ├─ camada "Objects" — personagem, árvores, estações (ordenado por Y)
  └─ camada "UI"      — HUD, contadores, botões (não afetado pela câmera)
```

As "camadas" são **grupos de sprites / ordem de desenho**: desenha-se Ground, depois Objects
(ordenados por profundidade), depois UI (sem deslocamento de câmera). Não são objetos de
"layer" de um editor.

### 3.2 Objetos principais (em `entities/`, subclasses de `pygame.sprite.Sprite`)

| Classe | Módulo | Papel |
|--------|--------|-------|
| `Player` | `entities/player.py` | Personagem controlável (8 direções) |
| `Tile` | `entities/tile.py` | Piso isométrico |
| `Plot` | `entities/plot.py` | Canteiro de plantio (estados: vazio/plantado/crescendo/maduro) |
| `CacaoTree` | `entities/cacao_tree.py` | Cacaueiro com estágios de crescimento |
| `StationBreak` | `entities/station.py` | Estação de quebra de cabaça |
| `StationDry` | `entities/station.py` | Estação de fermentação/secagem |
| `StationRoast` | `entities/station.py` | Estação de torra/moagem |
| `StationMold` | `entities/station.py` | Estação de conchagem/temperagem/moldagem |
| `Market` | `entities/market.py` | Balcão de venda |
| `CarryItem` | `entities/carry_item.py` | Item carregado pelo jogador (muda conforme o conteúdo) |
| `Hud` | `ui/hud.py` | Contadores de recursos na tela |
| `InteractPrompt` | `ui/` ou `entities/` | Indicador "aperte E para interagir" |

### 3.3 Estado / dados do jogo

Os antigos "valores globais" viram atributos de um objeto de estado (ex.: uma `@dataclass`
`Inventory` em `core/inventory.py`) e atributos de instância das entidades. **Sem globais
soltas.**

```
Recursos/economia (core/inventory.py — Inventory):
  seeds          — sementes para plantar
  pods           — cabaças colhidas
  raw_beans      — sementes cruas extraídas
  dried_beans    — sementes fermentadas/secas
  roasted_mass   — massa de cacau (torrada/moída)
  chocolate      — barras de chocolate prontas
  money          — dinheiro
  factory_level  — nível/expansão da fábrica

Por entidade (atributos de instância):
  Player.carrying   — o que o jogador carrega ("none","raw_beans","dried_beans",...)
  Plot.state        — estado do canteiro ("empty"/"planted"/"growing"/"ripe")
  station.timer     — progresso de processamento (segundos acumulados)
  station.busy      — se a estação está ocupada
```

### 3.4 Sistemas reutilizáveis (em `core/`)

- **Conversão isométrica** (`core/iso.py`): `grid_to_screen(col,row)` e `screen_to_grid(x,y)`
  com a projeção 2:1; vetor de movimento ajustado ao iso.
- **Ordenação por profundidade** (`core/depth_sort.py`): a cada frame, desenhar os objetos da
  camada "Objects" em ordem crescente de `y` (maior `y` = mais à frente).
- **Interação por proximidade** (`core/interactable.py`): distância `Player`↔objeto + tecla de
  ação; reusado por `Plot`, estações e `Market`.
- **Timer de processamento** (`core/processing.py`): cada estação consome um input, aguarda um
  tempo (acumulando `dt`) e gera um output.

---

## 4. Estética visual — isométrico 8-bit

- **Projeção isométrica 2:1** (tiles em formato losango, `TILE_WIDTH`×`TILE_HEIGHT` = 64×32).
- **Paleta limitada** estilo 8-bit (`settings.PALETTE`, poucas cores, contornos definidos).
- **Sprites por direção** para o personagem (mínimo 4 direções: NE, NO, SE, SO; ideal 8).
- **Sombra simples** sob objetos para ancorar no chão.
- **Ordenação por profundidade** obrigatória para que o personagem passe corretamente
  "atrás/na frente" de árvores e estações.
- Fonte estilo pixel para HUD/menus (carregada de `assets/fonts/`).

---

## 5. Roadmap de sprints

Cada sprint entrega uma **feature/recurso completo e testável**. A pasta `sprint_N/` contém
o plano da sprint (`SPRINT_N_PLAN.md`) e as tasks (`TASK_XX_*.md`) no formato do `TASK_template.md`.

| Sprint | Tema | Entrega principal |
|--------|------|-------------------|
| **Sprint 1** | Fundação isométrica + personagem | Mundo isométrico navegável com personagem e sistema de interação |
| **Sprint 2** | Plantio e crescimento do cacau | Plantar sementes e ver o cacaueiro crescer por estágios |
| **Sprint 3** | Colheita e armazenamento | Colher cabaças, extrair sementes e inventário com HUD |
| **Sprint 4** | Processamento até chocolate | Estações (fermentar/secar/torrar/moer/moldar) + transporte ativo |
| **Sprint 5** | Economia, crescimento da fábrica e build | Vender, expandir a fábrica, UI/tutorial, áudio e exportação |

### 5.1 Dependências entre sprints

```
Sprint 1 ──> Sprint 2 ──> Sprint 3 ──> Sprint 4 ──> Sprint 5
(base)       (plantio)    (colheita)   (processo)   (economia/polish)
```

Cada sprint depende da anterior. Não iniciar uma sprint sem os critérios de aceitação
da anterior cumpridos.

### 5.2 Resumo das tasks por sprint

**Sprint 1 — Fundação isométrica + personagem**
- TASK_01 — Setup do projeto (uv/pygame), laço de jogo, cenas e camadas
- TASK_02 — Grid isométrico e baseline visual 8-bit
- TASK_03 — Personagem com movimento isométrico + ordenação por profundidade
- TASK_04 — Câmera follow + sistema de interação por proximidade

**Sprint 2 — Plantio e crescimento do cacau**
- TASK_01 — Canteiros (`Plot`) interativos com estados
- TASK_02 — Ação de plantar (semente → muda) consumindo recurso
- TASK_03 — Crescimento por estágios via timer + feedback visual
- TASK_04 — HUD de sementes + indicador de estado do canteiro

**Sprint 3 — Colheita e armazenamento**
- TASK_01 — Sistema de inventário/recursos + capacidade de carga
- TASK_02 — Colheita de cabaças maduras + reset do canteiro
- TASK_03 — Estação de quebra: extração de sementes e polpa
- TASK_04 — HUD de inventário (contadores)

**Sprint 4 — Processamento até chocolate**
- TASK_01 — Sistema de carregar/transportar itens entre estações
- TASK_02 — Estação de fermentação e secagem (timer)
- TASK_03 — Estação de torra e moagem (timer)
- TASK_04 — Estação de conchagem, temperagem e moldagem → barra de chocolate

**Sprint 5 — Economia, crescimento e build**
- TASK_01 — Dinheiro + venda de chocolate no mercado
- TASK_02 — Crescimento da fábrica: desbloquear estações e expandir área
- TASK_03 — UI/HUD completo, menu inicial e tutorial educativo das etapas
- TASK_04 — Balanceamento, áudio 8-bit, testes e exportação (web) + relatório

---

## 6. Critérios globais de qualidade

- O loop educativo completo (plantar → ... → vender) deve ser jogável ao fim da Sprint 5.
- Cada etapa do jogo deve ter **feedback visual claro** (animação/estado) e ser **identificável**
  com a etapa real correspondente (valor educativo do relatório).
- Nenhuma task introduz escopo fora do descrito (ver "Regra inviolável" em cada task).
- `uv run chocolate-factory` roda sem traceback e `uv run pytest` passa.
- Ao concluir cada task, gerar um relatório em `sprint_N/REPORT_XX.md` (ver `CLAUDE.md`).

---

## 7. Artefatos do projeto

```
projeto_da_bea/
├── pyproject.toml              ← projeto e dependências (uv)
├── PLANO_DE_IMPLEMENTACAO.md   ← este arquivo
├── CLAUDE.md                   ← instruções de operação para execução das tasks
├── TASK_template.md            ← modelo de task (não editar)
├── src/chocolate_factory/      ← código do jogo (settings, game, scene, scenes/,
│                                  core/, entities/, ui/)
├── assets/                     ← sprites, fontes, áudio
├── tests/                      ← testes (pytest)
├── sprint_1/  (SPRINT_1_PLAN.md + TASK_01..04 + REPORTs)
├── sprint_2/  (SPRINT_2_PLAN.md + TASK_01..04 + REPORTs)
├── sprint_3/  (SPRINT_3_PLAN.md + TASK_01..04 + REPORTs)
├── sprint_4/  (SPRINT_4_PLAN.md + TASK_01..04 + REPORTs)
└── sprint_5/  (SPRINT_5_PLAN.md + TASK_01..04 + REPORTs)
```

---

## 8. Caixa de ferramentas de sistemas reutilizáveis (`core/`)

> Princípio: se a mesma lógica se repete (as 3 estações, vários canteiros, vários objetos
> interagíveis), ela vira um **módulo/sistema em `core/`** — escrito uma vez, testável de
> forma isolada (sem abrir a janela) e reusado pelas entidades e cenas. O que é matemática/
> lógica reaproveitável vai para `core/`; o que é uma entidade concreta vai para `entities/`;
> apresentação vai para `ui/`.

Estas são as peças reutilizáveis a criar (uma vez) e reaproveitar nas sprints:

```
core/iso.py          → grid_to_screen(col,row), screen_to_grid(x,y), iso_move_vector(dx,dy)
core/depth_sort.py   → ordena os sprites de "Objects" por y antes de desenhar (por frame)
core/interactable.py → mixin/funcs: raio de proximidade, "está em alcance?", prompt
core/carry.py        → pegar/soltar, tipo carregado, item visual sobre o Player
core/processing.py   → ProcessingStation: input_type, output_type, duration; Idle/Busy/Done
core/inventory.py    → Inventory: add(rec,qtd), remove(...), has(...), fits(...), get(...)
core/economy.py      → sell_price(item,qtd), upgrade_cost(nivel)
```

> **`core/processing.py` é a peça-chave:** as 3 estações da Sprint 4 (fermentação/secagem,
> torra/moagem, conchagem/temperagem/moldagem) são o mesmo padrão com parâmetros diferentes
> (input → timer → output). Implementar como uma classe-base `ProcessingStation` evita duplicar
> lógica e mantém o cálculo testável fora da janela.

### 8.1 Onde cada sistema aparece nas sprints

| Sprint / Task | Sistema/módulo envolvido |
|---------------|--------------------------|
| S1-02 grid isométrico | `core/iso.py`, `entities/tile.py` |
| S1-03 movimento + profundidade | `core/iso.py` (vetor), `core/depth_sort.py`, `entities/player.py` |
| S1-04 interação | `core/interactable.py`, `ui` (InteractPrompt) |
| S2-01..03 canteiros/plantio/crescimento | `core/interactable.py`; `entities/plot.py`, `entities/cacao_tree.py` |
| S3-01 inventário | `core/inventory.py` |
| S3-02..03 colheita/quebra | `core/inventory.py`, `core/interactable.py`, `entities/station.py` |
| S4-01 transporte | `core/carry.py`, `entities/carry_item.py` |
| S4-02..04 estações | `core/processing.py` (1 classe-base, 3 usos) |
| S5-01 venda | `core/economy.py` (`sell_price`), `entities/market.py` |
| S5-02 crescimento da fábrica | `core/economy.py` (`upgrade_cost`) |
| S5-04 salvar (opcional) | `json` na stdlib (serializar `Inventory`) |

### 8.2 Limites e cuidados

- **Não há editor visual:** todo o jogo é código Python. Versionar no Git o código + assets.
- Usar a **API do pygame** (`Surface`, `Rect`, `sprite.Group`, `pygame.draw`, `pygame.transform`);
  evitar dependências externas pesadas — o jogo deve rodar só com `pygame-ce`.
- **Tempo sempre via `dt`** (delta-time em segundos do laço), nunca contagem de frames fixa,
  para o jogo ficar independente de FPS.
- Lógica pura (conversões, inventário, economia, processamento) deve ser **testável sem janela**
  (`uv run pytest`), separada do desenho.
- Build de entrega (web) com **pygbag** na Sprint 5: `uvx pygbag src/chocolate_factory`.
