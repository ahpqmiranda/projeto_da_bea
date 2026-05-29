# REPORT_04 — S1-04 — Câmera follow + sistema de interação por proximidade

## Resumo
Adicionada a câmera que segue o `Player` (offset com leve suavização, aplicado a Ground/Objects
mas não à UI), o sistema reutilizável `core/interactable.py`, o objeto de teste `Prop`, o
`InteractPrompt` e a ação de interação por tecla `E` com feedback visível. Fecha a fundação
navegável da Sprint 1.

## O que foi feito
- `scenes/game_scene.py`:
  - Câmera follow: `cam` persegue `player.pos - centro_da_tela` com lerp; `_to_screen()`
    aplica o offset a Ground e Objects. A camada UI é desenhada sem offset (fixa na tela).
  - Detecção de proximidade: a cada frame escolhe o `Prop` em alcance mais próximo
    (`core/interactable.in_range` com `INTERACT_RADIUS`); controla `prompt.visible`.
  - Ação: `E` (`pygame.K_e`) com um prop em alcance dispara feedback ("Interagiu!" na tela +
    `print` de teste). Sem alvo, nada acontece.
  - Dois `Prop`s em linhas diferentes para evidenciar câmera e profundidade.
- `core/interactable.py` — `distance`, `in_range(a,b,radius)` (lógica pura) e o mixin
  `Interactable` reusável por Plot/estações/Market nas próximas sprints.
- `entities/prop.py` — `Prop(Interactable, Sprite)`: placeholder 8-bit (caixote) interagível,
  ancorado na base (entra no depth sorting).
- `ui/interact_prompt.py` — `InteractPrompt`: caixa "E interagir" desenhada na UI acima do alvo;
  inicia oculto.
- `tests/test_interactable.py` — distância e limites do raio (inclui o caso "no raio = dentro").

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. Andar: a câmera acompanha o Player; a dica de controles (UI) fica fixa na base da tela.
3. Aproximar-se de um caixote: o `InteractPrompt` aparece acima dele; afastar-se o oculta.
4. Com o prompt visível, apertar `E`: surge "Interagiu!" e um log no console.
5. ESC volta ao `MainMenu`.
6. `uv run pytest`.

## Critérios de aceitação
[x] `uv run chocolate-factory` abre e roda sem traceback no console.
[x] `uv run pytest` passa.
[x] A câmera segue o Player ao andar pelo mundo isométrico.
[x] A camada UI permanece fixa na tela (não se move com a câmera).
[x] Existe um objeto de teste interagível sobre o piso, na camada Objects.
[x] Ao aproximar o Player do objeto (dentro do raio), o InteractPrompt aparece.
[x] Ao afastar o Player, o InteractPrompt desaparece.
[x] Com o Player próximo, apertar `E` dispara a interação placeholder com feedback visível.
[x] Smoke test do fluxo: MainMenu → "Jogar" → andar 8 direções → depth sorting correto →
    câmera segue → prompt + E funcionam.

## Pendências / observações
- A interação é placeholder (sem mecânica real), conforme a regra inviolável da task.
- A generalização para grupos de objetos interagíveis (vários Plots/estações) acontece na
  Sprint 2+, reusando `core/interactable.py`.

## Impacto na próxima sprint/task
- Sprint 2 reusa `core/interactable.py`, a câmera e o `InteractPrompt` para o `Plot` e a ação
  de plantar; o `Prop`/feedback de teste é substituído por mecânicas reais.

## Sprint 1 — fechamento
Todos os critérios de aceitação da Sprint 1 (ver `SPRINT_1_PLAN.md`) estão atendidos: mundo
isométrico navegável, Player em 8 direções com depth sorting e sombra, câmera follow e
interação por proximidade. `uv run pytest`: 7 testes passam.
