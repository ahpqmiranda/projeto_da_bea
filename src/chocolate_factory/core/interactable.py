"""Interação por proximidade.  [Sprint 1 / TASK_04]

Sistema reutilizável: dado o jogador e um objeto, responde "está em alcance?"
para um raio de proximidade. Reusado por Plot, estações e Market nas próximas
sprints. As funções de distância são lógica pura (testáveis sem janela).
"""

from __future__ import annotations

import math

from ..settings import INTERACT_RADIUS


def distance(a, b) -> float:
    """Distância euclidiana entre dois pontos (qualquer par com índices [0]/[1])."""
    return math.hypot(a[0] - b[0], a[1] - b[1])


def in_range(a, b, radius: float = INTERACT_RADIUS) -> bool:
    """True se ``a`` está dentro de ``radius`` de ``b``."""
    return distance(a, b) <= radius


class Interactable:
    """Mixin para entidades interagíveis. Expõe o raio e o teste de alcance.

    A entidade que herda deste mixin precisa ter um atributo ``pos`` (com .x/.y
    ou indexável) representando sua posição de mundo.
    """

    interact_radius: float = INTERACT_RADIUS

    def is_in_range(self, point) -> bool:
        return in_range((self.pos[0], self.pos[1]), (point[0], point[1]),
                        self.interact_radius)
