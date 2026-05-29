# TASK_03 — S3-03 — Estação de quebra: extração de sementes e polpa

> **Leia CLAUDE.md e PLANO_DE_IMPLEMENTACAO.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | S3-03 |
| Ciclo / Sprint | 3 |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | TASK_01 (S3-01) e TASK_02 (S3-02) concluídas (há `pods` para processar) |
| Estimativa | ~3h |

---

## Objetivo

Criar a classe `StationBreak(pygame.sprite.Sprite)` e a mecânica de quebra: ao interagir levando
`pods`, a estação converte as cabaças em `raw_beans` (taxa definida, ex.: 1 cabaça → N sementes),
com timer/animação de quebra, consumindo as `pods` e creditando `raw_beans`. Representa a etapa
real de **quebrar a cabaça e extrair as sementes + polpa**.

---

## Contexto — por que esta task existe

Depois de colhidas (TASK_02), as cabaças precisam ser abertas para extrair as sementes — etapa
real indispensável da cadeia do cacau. Esta task cria a primeira estação de processamento do jogo
e fecha o miniloop "colher → quebrar → ter sementes cruas", preparando o material para a
fermentação/secagem da Sprint 4.

---

## Regra inviolável desta task

> **Cada etapa do jogo mapeia uma etapa real.** A estação só processa se o jogador chegar com
> cabaças (`pods`/`player.carrying` > 0). Não fermentar, secar nem torrar aqui — a saída é apenas
> `raw_beans` (sementes cruas). Usar os métodos de inventário da TASK_01 (não duplicar regra).

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
sprint_3/TASK_01_inventario.md          — métodos remove_pods e add_raw_beans, player.carrying
sprint_3/TASK_02_colheita.md            — como as pods são obtidas/carregadas
sprint_3/SPRINT_3_PLAN.md               — especificação resumida da TASK_03
PLANO_DE_IMPLEMENTACAO.md               — seção 3.2 (StationBreak), 3.4 (timer de processamento), seção 7
CLAUDE.md                               — convenções (classes Station*, station.busy/timer) e glossário
src/chocolate_factory/entities/station.py  — onde criar StationBreak
src/chocolate_factory/core/inventory.py    — métodos de inventário consumidos aqui
src/chocolate_factory/core/interactable.py — sistema de interação por proximidade (Sprint 1)
```

> Inspecionar o sistema de interação por proximidade (`core/interactable.py`, Sprint 1) e o
> padrão de atributos de estação previsto no plano (`station.busy`, `station.timer`).

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. Classe StationBreak (entities/station.py):
   1.1 Criar a classe StationBreak(pygame.sprite.Sprite) com sprite/placeholder 8-bit isométrico.
   1.2 Posicionar uma instância na GameScene, na camada de desenho "Objects"
       (sujeita à ordenação por Y).
   1.3 Criar atributos de instância: `self.busy` (bool, False) e `self.timer` (float, 0.0).

2. Interação:
   2.1 Reutilizar a interação por proximidade (core/interactable.py, Sprint 1) para detectar
       Player perto da estação.
   2.2 Exibir InteractPrompt ("aperte E para quebrar") quando perto da StationBreak.

3. Iniciar a quebra (lógica agrupada em método "Estação de Quebra (S3-03)"):
   3.1 Condição: tecla de interação (pygame.K_e) + Player perto da estação + player.carrying > 0
       + self.busy == False.
   3.2 Marcar self.busy = True e zerar self.timer.
   3.3 Tocar a animação de quebra da estação (ou animação de "processando").
   3.4 Se o jogador interagir sem cabaças (player.carrying == 0): feedback "sem cabaças",
       não iniciar o processo.

4. Processamento com timer:
   4.1 Enquanto self.busy, incrementar self.timer com dt (segundos), NÃO contagem de frames.
   4.2 Definir e documentar a duração da quebra (constante `BREAK_DURATION` ~2.0s) e a taxa de
       conversão (constante `BEANS_PER_POD` ~3 → 1 cabaça vira 3 sementes). Registrar no REPORT.

5. Concluir a quebra (quando self.timer >= BREAK_DURATION):
   5.1 Calcular sementes geradas = player.carrying * BEANS_PER_POD.
   5.2 Chamar inventory.add_raw_beans(sementes geradas).
   5.3 Chamar inventory.remove_pods(player.carrying) para zerar as cabaças carregadas
       (player.carrying = 0 e abater de self.pods).
   5.4 Resetar self.busy = False e self.timer = 0.0; voltar à animação ociosa.
   5.5 Feedback de conclusão (som/animação 8-bit).

6. Agrupar a lógica em método bem nomeado / docstring "Estação de Quebra (S3-03)".
```

---

## O que NÃO fazer nesta task

```
- NÃO criar as estações de fermentação/secagem/torra/moldagem (Sprint 4).
- NÃO implementar o sistema genérico de transporte de itens entre estações (Sprint 4 / TASK_01).
- NÃO desenhar os contadores do HUD (é a TASK_04 / S3-04) — feedback simples é ok.
- NÃO transformar raw_beans em dried_beans nem em qualquer recurso posterior.
- NÃO duplicar a regra de inventário: usar remove_pods/add_raw_beans de core/inventory.py.
- NÃO permitir iniciar nova quebra enquanto self.busy == True.
```

---

## Critérios de aceitação

Verifique cada item rodando `uv run chocolate-factory`:

```
[ ] A StationBreak existe na GameScene, na camada "Objects" (ordenada por Y).
[ ] Aproximar-se da estação mostra o prompt de quebra.
[ ] Interagir levando cabaças (player.carrying > 0) inicia a quebra (busy=True) com animação/timer.
[ ] Interagir sem cabaças não inicia o processo e dá feedback.
[ ] Ao concluir, `pods`/`player.carrying` são consumidas (zeradas) e `raw_beans` aumenta conforme
    a taxa documentada (BEANS_PER_POD).
[ ] Não é possível iniciar uma segunda quebra enquanto a primeira está em andamento.
[ ] Após concluir, a estação volta ao estado ocioso (busy=False, timer=0.0) e pode ser usada de novo.
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
```

---

## Impacto esperado em outras tasks/sprints

| Task / Sprint | Impacto | Ação necessária |
|---------------|---------|-----------------|
| TASK_01 (S3-01) | Consome remove_pods e add_raw_beans | Nenhuma (dependência) |
| TASK_02 (S3-02) | Recebe as pods colhidas | Nenhuma (dependência) |
| TASK_04 (S3-04) HUD | Mostra pods caindo e raw_beans subindo em tempo real | Ler atributos |
| Sprint 4 (processamento) | raw_beans é a entrada da fermentação/secagem | Reaproveitar padrão de estação |

---

## Saída esperada

```
sprint_3/REPORT_03.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_3/REPORT_03.md` — relatório desta task (gerado ao finalizar)
- `sprint_3/TASK_01_inventario.md` — métodos de inventário consumidos aqui
- `sprint_3/TASK_02_colheita.md` — origem das pods
- `PLANO_DE_IMPLEMENTACAO.md` seção 3.2/3.4 — StationBreak e timer de processamento
- `CLAUDE.md` — instruções de operação e glossário (Quebra/extração)
