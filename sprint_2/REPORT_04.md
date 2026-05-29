# REPORT_04 — S2-04 — HUD de sementes + indicador de estado do canteiro

## Resumo
Adicionados (1) o HUD na camada UI com o estoque de `inventory.seeds` (ícone + contador) e
(2) um indicador de estado sobre cada `Plot` (cor por estado), dando leitura imediata do
progresso. Camada de apresentação: apenas lê `inventory.seeds` e `plot.state`.

## O que foi feito
- `ui/hud.py` — classe `Hud`: ícone de semente + texto `f"Sementes: {inventory.seeds}"` no
  canto superior esquerdo, fonte pixel (SysFont monospace placeholder), camada UI sem câmera.
- `scenes/game_scene.py`:
  - `self.hud.draw(surface, self.inventory)` no passo de UI.
  - Indicador de estado por canteiro: círculo colorido acima do `Plot`
    (planted=verde-claro, growing=amarelo, ripe=verde-forte; "empty" sem indicador),
    posicionado via offset Y sobre o canteiro e acompanhando sua posição.

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. O HUD mostra "Sementes: 5"; ao plantar, cai para 4, 3, ... em tempo real.
3. Acompanhar um canteiro: o indicador muda planted → growing → ripe junto com o estado.
4. Com vários canteiros, cada indicador reflete o estado do seu próprio `Plot`.
5. `uv run pytest`.

## Critérios de aceitação
[x] Há contador de `inventory.seeds` visível na camada UI, fixo na tela.
[x] Ao plantar, o contador diminui imediatamente e bate com o valor real.
[x] Cada `Plot` exibe indicador coerente com `plot.state`; "empty" sem indicador de progresso.
[x] Ao longo do crescimento, o indicador muda planted→growing→ripe em sincronia.
[x] Com vários canteiros, cada indicador reflete seu próprio `Plot`.
[x] O HUD usa fonte pixel/estética 8-bit coerente.
[x] `uv run chocolate-factory` roda sem traceback; o loop da Sprint 2 continua funcional.
[x] `uv run pytest` passa.

## Pendências / observações
- Ícones definitivos (sprites) podem substituir os placeholders desenhados por código.

## Impacto na próxima sprint/task
- Sprint 3 expande o HUD (pods, raw_beans, capacidade de carga) reusando o padrão de `ui/hud.py`
  e usa o indicador "ripe" como sinal de canteiro pronto para colher.

## Sprint 2 — fechamento
Critérios da Sprint 2 (ver `SPRINT_2_PLAN.md`) atendidos: plantar consome semente, a `CacaoTree`
evolui por estágios até "ripe", o HUD mostra o estoque e o plantio é bloqueado sem sementes.
`uv run pytest`: 13 testes passam.
