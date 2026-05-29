# TASK_XX — [ID da Task] — [Título]

> **Leia CLAUDE.md antes de iniciar esta task.**
> Esta task é somente leitura. Não edite este arquivo.

---

## Identificação

| Campo | Valor |
|-------|-------|
| ID | SX-XX |
| Ciclo / Sprint | N |
| Projeto | Fábrica de Chocolate (Python/pygame) |
| Prioridade | P1 — Crítico |
| Pré-requisitos | [task(s) anterior(es) ou "Nenhum"] |
| Estimativa | ~Xh |

---

## Objetivo

[Uma frase clara descrevendo o que esta task entrega ao jogo.]

Exemplo: Criar o módulo `core/iso.py` com as funções de conversão grid↔tela isométrica e
cobri-las com testes em `tests/`, sem desenhar nada na tela ainda.

---

## Contexto — por que esta task existe

[2-4 linhas explicando o problema que esta task resolve e o ganho esperado.]

---

## Regra inviolável desta task

[Se for refatoração:]
> **ZERO lógica nova introduzida.** Apenas mover/renomear código existente.

[Se for feature:]
> **Implementar apenas o escopo descrito.** Não expandir para casos não listados.
> Recurso novo = task nova.

---

## Arquivos a ler (obrigatório antes de modificar qualquer coisa)

```
PLANO_DE_IMPLEMENTACAO.md   — seção(ões) relevante(s)
CLAUDE.md                   — convenções e Definition of Done
sprint_N/SPRINT_N_PLAN.md   — especificação resumida desta task
src/chocolate_factory/...   — módulos a entender/estender (listar os exatos)
```

---

## Escopo — o que fazer

Implementar em Python (`src/chocolate_factory/`), nesta ordem:

```
1. ...
2. ...
3. Adicionar/ajustar testes em tests/ quando a lógica for pura (sem janela).
```

---

## O que NÃO fazer nesta task

```
- NÃO ... (escopo de outra task)
- NÃO quebrar o loop/feature da sprint anterior.
```

---

## Critérios de aceitação

Verificar cada item antes de gerar o relatório:

```
[ ] `uv run chocolate-factory` abre e roda sem traceback no console.
[ ] `uv run pytest` passa.
[ ] [critérios específicos da feature, observáveis ao rodar o jogo]
```

---

## Impacto esperado em outras tasks

| Task | Impacto | Ação necessária |
|------|---------|-----------------|
| ... | ... | ... |

---

## Saída esperada

```
sprint_N/REPORT_XX.md    ← gerado ao finalizar (template em CLAUDE.md seção 6)
```

---

## Referências

- `sprint_N/REPORT_XX.md` — relatório desta task (gerado ao finalizar)
- `sprint_N/SPRINT_N_PLAN.md` — especificação resumida desta task
- `PLANO_DE_IMPLEMENTACAO.md` — arquitetura
- `CLAUDE.md` — instrução de operação do projeto
