"""Learn where the track is from where bloons actually move, and score spots by how much of
it a tower would cover.

During a round, bloons move only along the track, so per-pixel motion summed over many frames
draws the path. Projectiles also move, but they are spread out and brief; requiring motion in
many frames and smoothing the result keeps the path and drops them. Masks are saved per map so
the next game on that map starts with them.
"""

from __future__ import annotations

import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from assisted_gaming.engines.mac.core import Engine
from ..paths import RUNTIME
from .placement import PLAY

MASKS = RUNTIME / "track-masks"  # derived data, not memory


def record_motion(eng: Engine, seconds: float = 20.0, fps: float = 6.0) -> np.ndarray:
    """Count, per game point, how many frame pairs showed motion there."""
    prev = None
    counts = None
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        t = time.monotonic()
        f = eng.look(fast=True)
        g = f.rgb.astype(np.int16)
        if prev is not None:
            moved = np.abs(g - prev).sum(axis=2) > 60
            counts = moved.astype(np.uint16) if counts is None else counts + moved
        prev = g
        time.sleep(max(0.0, 1 / fps - (time.monotonic() - t)))
    return counts if counts is not None else np.zeros((900, 1440), np.uint16)


def noise(counts: np.ndarray, grow: int = 9) -> np.ndarray:
    """Pixels that move with no bloons on the map (lava, water, idle animations), grown a little.
    Record it between rounds and subtract it from the round's motion."""
    img = Image.fromarray(((counts >= 1) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(grow))
    return np.asarray(img) > 127


def to_mask(counts: np.ndarray, min_hits: int = 2, width: int = 9, quiet: np.ndarray | None = None) -> np.ndarray:
    m = counts >= min_hits
    if quiet is not None:
        m &= ~quiet
    x0, y0, x1, y1 = PLAY
    keep = np.zeros_like(m)
    keep[y0:y1, x0:x1] = True
    m &= keep
    img = Image.fromarray((m * 255).astype(np.uint8))
    img = img.filter(ImageFilter.MaxFilter(width)).filter(ImageFilter.MinFilter(width))  # close gaps
    img = img.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))  # drop specks
    return np.asarray(img) > 127


def merge(old: np.ndarray | None, new: np.ndarray) -> np.ndarray:
    return new if old is None else (old | new)


def save(map_slug: str, mask: np.ndarray, kind: str = "") -> Path:
    MASKS.mkdir(parents=True, exist_ok=True)
    p = MASKS / f"{map_slug}{kind}.png"
    Image.fromarray((mask * 255).astype(np.uint8)).save(p, optimize=True)
    return p


def load(map_slug: str, kind: str = "") -> np.ndarray | None:
    p = MASKS / f"{map_slug}{kind}.png"
    return (np.asarray(Image.open(p).convert("L")) > 127) if p.exists() else None


def overlay(img: Image.Image, mask: np.ndarray) -> Image.Image:
    """The frame with the learned track tinted magenta, for reading spots off by eye."""
    base = np.asarray(img.convert("RGB")).astype(np.float32)
    tint = np.array([255, 0, 255], np.float32)
    base[mask] = base[mask] * 0.45 + tint * 0.55
    return Image.fromarray(base.astype(np.uint8))


def coverage(mask: np.ndarray, gx: float, gy: float, radius: float) -> int:
    """Track points within `radius` of (gx, gy)."""
    r = int(radius)
    y0, y1 = max(0, int(gy) - r), min(mask.shape[0], int(gy) + r + 1)
    x0, x1 = max(0, int(gx) - r), min(mask.shape[1], int(gx) + r + 1)
    sub = mask[y0:y1, x0:x1]
    yy, xx = np.mgrid[y0:y1, x0:x1]
    return int((sub & (np.hypot(xx - gx, yy - gy) <= radius)).sum())
