"""Gera efeitos sonoros e música 8-bit (ondas quadradas) com a stdlib.

Cria arquivos WAV em assets/audio/ sem dependências externas (sem numpy).
Rodar uma vez:  uv run python tools/gen_audio.py
"""

from __future__ import annotations

import math
import struct
import wave
from pathlib import Path

RATE = 22050
AMP = 9000
OUT = Path(__file__).resolve().parent.parent / "assets" / "audio"


def square(freq: float, dur: float, vol: float = 1.0) -> list[int]:
    n = int(RATE * dur)
    if freq <= 0:  # silêncio
        return [0] * n
    period = RATE / freq
    out = []
    for i in range(n):
        s = AMP * vol if (i % period) < (period / 2) else -AMP * vol
        # envelope simples para evitar clique
        fade = min(1.0, i / 200, (n - i) / 200)
        out.append(int(s * fade))
    return out


def write_wav(name: str, samples: list[int]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / name), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", max(-32767, min(32767, s)))
                                for s in samples))


def seq(notes: list[tuple[float, float]], vol: float = 1.0) -> list[int]:
    out: list[int] = []
    for freq, dur in notes:
        out += square(freq, dur, vol)
    return out


# Efeitos curtos
write_wav("click.wav", seq([(660, 0.05)]))
write_wav("plant.wav", seq([(440, 0.07), (660, 0.07)]))
write_wav("harvest.wav", seq([(660, 0.06), (880, 0.08)]))
write_wav("process.wav", seq([(330, 0.06), (392, 0.06), (330, 0.06)]))
write_wav("sell.wav", seq([(523, 0.07), (659, 0.07), (784, 0.1)]))
write_wav("upgrade.wav", seq([(523, 0.06), (659, 0.06), (784, 0.06), (1046, 0.12)]))

# Música: arpejo simples em loop (Dó maior / Lá menor)
_MELODY = [(262, 0.22), (330, 0.22), (392, 0.22), (330, 0.22),
           (294, 0.22), (349, 0.22), (440, 0.22), (349, 0.22),
           (220, 0.22), (262, 0.22), (330, 0.22), (262, 0.22),
           (196, 0.22), (247, 0.22), (294, 0.22), (247, 0.22)]
write_wav("music.wav", seq(_MELODY * 2, vol=0.5))

print(f"Áudio gerado em {OUT}")
