"""Áudio 8-bit.  [Sprint 5 / TASK_04]

Sistema robusto: tenta inicializar o mixer e carregar os efeitos/música de
``assets/audio/``. Se o mixer não estiver disponível (ex.: ambiente headless) ou
os arquivos não existirem, vira no-op silencioso — o jogo nunca quebra por áudio.
"""

from __future__ import annotations

from pathlib import Path

import pygame

_AUDIO_DIR = Path(__file__).resolve().parent.parent.parent.parent / "assets" / "audio"
_SFX = ("plant", "harvest", "process", "sell", "upgrade", "click")


class Audio:
    def __init__(self) -> None:
        self.enabled = False
        self.sounds: dict[str, pygame.mixer.Sound] = {}
        try:
            pygame.mixer.init()
        except pygame.error:
            return
        self.enabled = True
        for name in _SFX:
            path = _AUDIO_DIR / f"{name}.ogg"
            if path.exists():
                try:
                    self.sounds[name] = pygame.mixer.Sound(str(path))
                except pygame.error:
                    pass

    def play(self, name: str) -> None:
        snd = self.sounds.get(name)
        if self.enabled and snd is not None:
            snd.play()

    def play_music(self, filename: str = "music.ogg", volume: float = 0.4) -> None:
        if not self.enabled:
            return
        path = _AUDIO_DIR / filename
        if not path.exists():
            return
        try:
            pygame.mixer.music.load(str(path))
            pygame.mixer.music.set_volume(volume)
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass

    def stop_music(self) -> None:
        if self.enabled:
            pygame.mixer.music.stop()
