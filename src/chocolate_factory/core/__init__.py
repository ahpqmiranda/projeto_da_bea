"""Sistemas reutilizáveis do jogo (equivalente às antigas "Extensões" GDevelop).

Cada arquivo é um sistema isolado e testável, criado uma vez e reusado por
várias entidades/cenas. Mapa do plano:

- ``iso``         — conversão grid<->tela isométrica 2:1.        [Sprint 1 / TASK_02]
- ``depth_sort``  — ordenação por profundidade (z por Y).        [Sprint 1 / TASK_03]
- ``interactable``— interação por proximidade + tecla.           [Sprint 1 / TASK_04]
- ``inventory``   — recursos, capacidade de carga, add/remove.   [Sprint 3 / TASK_01]
- ``carry``       — pegar/transportar/soltar itens (CarryItem).  [Sprint 4 / TASK_01]
- ``processing``  — estação genérica input->timer->output.       [Sprint 4 / TASK_02]
- ``economy``     — preço de venda, custo de upgrade.            [Sprint 5]
"""
