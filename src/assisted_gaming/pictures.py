"""Small image helpers: crops in normalized coordinates and "did this area change" checks."""

from __future__ import annotations

import base64
import io

import numpy as np
from PIL import Image

Region = tuple[float, float, float, float]  # left, top, right, bottom as shares of the picture


def crop(img: Image.Image, region: Region) -> Image.Image:
    w, h = img.size
    x0, y0, x1, y1 = region
    return img.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))


def around(x: float, y: float, radius: float, aspect: float = 16 / 9) -> Region:
    """Square-ish region centered on a normalized point; radius is a fraction of width."""
    ry = radius * aspect
    return (max(0.0, x - radius), max(0.0, y - ry), min(1.0, x + radius), min(1.0, y + ry))


def difference(a: Image.Image, b: Image.Image, size: int = 48) -> float:
    """Mean absolute color difference (0-255) after shrinking both to size x size. Color, not
    brightness: a brown monkey on green grass can have the same brightness as the grass."""
    pa = np.asarray(a.convert("RGB").resize((size, size)), dtype=np.float32)
    pb = np.asarray(b.convert("RGB").resize((size, size)), dtype=np.float32)
    return float(np.abs(pa - pb).max(axis=2).mean())


def region_change(before: Image.Image, after: Image.Image, region: Region) -> float:
    return difference(crop(before, region), crop(after, region))


def changed_fraction(before: Image.Image, after: Image.Image, region: Region, pixel_threshold: int = 40) -> float:
    """Share of pixels in a region that changed a lot. Catches small, sharp changes (a tier
    pip lighting up) that an average over the region would wash out."""
    a = crop(before, region).convert("RGB")
    b = crop(after, region).convert("RGB")
    size = (max(1, a.width // 2), max(1, a.height // 2))
    pa = np.asarray(a.resize(size), dtype=np.int16)
    pb = np.asarray(b.resize(size), dtype=np.int16)
    return float((np.abs(pa - pb).max(axis=2) > pixel_threshold).mean())


def shrink(img: Image.Image, width: int) -> Image.Image:
    if img.width <= width:
        return img.copy()
    return img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)


def to_jpeg_b64(img: Image.Image, quality: int = 82) -> str:
    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="JPEG", quality=quality)
    return base64.b64encode(buf.getvalue()).decode()
