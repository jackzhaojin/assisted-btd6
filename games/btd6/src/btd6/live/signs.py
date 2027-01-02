"""The partner's emojis. The game shows one for a few seconds as a bubble on the map, above a round sign with the sender's number.
This finds the sign (P1, red: the host, who is Jack); what the bubble says is for the player to read off the picture."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

P1 = Path(__file__).with_name("p1.png")  # the upper part of the sign, 60 x 44 on the 1440 x 900 picture
SURE = 0.7  # lava and bloons reach 0.54 (Infernal, 2026-12-25)


class Signs:
    """`see` gives the place of a sign that has just appeared, once per appearance."""

    def __init__(self, every: float = 0.35, gone: float = 1.0):
        t = np.asarray(Image.open(P1).convert("RGB").resize((30, 22))).astype(np.float32)
        self.t = t - t.mean((0, 1))
        self.norm = float(np.sqrt((self.t**2).sum()))
        self.every, self.gone = every, gone
        self._looked = self._last = -1e9
        self.best = 0.0

    def find(self, image: Image.Image) -> tuple[float, tuple[int, int]]:
        """The best match on the left and middle of the map (the co-op panel has the same sign): how good, and where."""
        a = np.asarray(image.convert("RGB").resize((720, 450))).astype(np.float32)[20:430, 10:450]
        (h, w), one = self.t.shape[:2], np.ones(self.t.shape[:2], np.float32)
        size = (a.shape[0] + h, a.shape[1] + w)
        ones = np.conj(np.fft.rfft2(one, size))
        num = var = 0.0
        for c in range(3):
            f = np.fft.rfft2(a[:, :, c], size)
            num = num + np.fft.irfft2(f * np.conj(np.fft.rfft2(self.t[:, :, c], size)), size)
            var = var + np.fft.irfft2(np.fft.rfft2(a[:, :, c] ** 2, size) * ones, size) - np.fft.irfft2(f * ones, size) ** 2 / (h * w)
        r = (num / (np.sqrt(np.maximum(var, 1.0)) * self.norm))[: a.shape[0] - h, : a.shape[1] - w]
        j, i = np.unravel_index(int(r.argmax()), r.shape)
        return float(r[j, i]), (int((i + 10 + w / 2) * 2), int((j + 20 + h / 2) * 2))

    def see(self, image, now: float) -> tuple[int, int] | None:
        if now - self._looked < self.every or not isinstance(image, Image.Image):
            return None
        self._looked = now
        score, at = self.find(image)
        self.best = max(self.best, score)
        if score < SURE:
            return None
        new, self._last = now - self._last > self.gone, now
        return at if new else None
