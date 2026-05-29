"""Cena principal de gameplay isométrico.

Camadas: Ground (tiles, com câmera) → Objects (Player, CarryItem, canteiros,
cacaueiros, estações, Market; depth sort + sombra) → UI (HUD, prompt, menu de
melhorias, tutorial, mensagens; sem câmera).

Loop completo (Sprints 2-5):
  plantar → crescer → colher → quebrar → fermentar/secar → torrar/moer →
  conchar/temperar/moldar → vender ($) → expandir a fábrica.
"""

from __future__ import annotations

import pygame

from .. import settings
from ..core import carry, economy
from ..core.depth_sort import sort_by_depth
from ..core.interactable import in_range
from ..core.inventory import Inventory
from ..core.iso import grid_to_screen
from ..entities.cacao_tree import CacaoTree
from ..entities.carry_item import CarryItem
from ..entities.market import Market
from ..entities.plot import Plot
from ..entities.player import Player
from ..entities.station import StationBreak, StationDry, StationMold, StationRoast
from ..entities.tile import Tile
from ..scene import Scene
from ..ui.hud import Hud
from ..ui.interact_prompt import InteractPrompt
from ..ui.tutorial import Tutorial
from ..ui.upgrade_menu import UpgradeMenu

_SCREEN_CENTER = pygame.Vector2(settings.SCREEN_WIDTH / 2, settings.SCREEN_HEIGHT / 2)

_PLOT_CELLS_INITIAL = [(2, 3), (3, 2)]
_PLOT_CELLS_LOCKED = [(2, 5), (4, 3), (2, 7), (5, 4)]
PODS_PER_TREE = 1

_MAX_CAPACITY_UPGRADES = 3
_MAX_AREA_UPGRADES = 3
_CAPACITY_SPEEDUP = 0.6  # cada compra multiplica a duração das estações por isto

_INDICATOR_COLORS = {
    "planted": (140, 200, 120),
    "growing": (232, 200, 96),
    "ripe": (88, 206, 96),
}


