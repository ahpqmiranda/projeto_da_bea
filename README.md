# Fábrica de Chocolate 🍫

Jogo educativo de **simulação ativa em visão isométrica, estética 8-bit**, no qual o
jogador percorre uma fazenda/fábrica e executa, etapa por etapa, todo o processo real de
transformação do **cacau em chocolate** — do plantio à barra vendida. Projeto/relatório de
faculdade: o **valor educativo** é a prioridade.

- **Linguagem:** Python 3.12+
- **Engine:** [pygame](https://www.pyga.me) (pygame-ce)
- **Ambiente:** [uv](https://docs.astral.sh/uv/)

> Migrado de GDevelop para Python/pygame. O **código é a fonte de verdade** (versionado no
> Git); não há editor visual nem `game.json`.

## Pré-requisitos

- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado.
  O uv cuida do Python 3.12 e das dependências automaticamente.

## Como rodar

```bash
uv sync              # cria o .venv e instala as dependências (1ª vez)
uv run chocolate-factory
```

`uv run chocolate-factory` (ou `uv run python -m chocolate_factory`) abre a janela do jogo.
Por enquanto o entrypoint mostra a cena de verificação de ambiente (`BootScene`); a Sprint 1
substitui pelo menu inicial e pela cena de jogo.

## Testes

```bash
uv run pytest
```

## Estrutura do projeto

```
projeto_da_bea/
├── pyproject.toml              ← projeto e dependências (uv)
├── .python-version             ← Python 3.12
├── PLANO_DE_IMPLEMENTACAO.md   ← documento mestre (visão, arquitetura, roadmap)
├── CLAUDE.md                   ← instruções de operação das tasks
├── TASK_template.md            ← modelo de task
├── src/chocolate_factory/      ← código do jogo
│   ├── settings.py             ← constantes (resolução, grid iso, paleta, FPS)
│   ├── game.py                 ← laço principal + gerenciador de cenas
│   ├── scene.py                ← classe base de cena
│   ├── scenes/                 ← MainMenu, GameScene...        [Sprint 1+]
│   ├── core/                   ← sistemas reutilizáveis        [Sprint 1+]
│   ├── entities/               ← objetos de jogo (sprites)     [Sprint 1+]
│   └── ui/                     ← HUD, menus, tutorial          [Sprint 2+]
├── assets/                     ← sprites, fontes, áudio
├── tests/                      ← testes (pytest)
├── sprint_1/ … sprint_5/       ← planos e tasks por sprint
└── pdf/                        ← relatório acadêmico (LaTeX)
```

## Build de entrega (web)

A exportação web é feita na Sprint 5 com [pygbag](https://pypi.org/project/pygbag/)
(empacota pygame para WebAssembly):

```bash
uvx pygbag src/chocolate_factory      # gera build/web/ jogável no navegador
```

## Convenções

Ver `CLAUDE.md` (operação das tasks e nomenclatura) e `PLANO_DE_IMPLEMENTACAO.md`
(arquitetura e roadmap das 5 sprints).
