# REPORT_04 — S3-04 — HUD de inventário (contadores)

## Resumo
HUD estendido para mostrar, em tempo real, os contadores de `pods` e `raw_beans` (com ícones
8-bit) e a capacidade de carga `carrying/max_carry`, destacando quando a carga está cheia.
Camada de apresentação: apenas lê o estado.

## O que foi feito
- `ui/hud.py` — `Hud.draw(surface, inventory, player)`:
  - Linhas com ícone + texto: "Sementes: N", "Cabacas: N", "Sementes cruas: N".
  - "Carga: c/max"; quando `carrying >= max_carry`, o texto fica vermelho com sufixo "CHEIO".
  - Ícones 8-bit (discos coloridos por recurso) desenhados com `pygame.draw`.
  - Tudo na camada UI (sem câmera), no canto superior esquerdo.
- `scenes/game_scene.py` — passa `self.player` ao `hud.draw` para exibir a carga.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. Colher (S3-02): "Cabacas" e "Carga" sobem em tempo real; ao chegar 5/5, "Carga: 5/5 CHEIO"
   fica em vermelho.
3. Quebrar (S3-03): "Cabacas"/"Carga" caem e "Sementes cruas" sobe em tempo real.
4. `uv run pytest`.

## Critérios de aceitação
[x] O HUD mostra ícone + contador para `pods` e para `raw_beans`.
[x] O HUD mostra a capacidade de carga no formato `carrying/max_carry`.
[x] Colher atualiza `pods` e a carga em tempo real.
[x] Quebrar faz `pods`/carga caírem e `raw_beans` subir em tempo real.
[x] Carga no máximo tem destaque visual ("CHEIO" em vermelho).
[x] Tudo na camada UI (não se move com a câmera).
[x] `uv run chocolate-factory` roda sem traceback; `uv run pytest` passa.

## Impacto na próxima sprint/task
- Sprint 4/5 estendem o HUD com `dried_beans`, `roasted_mass`, `chocolate`, `money` e
  `factory_level`, reusando o padrão de linha/ícone criado aqui.

## Sprint 3 — fechamento
Critérios da Sprint 3 (ver `SPRINT_3_PLAN.md`) atendidos: colher aumenta `pods` e reseta o
canteiro; a capacidade de carga é respeitada (colheita bloqueada quando cheia); a `StationBreak`
converte `pods` em `raw_beans`; o HUD mostra tudo em tempo real. `uv run pytest`: 19 testes passam.
O miniloop **plantar → crescer → colher → quebrar** está jogável de ponta a ponta.
