"""Ordenação por profundidade (z por Y).  [Sprint 1 / TASK_03]

A camada "Objects" é desenhada a cada frame em ordem crescente de ``depth``
(maior Y = mais à frente, desenhado por último). Cada entidade da camada expõe
uma propriedade ``depth`` (tipicamente a posição Y dos "pés").
"""

from __future__ import annotations

from typing import Iterable


def sort_by_depth(objects: Iterable) -> list:
    """Retorna os objetos ordenados por ``obj.depth`` crescente."""
    return sorted(objects, key=lambda obj: obj.depth)
