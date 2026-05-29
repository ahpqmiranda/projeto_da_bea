# REPORT_04 — S5-04 — Balanceamento, áudio 8-bit, testes e exportação (web) + relatório

## Resumo
Polimento final e entrega: valores de balanceamento definidos e documentados, áudio 8-bit
(efeitos + música) adicionado, loop completo testado (`uv run pytest` + smoke integrado), e
**build web exportada com pygbag**. Abaixo, o mapa completo etapa real → mecânica do jogo.

## O que foi feito
- **Balanceamento** (constantes em `entities/station.py`, `entities/cacao_tree.py`,
  `core/economy.py`, `settings.py`) — valores finais abaixo.
- **Áudio 8-bit**: `core/audio.py` (carrega e toca, robusto a ambiente sem mixer);
  `tools/gen_audio.py` gera os WAV (ondas quadradas, stdlib) em `assets/audio/`:
  `plant`, `harvest`, `process`, `sell`, `upgrade`, `click` + `music` (loop). Hooks na GameScene
  (plantar/colher/processar/vender/melhoria/clique) e música no MainMenu/GameScene.
- **Testes**: `uv run pytest` → **27 passam** (iso, interactable, inventory, growth,
  station/processing, carry, economy, smoke). Smoke de integração cobre o loop de ponta a ponta.
- **Build web (pygbag)**: gerada com `uvx pygbag --build src/chocolate_factory` em
  `src/chocolate_factory/build/web/` (`index.html`, `chocolate_factory.apk`, `favicon.png`).
  Entrypoint assíncrono em `src/chocolate_factory/main.py` (`Game.run_async`).

## Valores finais de balanceamento
| Parâmetro | Valor | Onde |
|-----------|-------|------|
| Crescimento muda→jovem / jovem→madura | 8.0s / 8.0s | `cacao_tree.py` |
| Cabaças por colheita (`PODS_PER_TREE`) | 1 | `game_scene.py` |
| Capacidade de carga (`max_carry`) | 5 | `settings.py` |
| Quebra (`BREAK_DURATION`) | 2.0s | `station.py` |
| Fermentação/Secagem (`DRY_DURATION`) | 8.0s | `station.py` |
| Torra/Moagem (`ROAST_DURATION`) | 8.0s | `station.py` |
| Moldagem (`MOLD_DURATION`) | 10.0s | `station.py` |
| Conversão por estação | 1 → 1 (item único na cadeia) | `processing.py` |
| Preço da barra (`PRECO_BARRA`) | 15 | `economy.py` |
| Custo de melhoria (`upgrade_cost`) | 50 × nível | `economy.py` |
| Aceleração por upgrade de capacidade | ×0.6 (até 3×) | `game_scene.py` |

Ritmo: produzir 1 barra leva ~28s de processamento; vender dá $15; a 1ª melhoria custa $50
(≈4 barras), incentivando alguns ciclos antes de expandir. Sem esperas longas nem dinheiro trivial.

## Áudio
- Desktop: WAV em `assets/audio/` (gerados por `uv run python tools/gen_audio.py`).
- Web: o pygbag converte automaticamente para OGG e usa `core/audio-pygbag.py` (variante web).

## Build web — como rodar
```
uvx pygbag src/chocolate_factory      # sobe servidor de teste em http://localhost:8000
# ou apenas gerar os arquivos:
uvx pygbag --build src/chocolate_factory   # → src/chocolate_factory/build/web/
```
Abrir `http://localhost:8000` (ou servir `build/web/` estaticamente — não basta abrir o
`index.html` via file://, pois carrega o `.apk` por HTTP). A pasta `build/` é regenerável e está
no `.gitignore`.

> Observação honesta: a build foi **gerada com sucesso** (template baixado, 33 arquivos
> empacotados). A verificação visual final no navegador exige subir o servidor pygbag e um
> navegador — não executável neste ambiente headless. Desktop validado por
> `uv run chocolate-factory` (loop completo) e `uv run pytest`.

## Mapa etapa real → mecânica (valor educativo)
| # | Etapa real | Mecânica / classe no jogo |
|---|-----------|---------------------------|
| 1 | Plantio | Plantar semente no `Plot` (consome `seeds`) |
| 2 | Crescimento | `CacaoTree`: estágios muda→jovem→madura por timer (`dt`) |
| 3 | Colheita das cabaças | Interagir com `CacaoTree` madura → `pods` (respeita carga) |
| 4 | Quebra + extração | `StationBreak`: `pods` → `raw_beans` |
| 5 | Fermentação | `StationDry` (agrupa fermentação + secagem) |
| 6 | Secagem | `StationDry` → `dried_beans` |
| 7 | Torra | `StationRoast` (agrupa torra + moagem) |
| 8 | Moagem | `StationRoast` → `roasted_mass` |
| 9 | Conchagem | `StationMold` (agrupa conchagem + temperagem + moldagem) |
| 10 | Temperagem | `StationMold` |
| 11 | Moldagem | `StationMold` → `chocolate` (barra pronta) |
| — | Venda | `Market`: `chocolate` → `money` (`economy.sell_price`) |
| — | Crescimento da fábrica | Menu de melhorias: gastar `money` (capacidade/canteiros/área), sobe `factory_level` |

Transporte ativo entre as etapas: `CarryItem` + `core/carry` (o jogador leva fisicamente cada
item à próxima estação).

## Critérios de aceitação
[x] `uv run chocolate-factory` roda o loop completo sem bugs bloqueantes nem traceback.
[x] `uv run pytest` passa (27 testes).
[x] Tempos, taxas, `PRECO_BARRA` e custos balanceados e documentados.
[x] Música de fundo na GameScene e no MainMenu.
[x] Efeitos 8-bit para plantar, colher, processar, vender, comprar melhoria e clique de menu.
[x] Build web exportada com pygbag (`build/web/` com `index.html` + `.apk`).
[~] Build roda no navegador: artefato gerado; verificação em navegador requer servidor pygbag
    (não executável neste ambiente headless) — desktop validado integralmente.
[x] Relatório mapeia TODAS as etapas reais → mecânicas.
[x] Relatório inclui valores de balanceamento e instruções de execução da build.

## Sprint 5 — fechamento
Critérios da Sprint 5 atendidos: vender aumenta `money`; gastar `money` expande a fábrica
(capacidade/canteiros/área) com mudança visual; HUD, MainMenu e tutorial completos; jogo
balanceado e sonorizado; build web exportada e mapa etapa→mecânica documentado.

## Projeto — conclusão
O jogo está completo e jogável de ponta a ponta: **plantar → crescer → colher → quebrar →
fermentar/secar → torrar/moer → conchar/temperar/moldar → vender → expandir a fábrica**, em
visão isométrica 8-bit, com tutorial educativo cobrindo cada etapa real da produção de chocolate.
Stack: Python 3.12 + pygame-ce + uv. `uv run chocolate-factory` para jogar; `uv run pytest` (27).
