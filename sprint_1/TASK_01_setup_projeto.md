# TASK_01 — S1-01 — Setup do projeto Python/pygame, cenas e camadas

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S1-01 |
| Ciclo / Sprint | 1 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Nenhum |
| Estimativa | ~3h |

---

## Objetivo

Estruturar o projeto Python/pygame da Fábrica de Chocolate sobre a infraestrutura já
existente: confirmar resolução e nome, criar as cenas `MainMenu` (`scenes/main_menu.py`) e
`GameScene` (`scenes/game_scene.py`) substituindo a `BootScene`, organizar as camadas de
desenho `Ground`, `Objects` e `UI` na `GameScene`, e ligar o botão "Jogar" do menu à cena de jogo.

---

## Contexto — por que esta task existe

Toda a Sprint 1 (grid isométrico, personagem, câmera, interação) é construída sobre uma
estrutura mínima de projeto. Sem o esqueleto de cenas e camadas definido e nomeado de forma
consistente, as tasks seguintes não têm onde colocar os objetos. Esta task entrega a fundação
vazia, porém navegável (menu → jogo), sobre a qual todo o resto será montado. A infraestrutura
de laço de jogo e pilha de cenas **já existe** em `src/chocolate_factory/game.py` e `scene.py`.

---

## Regra inviolável desta task

> **Implementar apenas o escopo de setup/estrutura descrito.** Não criar tiles, personagem,
> câmera ou interação (são as tasks S1-02 a S1-04). Esta task entrega cenas e camadas vazias
> mais a navegação de menu, nada mais.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md                         — seção 3.1 (cenas/camadas) e seção 4 (estética 8-bit)
CLAUDE.md                                         — seção 3 (convenções de nomenclatura) e seção 5 (DoD)
sprint_1/SPRINT_1_PLAN.md                         — especificação resumida da TASK_01
src/chocolate_factory/game.py                     — laço principal + gerenciador/pilha de cenas (já existe)
src/chocolate_factory/scene.py                    — classe base Scene (já existe)
src/chocolate_factory/scenes/boot.py              — BootScene a ser substituída
src/chocolate_factory/settings.py                 — resolução 1280×720, FPS, PALETTE (já existem)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Confirmar a configuração base do projeto:
   - Nome do jogo: "Fábrica de Chocolate" (título da janela).
   - Resolução: 1280×720 (já definida em settings.py — apenas usar).
   - Salvar/versionar no Git o código + assets.

2. Confirmar as propriedades de renderização adequadas a pixel art:
   - Desativar suavização ao escalar sprites (usar superfícies sem suavização;
     pygame.transform.scale, NÃO smoothscale).
   - Definir cor de fundo padrão coerente com a paleta 8-bit (settings.PALETTE).

3. Confirmar a pasta de assets e a paleta/estilo:
   - assets/sprites/ para sprites nomeados por função (próximas tasks).
   - assets/fonts/ com uma fonte estilo pixel para HUD/menus
     (pygame.font.Font; pygame.font.SysFont monospace como placeholder).
   - Usar a paleta 8-bit limitada de referência já em settings.PALETTE.

4. Criar a cena MainMenu em scenes/main_menu.py (classe MainMenu, subclasse de Scene):
   - Desenhar um título "Fábrica de Chocolate".
   - Desenhar um botão/elemento clicável "Jogar".

5. Criar a cena GameScene em scenes/game_scene.py (classe GameScene, subclasse de Scene),
   inicialmente vazia.

6. Em GameScene, organizar as três camadas de desenho na ordem de renderização
   correta (de baixo para cima), como grupos de sprites / ordem de desenho:
   - "Ground"  — piso isométrico (será preenchido na S1-02).
   - "Objects" — personagem/objetos ordenados por y (S1-03).
   - "UI"      — HUD/prompts, desenhada por último, sem deslocamento de câmera (S1-04).
   (NÃO são objetos de "layer" de editor — apenas a ordem de desenho.)

7. Substituir a BootScene (scenes/boot.py) pelo MainMenu real como cena inicial e
   configurar a navegação no MainMenu:
   - Condição: clique do mouse sobre "Jogar".
   - Ação: trocar para a cena GameScene (via gerenciador/pilha de cenas de game.py).
   - Agrupar a lógica em um método claro do MainMenu identificando o sistema de menu.

8. Garantir que GameScene abra sem traceback (mesmo vazia) rodando `uv run chocolate-factory`.
```

---

## O que NÃO fazer nesta task

```
- NÃO criar a classe Player (task S1-03).
- NÃO criar tiles isométricos nem montar o piso (task S1-02).
- NÃO configurar câmera follow nem InteractPrompt (task S1-04).
- NÃO criar estado/recursos de economia (seeds, money, etc. — sprints futuras).
- NÃO adicionar camadas além de Ground, Objects e UI.
- NÃO renomear as cenas/camadas para nomes diferentes dos especificados.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] O jogo inicia pela cena MainMenu (BootScene substituída).
[ ] O título "Fábrica de Chocolate" aparece no MainMenu.
[ ] Clicar em "Jogar" troca para a cena GameScene sem traceback no console.
[ ] A classe GameScene existe e organiza exatamente as camadas Ground, Objects e UI.
[ ] A ordem de desenho é Ground (fundo) → Objects → UI (topo).
[ ] A resolução do jogo está em 1280×720.
[ ] O escalonamento de imagens está sem suavização (scale, não smoothscale).
[ ] Existe assets/sprites/ e uma fonte pixel carregável de assets/fonts/.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| S1-02 | Usa a camada Ground e a paleta 8-bit definida aqui | Nenhuma — apenas consumir a estrutura |
| S1-03 | Coloca o Player na camada Objects | Nenhuma |
| S1-04 | Usa a camada UI e a câmera da GameScene | Nenhuma |

---

## Saída esperada

```
sprint_1/REPORT_01.md    ← gerado ao finalizar a task
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_1/REPORT_01.md` — relatório desta task (gerado ao finalizar)
- `sprint_1/SPRINT_1_PLAN.md` — especificação resumida da TASK_01
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.1 e 4 — cenas, camadas e estética
- `CLAUDE.md` — instrução de operação do projeto