class GameScene(Scene):
    _tutorial_seen = False  # dispara o tutorial só na 1ª vez por execução

    def on_enter(self) -> None:
        self.font_hint = pygame.font.SysFont("monospace", 15)
        self.font_msg = pygame.font.SysFont("monospace", 22, bold=True)
        self.hud = Hud()
        self.inventory = Inventory()
        self.audio = getattr(self.game, "audio", None)

        self.area_margin = 0
        self.ground: list[Tile] = self._build_ground()

        self.player = Player(grid_to_screen(6, 6))
        self.plots = [Plot(grid_to_screen(c, r)) for c, r in _PLOT_CELLS_INITIAL]
        self.locked_plots = [Plot(grid_to_screen(c, r)) for c, r in _PLOT_CELLS_LOCKED]
        self.trees: list[CacaoTree] = []
        self.carry_item = CarryItem()

        self.station_break = StationBreak(grid_to_screen(6, 3))
        self.station_dry = StationDry(grid_to_screen(8, 4))
        self.station_roast = StationRoast(grid_to_screen(9, 6))
        self.station_mold = StationMold(grid_to_screen(10, 8))
        self.stations = [self.station_break, self.station_dry,
                         self.station_roast, self.station_mold]
        self.market = Market(grid_to_screen(8, 9))

        self.prompt = InteractPrompt()
        self.menu = UpgradeMenu()
        self.tutorial: Tutorial | None = None
        self._target = None
        self._msg = ""
        self._msg_t = 0.0
        self.up_capacity = 0
        self.up_plots = 0
        self.up_area = 0

        self.cam = pygame.Vector2(self.player.pos) - _SCREEN_CENTER

        if not GameScene._tutorial_seen:
            self.tutorial = Tutorial()
            GameScene._tutorial_seen = True
        if self.audio:
            self.audio.play_music()

    def _build_ground(self) -> list[Tile]:
        m = self.area_margin
        return [Tile(col, row, grid_to_screen(col, row))
                for row in range(-m, settings.GRID_ROWS + m)
                for col in range(-m, settings.GRID_COLS + m)]

    @property
    def _paused(self) -> bool:
        return self.menu.open or self.tutorial is not None

    # --- helpers de ação -----------------------------------------------------
    def _say(self, text: str) -> None:
        self._msg, self._msg_t = text, 1.4

    def _sfx(self, name: str) -> None:
        if self.audio:
            self.audio.play(name)

    def _try_plant(self, plot: Plot) -> None:
        if self.inventory.seeds <= 0:
            self._say("Sem sementes!")
            return
        self.inventory.seeds -= 1
        plot.state = "planted"
        tree = CacaoTree(plot)
        plot.tree = tree
        self.trees.append(tree)
        self._sfx("plant")
        self._say("Semente plantada")

    def _try_harvest(self, tree: CacaoTree) -> None:
        if self.inventory.is_carry_full(self.player):
            self._say("Carga cheia!")
            return
        got = self.inventory.add_pods(self.player, PODS_PER_TREE)
        if got <= 0:
            self._say("Carga cheia!")
            return
        tree.plot.state = "empty"
        tree.plot.tree = None
        self.trees.remove(tree)
        self._sfx("harvest")
        self._say(f"Colheu {got} cabaca(s)")

    def _pickup(self, station) -> None:
        item = station.take_output()
        self.player.carrying = item
        attr = carry.INVENTORY_ATTR.get(item)
        if attr:
            setattr(self.inventory, attr, getattr(self.inventory, attr) + 1)
        self._sfx("process")
        self._say(f"Pegou {carry.TYPE_LABELS.get(item, item)}")

    def _deposit_break(self) -> None:
        self.inventory.remove_pods(self.player, 1)
        self.station_break.begin()
        self._sfx("process")
        self._say("Quebrando...")

    def _deposit_chain(self, station) -> None:
        self.player.carrying = "none"
        station.begin()
        self._sfx("process")
        self._say("Depositado")

    def _try_sell(self) -> None:
        gain = economy.sell_price("chocolate", self.inventory.chocolate)
        if gain <= 0:
            return
        self.inventory.money += gain
        self.inventory.chocolate = 0
        self._sfx("sell")
        self._say(f"Vendeu! +${gain}")

    # --- melhorias (S5-02) ---------------------------------------------------
    def _upgrade_options(self) -> list[dict]:
        cap_on = self.up_capacity < _MAX_CAPACITY_UPGRADES
        plots_on = len(self.locked_plots) > 0
        area_on = self.up_area < _MAX_AREA_UPGRADES
        m = self.inventory.money
        cap_c = economy.upgrade_cost(self.up_capacity + 1)
        plots_c = economy.upgrade_cost(self.up_plots + 1)
        area_c = economy.upgrade_cost(self.up_area + 1)
        return [
            {"key": "capacity", "label": "Capacidade (estacoes +rapidas)",
             "cost": cap_c, "enabled": cap_on, "affordable": cap_on and m >= cap_c},
            {"key": "plots", "label": "Novos canteiros",
             "cost": plots_c, "enabled": plots_on, "affordable": plots_on and m >= plots_c},
            {"key": "area", "label": "Expandir area",
             "cost": area_c, "enabled": area_on, "affordable": area_on and m >= area_c},
        ]

    def _buy(self, index: int) -> None:
        opt = self._upgrade_options()[index]
        if not opt["enabled"]:
            return
        if not opt["affordable"]:
            self._say("Saldo insuficiente")
            return
        self.inventory.money -= opt["cost"]
        self.inventory.factory_level += 1
        key = opt["key"]
        if key == "capacity":
            self.up_capacity += 1
            for st in self.stations:
                st.duration *= _CAPACITY_SPEEDUP
            self._say("Capacidade aumentada!")
        elif key == "plots":
            self.up_plots += 1
            self.plots.append(self.locked_plots.pop(0))
            self._say("Novo canteiro liberado!")
        elif key == "area":
            self.up_area += 1
            self.area_margin += 2
            self.ground = self._build_ground()
            self._say("Area expandida!")
        self._sfx("upgrade")

    # --- input ---------------------------------------------------------------
    def handle_event(self, event: pygame.event.Event) -> None:
        if self.tutorial is not None:
            self.tutorial.handle_event(event)
            if self.tutorial.done:
                self.tutorial = None
            return
        if self.menu.open:
            idx = self.menu.handle_event(event)
            if idx is not None:
                self._sfx("click")
                self._buy(idx)
            return
        if event.type != pygame.KEYDOWN:
            return
        if event.key == pygame.K_ESCAPE:
            from .main_menu import MainMenu  # import tardio: evita ciclo
            if self.audio:
                self.audio.stop_music()
            self.game.replace_scene(MainMenu(self.game))
        elif event.key == pygame.K_u:
            self.menu.open = True
            self._sfx("click")
        elif event.key == pygame.K_e and self._target is not None:
            kind, obj, _ = self._target
            if kind == "plant":
                self._try_plant(obj)
            elif kind == "harvest":
                self._try_harvest(obj)
            elif kind == "pickup":
                self._pickup(obj)
            elif kind == "break":
                self._deposit_break()
            elif kind == "deposit":
                self._deposit_chain(obj)
            elif kind == "sell":
                self._try_sell()

    # --- update --------------------------------------------------------------
    def update(self, dt: float) -> None:
        if self._msg_t > 0:
            self._msg_t = max(0.0, self._msg_t - dt)
        if self._paused:
            return  # pausa o gameplay com menu/tutorial aberto

        self.player.update(dt)
        for plot in self.plots:
            plot.update(dt)
        for tree in self.trees:
            tree.update(dt)
        for st in self.stations:
            st.update(dt)
        carry.follow(self.player, self.carry_item, self.player.HEIGHT + 6)

        target = pygame.Vector2(self.player.pos) - _SCREEN_CENTER
        self.cam += (target - self.cam) * min(1.0, 10.0 * dt)

        self._target = self._pick_target()
        self.prompt.visible = self._target is not None

    def _pick_target(self):
        p = self.player.pos
        r = settings.INTERACT_RADIUS
        carrying = self.player.carrying
        cands = []
        if carrying == "none":
            for plot in self.plots:
                if plot.state == "empty" and in_range(p, plot.pos, r):
                    cands.append((p.distance_to(plot.pos), "plant", plot, "E  plantar"))
            for tree in self.trees:
                if tree.plot.state == "ripe" and in_range(p, tree.pos, r):
                    cands.append((p.distance_to(tree.pos), "harvest", tree, "E  colher"))
        for st in self.stations:
            if not in_range(p, st.pos, r):
                continue
            d = p.distance_to(st.pos)
            if carry.can_pickup(carrying, st.has_output()):
                cands.append((d, "pickup", st, "E  pegar"))
            elif (carrying == "none" and st is self.station_break
                  and not st.busy and not st.has_output()
                  and self.player.pods_carried > 0):
                cands.append((d, "break", st, "E  quebrar"))
            elif carry.can_deposit(st, carrying):
                cands.append((d, "deposit", st, "E  depositar"))
        if in_range(p, self.market.pos, r) and self.inventory.chocolate > 0:
            cands.append((p.distance_to(self.market.pos), "sell", self.market, "E  vender"))
        if not cands:
            return None
        _, kind, obj, label = min(cands, key=lambda c: c[0])
        return (kind, obj, label)

    # --- draw ----------------------------------------------------------------
    def _to_screen(self, pos: pygame.Vector2) -> tuple[int, int]:
        return int(pos.x - self.cam.x), int(pos.y - self.cam.y)

    def _draw_shadow(self, surface, obj) -> None:
        w = obj.WIDTH
        sw, sh = w, max(6, w // 2)
        shadow = pygame.Surface((sw, sh), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (*settings.PALETTE["shadow"], 90), shadow.get_rect())
        sx, sy = self._to_screen(obj.pos)
        surface.blit(shadow, shadow.get_rect(center=(sx, sy - sh // 2)))

    def draw(self, surface: pygame.Surface) -> None:
        surface.fill(settings.PALETTE["bg"])

        for tile in self.ground:
            sx, sy = self._to_screen(tile.pos)
            surface.blit(tile.image, tile.image.get_rect(center=(sx, sy)))

        objects = [self.player, self.market, *self.plots, *self.trees, *self.stations]
        if self.carry_item.visible:
            objects.append(self.carry_item)
        for obj in sort_by_depth(objects):
            if getattr(obj, "cast_shadow", False):
                self._draw_shadow(surface, obj)
            sx, sy = self._to_screen(obj.pos)
            anchor = getattr(obj, "anchor", "midbottom")
            surface.blit(obj.image, obj.image.get_rect(**{anchor: (sx, sy)}))
            if getattr(obj, "flash", 0) > 0:
                pygame.draw.circle(surface, settings.PALETTE["accent"],
                                   (sx, sy - obj.image.get_height()), 6, 2)

        for st in self.stations:
            if st.busy:
                sx, sy = self._to_screen(st.pos)
                bar = pygame.Rect(0, 0, 40, 6)
                bar.midbottom = (sx, sy - st.image.get_height() - 6)
                pygame.draw.rect(surface, settings.PALETTE["panel"], bar)
                fill = bar.copy()
                fill.width = int(bar.width * st.progress)
                pygame.draw.rect(surface, settings.PALETTE["accent"], fill)
                pygame.draw.rect(surface, settings.PALETTE["outline"], bar, 1)

        for plot in self.plots:
            color = _INDICATOR_COLORS.get(plot.state)
            if color is None:
                continue
            sx, sy = self._to_screen(plot.pos)
            top = sy - settings.TILE_HEIGHT - 28
            pygame.draw.circle(surface, color, (sx, top), 6)
            pygame.draw.circle(surface, settings.PALETTE["outline"], (sx, top), 6, 1)

        # UI (sem câmera).
        self.hud.draw(surface, self.inventory, self.player)
        if self._target is not None and not self._paused:
            _, obj, label = self._target
            sx, sy = self._to_screen(obj.pos)
            self.prompt.draw(surface, (sx, sy - settings.TILE_HEIGHT - 48), label)
        if self._msg_t > 0:
            msg = self.font_msg.render(self._msg, True, settings.PALETTE["accent"])
            surface.blit(msg, msg.get_rect(center=(settings.SCREEN_WIDTH // 2, 60)))
        hint = self.font_hint.render(
            "WASD: andar   E: interagir   U: melhorias   ESC: menu",
            True, settings.PALETTE["text"])
        surface.blit(hint, (16, settings.SCREEN_HEIGHT - 30))

        self.menu.draw(surface, self._upgrade_options())
        if self.tutorial is not None:
            self.tutorial.draw(surface)
