"""Tutorial educativo das etapas.  [Sprint 5 / TASK_03]

Overlay com uma sequência de telas que explica CADA etapa real da produção do
cacau → chocolate e onde ela acontece no jogo (valor educativo do relatório).
Navegável por teclado (←/→, Espaço/Enter avançar, ESC pular) e mouse. É um overlay
desenhado por cima da cena ativa (MainMenu ou GameScene), que pausa o gameplay.
"""

from __future__ import annotations

import pygame

from .. import settings

# (título, texto) — uma etapa real por tela, mapeada à mecânica/classe do jogo.
SCREENS = [
    ("1. Plantio",
     "Tudo comeca plantando a semente do cacaueiro no canteiro. "
     "No jogo: aperte E num Plot vazio para plantar (gasta 1 semente)."),
    ("2. Crescimento",
     "O cacaueiro cresce por estagios ao longo do tempo. "
     "No jogo: a CacaoTree evolui muda -> jovem -> madura por timer."),
    ("3. Colheita",
     "As cabacas (frutos) maduras sao colhidas da arvore. "
     "No jogo: aperte E numa CacaoTree madura para colher cabacas."),
    ("4. Quebra e extracao",
     "Quebra-se a cabaca para extrair as sementes + polpa. "
     "No jogo: leve as cabacas a StationBreak (vira sementes cruas)."),
    ("5. Fermentacao + Secagem",
     "As sementes fermentam (5-7 dias) e secam ao sol, criando o sabor. "
     "No jogo: deposite as sementes cruas na StationDry."),
    ("6. Torra + Moagem",
     "A torra desenvolve o aroma; a moagem vira massa/liquor de cacau. "
     "No jogo: leve as sementes secas a StationRoast."),
    ("7. Conchagem + Temperagem + Moldagem",
     "Refina-se a textura, cristaliza-se a manteiga e molda-se a barra. "
     "No jogo: a StationMold transforma a massa em chocolate."),
    ("8. Venda",
     "A barra pronta e vendida, virando dinheiro. "
     "No jogo: leve o chocolate ao Market e aperte E para vender."),
    ("9. Crescimento da fabrica",
     "Com o dinheiro, a fabrica cresce (mais capacidade/canteiros/area). "
     "No jogo: aperte U para abrir o menu de melhorias e investir."),
]


class Tutorial:
    def __init__(self) -> None:
        self.index = 0
        self.done = False
        self.font_title = pygame.font.SysFont("monospace", 26, bold=True)
        self.font_body = pygame.font.SysFont("monospace", 18)
        self.font_hint = pygame.font.SysFont("monospace", 15)

    # --- navegação -----------------------------------------------------------
    def _next(self) -> None:
        if self.index < len(SCREENS) - 1:
            self.index += 1
        else:
            self.done = True

    def _prev(self) -> None:
        self.index = max(0, self.index - 1)

    def handle_event(self, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_RIGHT, pygame.K_SPACE, pygame.K_RETURN):
            self._next()
        elif event.key in (pygame.K_LEFT, pygame.K_BACKSPACE):
            self._prev()
        elif event.key == pygame.K_ESCAPE:
            self.done = True

    # --- desenho -------------------------------------------------------------
    def _wrap(self, text: str, width: int) -> list[str]:
        words, lines, cur = text.split(), [], ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if self.font_body.size(trial)[0] <= width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def draw(self, surface: pygame.Surface) -> None:
        veil = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
        veil.fill((0, 0, 0, 180))
        surface.blit(veil, (0, 0))

        w, h = 720, 280
        panel = pygame.Rect(0, 0, w, h)
        panel.center = (settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2)
        pygame.draw.rect(surface, settings.PALETTE["panel"], panel, border_radius=10)
        pygame.draw.rect(surface, settings.PALETTE["accent"], panel, 3, border_radius=10)

        title_text, body_text = SCREENS[self.index]
        title = self.font_title.render(title_text, True, settings.PALETTE["accent"])
        surface.blit(title, (panel.left + 30, panel.top + 26))

        y = panel.top + 80
        for line in self._wrap(body_text, w - 60):
            surface.blit(self.font_body.render(line, True, settings.PALETTE["text"]),
                         (panel.left + 30, y))
            y += 26

        page = self.font_hint.render(
            f"{self.index + 1}/{len(SCREENS)}", True, settings.PALETTE["text"])
        surface.blit(page, page.get_rect(midbottom=(panel.centerx, panel.bottom - 40)))
        hint = self.font_hint.render(
            "<-/->: navegar    Espaco/Enter: avancar    ESC: pular",
            True, settings.PALETTE["text"])
        surface.blit(hint, hint.get_rect(midbottom=(panel.centerx, panel.bottom - 14)))
