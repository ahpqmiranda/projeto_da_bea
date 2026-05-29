# REPORT_02 — S2-02 — Ação de plantar (semente → muda) consumindo recurso

## Resumo
Implementada a ação de plantar: ao interagir (`E`) com um `Plot` "empty" havendo
`inventory.seeds > 0`, consome-se 1 semente, o canteiro vai para "planted" e nasce uma
`CacaoTree` no estágio "seedling" ligada ao canteiro. Sem sementes, o plantio é bloqueado
com feedback.

## O que foi feito
- `core/inventory.py` — `@dataclass Inventory` mínimo com `seeds = 5` (início do sistema de
  inventário; sem variável global solta). A `GameScene` mantém uma instância.
- `entities/cacao_tree.py` — `CacaoTree` com o estágio inicial "seedling" (superfície 8-bit:
  tronco + copa); âncora `midbottom` sobre o canteiro; entra no depth sorting; `self.plot`
  guarda o vínculo com o canteiro (os estágios seguintes são da S2-03).
- `scenes/game_scene.py` — método `_try_plant(plot)`:
  - `plot.state != "empty"` → apenas seleção (mensagem com o estado);
  - sem sementes → mensagem "Sem sementes!" (nada muda);
  - caso válido → `inventory.seeds -= 1`, `plot.state = "planted"`, cria `CacaoTree`,
    `plot.tree = tree`, mensagem "Semente plantada".
  - `E` age no canteiro mais próximo em alcance; o prompt mostra "E plantar" quando "empty".

## Como testar (passo a passo)
1. `uv run chocolate-factory` → "Jogar".
2. Aproximar de um canteiro vazio e apertar `E`: a muda aparece, o canteiro vira "planted"
   e o contador de sementes do HUD cai em 1.
3. Apertar `E` de novo no mesmo canteiro: não cria 2ª árvore.
4. Plantar até zerar as sementes e tentar de novo: surge "Sem sementes!" e nada é criado.
5. `uv run pytest`.

## Critérios de aceitação
[x] `inventory.seeds` existe com valor inicial > 0 (Inventory na GameScene).
[x] Plantar em "empty" com sementes: `seeds` -1, `plot.state` = "planted", `CacaoTree` "seedling".
[x] Não é possível plantar duas vezes no mesmo canteiro.
[x] Com `seeds == 0`: nada é consumido/criado e há feedback de bloqueio.
[x] A `CacaoTree` respeita a ordenação por profundidade.
[x] `uv run chocolate-factory` roda sem traceback.
[x] `uv run pytest` passa.

## Pendências / observações
- A `CacaoTree` aqui só existe como muda; o crescimento por estágios é a S2-03.

## Impacto na próxima sprint/task
- S2-03 usa `self.plot`/`plot.tree` e o estágio "seedling" para iniciar o timer de crescimento.
- S2-04 lê `inventory.seeds` (consumido aqui) no HUD.
