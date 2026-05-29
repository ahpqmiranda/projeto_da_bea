# TASK_04 — S1-04 — Câmera follow + sistema de interação por proximidade

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S1-04 |
| Ciclo / Sprint | 1 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | TASK_03 (S1-03) |
| Estimativa | ~4h |

---

## Objetivo

Fazer a câmera da `GameScene` seguir o `Player` (via offset de câmera) e implementar um sistema
de interação por proximidade (`core/interactable.py`): ao se aproximar de um objeto de teste,
surge o `InteractPrompt`; ao apertar a tecla de ação (`E` / `pygame.K_e`), dispara-se uma
interação de teste (placeholder).

---

## Contexto — por que esta task existe

O pilar "ativo" exige que o jogador se desloque por um mundo maior que a tela (câmera follow)
e interaja com objetos ao chegar perto deles. Este é o padrão reutilizável de interação
(CLAUDE.md/PLANO seção 3.4) que todas as estações futuras (Plot, CacaoTree, estações) usarão.
Esta task fecha a fundação da Sprint 1: mundo navegável com câmera e interação testáveis.

---

## Regra inviolável desta task

> **Implementar apenas câmera follow e interação por proximidade (placeholder).** A interação
> apenas exibe o prompt e dispara um feedback de teste — nenhuma mecânica de jogo real
> (plantio, colheita, processamento) é implementada aqui.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md                         — seção 3.1 (camada UI), 3.2 (InteractPrompt) e 3.4 (interactable)
CLAUDE.md                                         — seção 3 (nomenclatura, sistemas em core/) e 4 (regras gerais)
sprint_1/SPRINT_1_PLAN.md                         — especificação resumida da TASK_04
sprint_1/REPORT_03.md                             — reutilizar o Player e o depth sorting já entregues
src/chocolate_factory/scenes/game_scene.py        — cena onde ficam a câmera, o objeto de teste e o prompt
src/chocolate_factory/entities/player.py          — Player a seguir/medir distância (já existe)
src/chocolate_factory/core/interactable.py        — raio de proximidade / "está em alcance?" (a criar)
src/chocolate_factory/ui/ (ou entities/)          — InteractPrompt (a criar)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Configurar a câmera follow na GameScene (offset de câmera):
   - A cada frame, calcular offset = player_pos - centro_da_tela e aplicá-lo ao
     desenho das camadas Ground e Objects (centraliza no Player; leve suavização/lerp opcional).
   - Garantir que a camada UI NÃO receba o offset (HUD/prompt fixos na tela).
   - Manter a lógica de câmera concentrada na GameScene de forma clara.

2. Criar um objeto de teste interagível:
   - Um sprite placeholder (paleta 8-bit) colocado na camada Objects, sobre o piso.
   - Servirá apenas para validar a proximidade nesta sprint (não é uma estação real).

3. Criar o InteractPrompt (em ui/ ou entities/):
   - Indicador do tipo "aperte E para interagir" com estética 8-bit.
   - Posicioná-lo de forma legível (acima do objeto de teste ou fixo na camada UI).
   - Iniciar oculto.

4. Implementar a detecção de proximidade em core/interactable.py (Player ↔ objeto de teste):
   - Funções/mixin: calcular a distância entre Player e o objeto a cada frame e
     responder "está em alcance?" dado um raio de proximidade parametrizável.
   - Se distância <= raio: mostrar InteractPrompt; senão: ocultar.
   - Manter como sistema reutilizável em core/ (reusado por Plot/estações nas próximas sprints).

5. Implementar a ação de interação:
   - Condição: Player dentro do raio + tecla E pressionada (pygame.K_e).
   - Ação: disparar uma interação de teste (print() de teste e/ou feedback visual
     breve na tela / mudança visual breve do objeto).
   - Garantir feedback observável ao rodar `uv run chocolate-factory`.

6. Validar o conjunto rodando `uv run chocolate-factory`: andar com o Player, ver a câmera
   seguir, aproximar-se do objeto de teste (prompt aparece) e apertar E (interação dispara).
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar mecânicas reais (plantar, colher, processar — sprints 2+).
- NÃO criar HUD de recursos/contadores nem estado de economia.
- NÃO criar as estações reais (StationBreak/Dry/Roast/Mold) nem Market.
- NÃO alterar o movimento ou o depth sorting entregues na S1-03.
- NÃO fazer a câmera afetar a camada UI.
- NÃO transformar o objeto de teste em uma estação funcional.
```

---

## Critérios de aceitação

Verificar cada item rodando `uv run chocolate-factory` antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] A câmera segue o Player ao andar pelo mundo isométrico.
[ ] A camada UI permanece fixa na tela (não se move com a câmera).
[ ] Existe um objeto de teste interagível sobre o piso, na camada Objects.
[ ] Ao aproximar o Player do objeto (dentro do raio), o InteractPrompt aparece.
[ ] Ao afastar o Player, o InteractPrompt desaparece.
[ ] Com o Player próximo, apertar E dispara a interação placeholder com feedback visível.
[ ] Smoke test do fluxo da sprint: MainMenu → "Jogar" → andar 8 direções → depth sorting
    correto → câmera segue → prompt + E funcionam.
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| Sprint 2+ | core/interactable.py e a câmera viram base para Plot e estações reais | Reutilizar os sistemas de core/ |
| Sprint 2+ | InteractPrompt será usado por todos os objetos interagíveis | Generalizar a detecção para grupos de sprites |

---

## Saída esperada

```
sprint_1/REPORT_04.md    ← gerado ao finalizar a task
```

O relatório deve seguir o template definido em `CLAUDE.md` seção 6.

---

## Referências

- `sprint_1/REPORT_04.md` — relatório desta task (gerado ao finalizar)
- `sprint_1/SPRINT_1_PLAN.md` — especificação resumida da TASK_04 e critérios da sprint
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.1, 3.2 e 3.4 — camada UI, InteractPrompt, interactable
- `CLAUDE.md` — instrução de operação do projeto
