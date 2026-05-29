"""Estação de processamento genérica.  [Sprint 4 / TASK_02 — peça-chave reutilizável]

Padrão comum a todas as estações da cadeia (quebra/fermentação/torra/moldagem):
input → timer (acumulado com `dt`) → output. As estações concretas em
``entities/station.py`` apenas mudam input_type, output_type, duração, cor e rótulo.

Estados:
  - idle    : livre (sem output disponível).
  - working : processando (busy=True).
  - done    : output disponível para ser pego.

A lógica de tempo/estado é independente da janela (testável). O desenho é um
placeholder 8-bit colorido por estado.
"""

from __future__ import annotations

import pygame

from .. import settings
from .interactable import Interactable

_DONE = (88, 206, 96)


class ProcessingStation(Interactable, pygame.sprite.Sprite):
    WIDTH = 48
    anchor = "midbottom"

    def __init__(self, world_pos, *, input_type, output_type, duration, color,
                 tag) -> None:
        super().__init__()
        self.pos = pygame.Vector2(world_pos)
        self.input_type = input_type
        self.output_type = output_type
        self.duration = float(duration)
        self.color = color
        self.tag = tag            # marcador curto (1-2 letras) só para distinguir
        self.busy = False
        self.timer = 0.0
        self.output = "none"
        self.cast_shadow = True
        self.image = self._render()

    @property
    def depth(self) -> float:
        return self.pos.y

    @property
    def progress(self) -> float:
        if self.busy:
            return min(1.0, self.timer / self.duration)
        return 1.0 if self.has_output() else 0.0

    def has_output(self) -> bool:
        return self.output != "none"

    def accepts(self, carry_type: str) -> bool:
        """True se pode receber `carry_type` agora (livre, sem output, tipo certo)."""
        return (carry_type == self.input_type
                and not self.busy
                and self.output == "none")

    def begin(self) -> None:
        """Inicia o processamento (consumo do input é feito por quem chama)."""
        self.busy = True
        self.timer = 0.0
        self.output = "none"
        self.image = self._render()

    def take_output(self) -> str:
        """Retira o output pronto e volta a ociosa. Retorna o tipo retirado."""
        taken = self.output
        self.output = "none"
        self.image = self._render()
        return taken

    def update(self, dt: float) -> None:
        if not self.busy:
            return
        self.timer += dt
        if self.timer >= self.duration:
            self.busy = False
            self.timer = 0.0
            self.output = self.output_type
            self.image = self._render()

    # --- aparência (placeholder 8-bit, sem fonte) ----------------------------
    def _render(self) -> pygame.Surface:
        w, h = self.WIDTH, 56
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        body = pygame.Rect(3, 14, w - 6, h - 16)
        pygame.draw.rect(surf, self.color, body, border_radius=4)
        # funil superior
        pygame.draw.polygon(surf, settings.PALETTE["ground_alt"],
                            [(10, 14), (w - 10, 14), (w - 16, 2), (16, 2)])
        pygame.draw.polygon(surf, settings.PALETTE["outline"],
                            [(10, 14), (w - 10, 14), (w - 16, 2), (16, 2)], 2)
        # borda por estado
        if self.busy:
            border = settings.PALETTE["accent"]
        elif self.has_output():
            border = _DONE
        else:
            border = settings.PALETTE["outline"]
        pygame.draw.rect(surf, border, body, 3, border_radius=4)
        # marcador de output pronto
        if self.has_output():
            pygame.draw.circle(surf, _DONE, (w // 2, h // 2), 6)
            pygame.draw.circle(surf, settings.PALETTE["outline"], (w // 2, h // 2), 6, 1)
        return surf
