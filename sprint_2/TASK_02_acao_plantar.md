# TASK_02 — S2-02 — Ação de plantar (semente → muda) consumindo recurso

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S2-02 |
| Ciclo / Sprint | 2 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 1 concluída + **S2-01 concluída** (classe `Plot` com `self.state` e interação por proximidade funcionando). |
| Estimativa | ~3h |

---

## Objetivo

Permitir que o jogador, ao interagir com um `Plot` em estado `empty` e havendo estoque,
**plante uma semente**: consumir 1 unidade de `inventory.seeds`, mudar `plot.state`
para `planted` e fazer surgir a `CacaoTree` no estágio inicial (muda) sobre aquele canteiro.
Bloquear o plantio quando `inventory.seeds == 0`, com feedback ao jogador.

---

## Contexto — por que esta task existe

Esta é a mecânica da **etapa real de plantio**: o jogador gasta uma semente para iniciar
o cultivo. Sem ela não há como iniciar o ciclo de crescimento (S2-03). Esta task conecta
o recurso `inventory.seeds`, o `Plot` (S2-01) e o início de vida da `CacaoTree`.

---

## Regra inviolável desta task

> **Implementar apenas a ação de plantar e o consumo de recurso.**
> NÃO implementar os timers/estágios de crescimento (planted→growing→ripe) — isso é S2-03.
> Aqui a `CacaoTree` apenas **nasce no estágio inicial (muda)** e o `Plot` vai para `planted`.
> Mapeamento educativo: 1 semente plantada = 1 muda no canteiro.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md  — seções 3.2 (Plot, CacaoTree), 3.3 (seeds, Plot.state), 7 (glossário)
CLAUDE.md                  — convenções e regras invioláveis
sprint_2/SPRINT_2_PLAN.md  — especificação resumida da TASK_02
sprint_2/TASK_01_canteiros.md — contrato da classe `Plot` e seleção por proximidade
```

Em Python, abrir e inspecionar:
```
src/chocolate_factory/scenes/game_scene.py   — onde os Plot estão posicionados
src/chocolate_factory/entities/plot.py       — classe Plot e atributo self.state (criado em S2-01)
src/chocolate_factory/core/interactable.py   — seleção do Plot por proximidade (S2-01/Sprint 1)
src/chocolate_factory/ui/ (InteractPrompt)   — prompt da interação (tecla E)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Garantir o atributo de recurso `seeds`:
   - Criar `core/inventory.py` de forma MÍNIMA: uma @dataclass `Inventory` com o atributo
     `seeds` (número, valor inicial sugerido 5) para permitir testar o plantio.
   - A GameScene mantém uma instância de `Inventory`. (A Sprint 3 formaliza o módulo
     Inventory; aqui basta o atributo `seeds`.) NÃO usar variável global solta.

2. Criar a classe `CacaoTree` em entities/cacao_tree.py (estágio inicial apenas nesta task):
   - Na camada de desenho `Objects` da GameScene.
   - Superfície "seedling" (muda) — estágio inicial. (Os demais estágios são de S2-03;
     aqui basta existir a muda; se já houver as imagens de S2-03 planejadas, usar só "seedling".)
   - Origem ajustada ao canteiro; sombra simples; entra na ordenação por profundidade (por y).

3. Concentrar a lógica de plantio em um método da GameScene (e/ou em Plot):
   - Gatilho: jogador apertou `K_e` AND `Player` próximo de um `Plot`
     (reusar a detecção de proximidade da S2-01, core/interactable.py) AND `plot.state == "empty"`.
     * Sub-caso A — há semente (inventory.seeds > 0):
         - Subtrair 1 de `inventory.seeds`.
         - Mudar o atributo `plot.state` para "planted".
         - Instanciar uma `CacaoTree` na posição do `Plot` selecionado
           (ancorada ao canteiro), com superfície "seedling".
         - Feedback de sucesso (placeholder: som/flash/print "Semente plantada").
     * Sub-caso B — sem semente (inventory.seeds == 0):
         - NÃO alterar `plot.state` nem criar `CacaoTree`.
         - Feedback de bloqueio ao jogador (placeholder: som/texto/print "Sem sementes").

4. Garantir 1 CacaoTree por Plot:
   - Só criar `CacaoTree` quando `plot.state` era "empty" (evita plantar duas vezes no
     mesmo canteiro). Associar a árvore ao canteiro via referência de atributo
     (ex.: `plot.tree = arvore` ou `arvore.plot = plot`).

5. Manter a sincronização visual do Plot (S2-01): ao ir para "planted", o `Plot` exibe
   a superfície "planted".
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar timer de crescimento nem transições planted→growing→ripe (S2-03).
- NÃO criar as superfícies jovem/madura da CacaoTree (S2-03) — apenas "seedling".
- NÃO criar o HUD que mostra seeds (S2-04); o contador visual é da S2-04.
- NÃO permitir plantar em Plot que não esteja em "empty".
- NÃO adicionar recarga/compra de sementes (fora do escopo da Sprint 2).
- NÃO alterar movimento, câmera ou ordenação por profundidade da Sprint 1.
```

---

## Critérios de aceitação (verificáveis rodando `uv run chocolate-factory`)

```
[ ] O atributo `inventory.seeds` existe com valor inicial > 0 (Inventory mantido pela GameScene).
[ ] Aproximando-se de um `Plot` "empty" e apertando `E` com inventory.seeds > 0:
    - `inventory.seeds` diminui em 1;
    - `plot.state` passa a "planted" (e a imagem do Plot muda para "planted");
    - uma `CacaoTree` (muda/"seedling") aparece sobre o canteiro.
[ ] Não é possível plantar duas vezes no mesmo `Plot` (segunda interação não cria 2ª árvore).
[ ] Zerando `inventory.seeds` (plantando até 0) e tentando plantar de novo:
    - nada é consumido, `state` não muda, nenhuma `CacaoTree` é criada;
    - há feedback de bloqueio ("sem sementes").
[ ] A `CacaoTree` respeita a ordenação por profundidade (Player passa atrás/frente).
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| S2-01 (Plot) | Consome o `plot.state` e a seleção por proximidade | Pré-requisito |
| S2-03 (crescimento) | Recebe a `CacaoTree` em "seedling" e o `Plot` em "planted" para iniciar timer | Depende desta task |
| S2-04 (HUD) | Exibe o valor de `inventory.seeds` consumido aqui | Depende desta task |
| Sprint 3 (colheita) | Após ripe, colher reseta Plot para empty e remove a árvore | Sem ação agora |

---

## Saída esperada

```
sprint_2/REPORT_02.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_2/REPORT_02.md` — relatório desta task (gerado ao finalizar)
- `sprint_2/SPRINT_2_PLAN.md` — especificação resumida (TASK_02)
- `sprint_2/TASK_01_canteiros.md` — contrato do `Plot`
- `PLANO_DE_IMPLEMENTACAO.md` seções 3.2, 3.3, 7 (glossário Plantio)
- `CLAUDE.md` — instruções de operação e convenções
