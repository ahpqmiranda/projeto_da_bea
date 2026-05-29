# TASK_01 — S2-01 — Canteiros (`Plot`) interativos com estados

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S2-01 |
| Ciclo / Sprint | 2 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 1 concluída (`GameScene`, camadas `Ground`/`Objects`/`UI`, `Player`, movimento isométrico, ordenação por profundidade, interação por proximidade com `InteractPrompt` e tecla `E`). |
| Estimativa | ~3h |

---

## Objetivo

Criar a classe `Plot` (canteiro de plantio) em `entities/plot.py` com um atributo de
instância `self.state` (`empty`, `planted`, `growing`, `ripe`), posicioná-la no grid
isométrico da `GameScene` e torná-la selecionável pelo sistema de interação por proximidade
da Sprint 1, com a imagem/superfície do canteiro refletindo o `self.state` atual.

---

## Contexto — por que esta task existe

A primeira etapa real da produção de cacau é o **plantio** da muda no canteiro. Antes de
plantar (S2-02) ou crescer (S2-03), o jogo precisa de um objeto de canteiro que tenha
estado próprio e seja interativo. Esta task entrega a "casa" onde a semente será plantada
e onde o crescimento acontecerá, reusando a interação por proximidade já existente.

---

## Regra inviolável desta task

> **Implementar apenas o canteiro e seus estados visuais + seleção por proximidade.**
> NÃO implementar a ação de plantar, consumo de `inventory.seeds`, nem a `CacaoTree` — isso é S2-02/S2-03.
> Cada etapa do jogo deve mapear uma etapa real (aqui: o canteiro preparado para o plantio).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md  — seções 3.2 (objeto Plot), 3.3 (Plot.state), 3.1 (camadas)
CLAUDE.md                  — convenções de nomenclatura e organização do código
sprint_2/SPRINT_2_PLAN.md  — especificação resumida da TASK_01
sprint_1/SPRINT_1_PLAN.md  — entregas reusadas: GameScene, camadas, InteractPrompt, tecla E
```

Em Python, abrir e inspecionar:
```
src/chocolate_factory/scenes/game_scene.py   — onde os Plot serão posicionados (camada Objects)
src/chocolate_factory/entities/player.py     — usado pela detecção de proximidade
src/chocolate_factory/ui/ (InteractPrompt)   — prompt de interação da Sprint 1
src/chocolate_factory/core/interactable.py   — sistema de interação por proximidade (Sprint 1)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Criar a classe `Plot(pygame.sprite.Sprite)` em entities/plot.py:
   - Instanciar na GameScene, na camada de desenho `Objects`.
   - `rect`/origem ajustada para encaixar no losango isométrico do tile.
   - Sombra simples sob o canteiro (estética 8-bit), conforme CLAUDE.md seção 3 (Arte).

2. Criar as imagens/superfícies do `Plot` representando cada estado (8-bit):
   - "empty"   — terra preparada / canteiro vazio.
   - "planted" — terra com cova/marca de plantio (placeholder visual; a muda
     em si é da CacaoTree em S2-02/S2-03).
   - "growing" — canteiro em cultivo.
   - "ripe"    — canteiro de planta madura.
   (As superfícies podem ser placeholders desenhados com pygame.draw, desde que
    visualmente distintas entre estados.)

3. Criar o atributo de instância `self.state` no `Plot`:
   - String, valor inicial "empty".

4. Posicionar os `Plot` na GameScene:
   - Criar de 3 a 5 instâncias de `Plot` alinhadas ao grid isométrico (usar a função
     de conversão grid→tela definida na Sprint 1 / TASK_02, em core/iso.py).
   - Garantir que entram na ordenação por profundidade da camada `Objects`
     (depth sorting por `y`, em core/depth_sort.py).

5. Concentrar a lógica de sincronização visual em `Plot.update(dt)`:
   - Atualizar a imagem (`self.image`) do `Plot` conforme `self.state`:
       self.state == "empty"   -> superfície "empty"
       self.state == "planted" -> superfície "planted"
       self.state == "growing" -> superfície "growing"
       self.state == "ripe"    -> superfície "ripe"
     Trocar a superfície APENAS quando o estado muda (não a cada frame), para não
     refazer trabalho desnecessário a todo quadro.

6. Integrar com a interação por proximidade da Sprint 1:
   - Reusar a detecção de distância `Player`↔objeto (core/interactable.py) para que,
     ao se aproximar de um `Plot`, o `InteractPrompt` apareça sobre/junto ao `Plot`.
   - A tecla `K_e` deve poder selecionar/identificar o `Plot` mais próximo (apenas
     seleção; a ação concreta de plantar é S2-02). Por ora, disparar um print/log
     placeholder indicando o `self.state` do `Plot` selecionado.
```

---

## O que NÃO fazer nesta task

```
- NÃO criar o atributo `inventory.seeds` (é S2-02).
- NÃO implementar consumo de semente nem mudar `state` para "planted" via ação do jogador (S2-02).
- NÃO criar a classe `CacaoTree` nem timers de crescimento (S2-03).
- NÃO criar o HUD de sementes nem indicador de estado sobre o Plot (S2-04).
- NÃO alterar o movimento do Player, a câmera ou a ordenação por profundidade da Sprint 1.
- NÃO adicionar estados além de empty/planted/growing/ripe.
```

---

## Critérios de aceitação (verificáveis rodando `uv run chocolate-factory`)

```
[ ] A classe `Plot` existe em entities/plot.py com as 4 superfícies de estado: empty, planted, growing, ripe.
[ ] `Plot` possui o atributo de instância `self.state` com valor inicial "empty".
[ ] Há de 3 a 5 instâncias de `Plot` na GameScene, na camada `Objects`, alinhadas ao grid iso.
[ ] Ao rodar, os `Plot` aparecem com a superfície "empty" e respeitam a profundidade
    (o Player passa corretamente atrás/na frente do canteiro).
[ ] Ao aproximar o `Player` de um `Plot`, o `InteractPrompt` da Sprint 1 aparece.
[ ] Apertar `E` perto de um `Plot` dispara a seleção (print/placeholder mostrando o `self.state`).
[ ] Forçando manualmente `self.state` para growing/ripe (via teste ou ajuste temporário),
    a imagem do `Plot` muda de acordo.
[ ] `uv run chocolate-factory` abre e roda sem traceback no console; o loop da Sprint 1 continua funcional.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| S2-02 (plantar) | Usa o `Plot` e seu `self.state` como alvo do plantio | Depende desta task |
| S2-03 (crescimento) | Avança `plot.state` planted→growing→ripe | Depende desta task |
| S2-04 (HUD/indicador) | Indicador visual lê `plot.state` | Depende desta task |
| Sprint 3 (colheita) | Colhe quando `plot.state == "ripe"` e reseta para empty | Sem ação agora |

---

## Saída esperada

```
sprint_2/REPORT_01.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_2/REPORT_01.md` — relatório desta task (gerado ao finalizar)
- `sprint_2/SPRINT_2_PLAN.md` — especificação resumida (TASK_01)
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.1–3.3, 7 (glossário Plantio → `Plot`)
- `CLAUDE.md` — instruções de operação e convenções
