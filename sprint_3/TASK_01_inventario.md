# TASK_01 — S3-01 — Sistema de inventário/recursos + capacidade de carga

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S3-01 |
| Ciclo / Sprint | 3 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | Sprint 2 concluída (cacaueiros chegam ao estado `ripe`) |
| Estimativa | ~3h |

---

## Objetivo

Criar o sistema de inventário do jogo em Python: o módulo `core/inventory.py` com a dataclass
`Inventory` (atributos de recurso `pods`, `raw_beans`, entre outros), a capacidade de carga do
jogador (`self.carrying` limitada por `self.max_carry` em `entities/player.py`) e métodos
utilitários reutilizáveis para adicionar/remover recursos respeitando os limites — tudo com
**testes** em `tests/`.

---

## Contexto — por que esta task existe

A partir da Sprint 3 o jogador passa a colher cabaças e extrair sementes, e esses recursos
precisam ser contabilizados e limitados (não dá para carregar cabaças infinitas). Esta task
é a fundação: define os atributos de estado e a lógica central de inventário/carga que as
TASK_02 (colheita), TASK_03 (estação de quebra) e TASK_04 (HUD) vão consumir. Centralizar essa
lógica em métodos reutilizáveis evita duplicar regra de limite em cada estação.

---

## Regra inviolável desta task

> **Implementar apenas o escopo descrito.** Não criar mecânica de colheita, de estação ou de
> HUD aqui (são TASK_02, TASK_03 e TASK_04). Esta task entrega só o módulo de inventário e os
> métodos/atributos utilitários de inventário e capacidade de carga.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md          — seção 3.3 (Estado/dados): atributos pods, raw_beans, Player.carrying
CLAUDE.md                          — seção 3 (Convenções/Nomenclatura) e seção 7 (Glossário)
sprint_3/SPRINT_3_PLAN.md          — especificação resumida da TASK_01
sprint_2/SPRINT_2_PLAN.md          — entender como seeds e Plot.state foram definidos (mesmo padrão)
src/chocolate_factory/core/inventory.py  — módulo a criar/estender
src/chocolate_factory/entities/player.py — onde ficam carrying/max_carry
```

> "Ler arquivos" inclui inspecionar o estado de inventário e as entidades já criadas nas
> Sprints 1 e 2 antes de estender.

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Dataclass Inventory (core/inventory.py):
   1.1 Garantir/criar a dataclass `Inventory` com atributos numéricos inicializados em 0:
       seeds, pods, raw_beans, dried_beans, roasted_mass, chocolate, money, factory_level.
       (seeds pode vir da Sprint 2 — não recriar/zerar se já existir; apenas conferir.)
   1.2 Nesta sprint só `pods` e `raw_beans` são manipulados; os demais campos só são declarados.

2. Capacidade de carga no Player (entities/player.py):
   2.1 Criar o atributo `self.carrying` (número) = 0
       — quantidade de cabaças que o jogador carrega no momento.
   2.2 Criar o atributo `self.max_carry` (número) = 5
       — limite de cabaças carregáveis (valor inicial sugerido; documentar no REPORT).
   (Alternativa: manter campos correlatos no Inventory; escolha uma abordagem e documente
    no REPORT. O padrão recomendado é carrying/max_carry no Player.)

3. Métodos utilitários no Inventory (core/inventory.py):
   3.1 `add_pods(qtd)`: tenta adicionar `qtd` cabaças respeitando a capacidade de carga.
       Lógica:
       - calcular espaço livre = player.max_carry - player.carrying
       - adicionar min(qtd, espaço livre) a player.carrying e a self.pods
       - RETORNAR o quanto realmente coube, para a colheita saber se o inventário ficou cheio.
   3.2 `remove_pods(qtd)`: subtrai `qtd` de player.carrying e de self.pods,
       sem deixar abaixo de 0.
   3.3 `add_raw_beans(qtd)`: soma `qtd` a self.raw_beans (sementes cruas não ocupam
       a carga de cabaças — documentar essa decisão no REPORT).
   3.4 `is_carry_full()`: método utilitário que retorna True quando
       player.carrying >= player.max_carry.

4. Usar core/inventory.py na GameScene (importar e instanciar o Inventory),
   antes da lógica que vai consumi-lo.

5. Agrupar a lógica em métodos bem nomeados / docstring "Sistema de Inventário (S3-01)".

6. Adicionar testes em tests/ para a lógica pura (sem janela): add_pods respeita capacidade
   e retorna o quanto coube; remove_pods não fica negativo; add_raw_beans incrementa;
   is_carry_full sinaliza no limite.
```

---

## O que NÃO fazer nesta task

```
- NÃO implementar a interação de colheita com CacaoTree (é a TASK_02 / S3-02).
- NÃO criar a classe StationBreak nem a conversão pods → raw_beans (é a TASK_03 / S3-03).
- NÃO desenhar nem exibir contadores no HUD (é a TASK_04 / S3-04).
- NÃO usar recursos de sprints futuras (dried_beans, roasted_mass, chocolate, money apenas
  declarados, não manipulados nesta sprint).
- NÃO alterar a lógica de plantio/crescimento da Sprint 2.
- NÃO renomear atributos já existentes (seeds).
```

---

## Critérios de aceitação

Verifique cada item antes de gerar o relatório:

```
[ ] A dataclass Inventory existe com os atributos pods e raw_beans (iniciando em 0).
[ ] O Player possui `self.carrying` (=0) e `self.max_carry` (=5).
[ ] core/inventory.py é importado/instanciado na GameScene.
[ ] add_pods aumenta pods e player.carrying, mas nunca ultrapassa max_carry, e retorna
    quanto coube.
[ ] remove_pods diminui os valores e nunca fica negativo.
[ ] add_raw_beans incrementa raw_beans corretamente.
[ ] Quando player.carrying atinge max_carry, is_carry_full() retorna True.
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa (incluindo os testes de inventário adicionados aqui).
[ ] Qualquer função/atalho de debug temporário foi removido ou claramente comentado.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| TASK_02 (S3-02) Colheita | Usa add_pods e is_carry_full | Consumir os métodos de core/inventory.py |
| TASK_03 (S3-03) Estação de quebra | Usa remove_pods e add_raw_beans | Consumir os métodos de core/inventory.py |
| TASK_04 (S3-04) HUD | Lê pods, raw_beans, carrying, max_carry | Ler os atributos criados aqui |
| Sprint 4 (processamento) | Reaproveita o padrão de inventário; `Player.carrying` passa a representar o TIPO de item transportado (string), não a contagem de cabaças | Estender, não recriar; observar a transição de carrying (número → string) |

---

## Saída esperada

```
sprint_3/REPORT_01.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_3/REPORT_01.md` — relatório desta task (gerado ao finalizar)
- `PLANO_DE_IMPLEMENTACAO.md` seção 3.3 — definição do estado/dados (Inventory)
- `sprint_3/SPRINT_3_PLAN.md` — especificação resumida da TASK_01
- `CLAUDE.md` — instruções de operação e convenções
