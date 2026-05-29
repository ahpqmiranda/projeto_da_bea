"""Personagem controlável.  [Sprint 1 / TASK_03]

Movimento isométrico em 8 direções (WASD/setas) com ``dt`` (independente de FPS),
direção/animação placeholder por sentido e sombra simples. A âncora é a base
("pés"), então ``pos.y`` é usado na ordenação por profundidade (core/depth_sort).
"""

from __future__ import annotations

import math

import pygame

from .. import settings
from ..core.iso import iso_move_vector

# 8 direções em ordem de ângulo (tela: Y para baixo), 0° = Leste.
_DIRS = ["E", "SE", "S", "SW", "W", "NW", "N", "NE"]


class Player(pygame.sprite.Sprite):
    WIDTH = 30
    HEIGHT = 46

    def __init__(self, world_pos: tuple[float, float]) -> None:
        super().__init__()
        self.pos = pygame.Vector2(world_pos)  # posição dos pés (mundo)
        self.speed = settings.PLAYER_SPEED
        self.direction = "S"
        self.moving = False
        self.cast_shadow = True
        # Perna colheita→quebra (S3-01): nº de cabaças na mão e o limite.
        self.pods_carried = 0
        self.max_carry = settings.PLAYER_MAX_CARRY
        # Cadeia de processamento (S4-01): TIPO do item único transportado.
        # Valores: "none","raw_beans","dried_beans","roasted_mass","chocolate".
        self.carrying = "none"
        self.image = self._render()

    @property
    def depth(self) -> float:
        return self.pos.y

    # --- input -> direção em espaço de grid -----------------------------------
    @staticmethod
    def _grid_input(keys) -> tuple[int, int]:
        gdx = gdy = 0
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            gdx -= 1
            gdy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            gdx += 1
            gdy += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            gdx -= 1
            gdy += 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            gdx += 1
            gdy -= 1
        return gdx, gdy

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        gdx, gdy = self._grid_input(keys)
        if gdx == 0 and gdy == 0:
            self.moving = False
            return
        vx, vy = iso_move_vector(gdx, gdy)
        self.pos.x += vx * self.speed * dt
        self.pos.y += vy * self.speed * dt
        self.moving = True
        new_dir = _DIRS[round(math.degrees(math.atan2(vy, vx)) / 45) % 8]
        if new_dir != self.direction:
            self.direction = new_dir
            self.image = self._render()

    # --- aparência (placeholder 8-bit) ----------------------------------------
    def _render(self) -> pygame.Surface:
        w, h = self.WIDTH, self.HEIGHT
        surf = pygame.Surface((w, h), pygame.SRCALPHA)
        body = pygame.Rect(4, 10, w - 8, h - 12)
        pygame.draw.rect(surf, settings.PALETTE["player"], body, border_radius=4)
        pygame.draw.rect(surf, settings.PALETTE["outline"], body, 2, border_radius=4)
        # cabeça
        head = pygame.Rect(w // 2 - 7, 0, 14, 14)
        pygame.draw.ellipse(surf, settings.PALETTE["accent"], head)
        pygame.draw.ellipse(surf, settings.PALETTE["outline"], head, 2)
        # marcador de direção (para onde olha)
        ang = math.radians({"E": 0, "SE": 45, "S": 90, "SW": 135,
                            "W": 180, "NW": 225, "N": 270, "NE": 315}[self.direction])
        cx, cy = w // 2, h // 2
        mx = cx + math.cos(ang) * (w // 2 - 4)
        my = cy + math.sin(ang) * 6
        pygame.draw.circle(surf, settings.PALETTE["text"], (int(mx), int(my)), 3)
        return surf
