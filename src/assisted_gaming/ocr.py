"""Local text reading with Apple Vision. No model call, tens of milliseconds.

Vision's confidence never flags a misread on the fonts of games, so callers check readings against
what is plausible (cash cannot jump by an unexplained amount, prices come from a known table).
"""

from __future__ import annotations

from dataclasses import dataclass

from PIL import Image


@dataclass(frozen=True)
class Text:
    text: str
    conf: float
    x0: float
    y0: float
    x1: float
    y1: float  # in the pixels of the image that was read, y down

    @property
    def center(self) -> tuple[float, float]:
        return (self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2


def _cgimage(img: Image.Image):
    import Quartz

    rgba = img.convert("RGBA")
    data = rgba.tobytes()
    provider = Quartz.CGDataProviderCreateWithData(None, data, len(data), None)
    cs = Quartz.CGColorSpaceCreateDeviceRGB()
    return Quartz.CGImageCreate(
        rgba.width, rgba.height, 8, 32, rgba.width * 4, cs,
        Quartz.kCGImageAlphaPremultipliedLast, provider, None, False, Quartz.kCGRenderingIntentDefault,
    )


def read(img: Image.Image, offset: tuple[float, float] = (0, 0), scale: float = 1.0) -> list[Text]:
    """All text in the image. Boxes are mapped back by `offset` and `scale` so a crop can report
    positions in game points: game = offset + pixel / scale."""
    import Vision

    cg = _cgimage(img)
    req = Vision.VNRecognizeTextRequest.alloc().init()
    req.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    req.setUsesLanguageCorrection_(False)
    handler = Vision.VNImageRequestHandler.alloc().initWithCGImage_options_(cg, None)
    ok, err = handler.performRequests_error_([req], None)
    if not ok:
        return []
    out = []
    W, H = img.width, img.height
    for obs in req.results() or []:
        cand = obs.topCandidates_(1)
        if not cand:
            continue
        c = cand[0]
        bb = obs.boundingBox()  # normalized, origin bottom-left
        x0 = bb.origin.x * W
        x1 = (bb.origin.x + bb.size.width) * W
        y0 = (1 - bb.origin.y - bb.size.height) * H
        y1 = (1 - bb.origin.y) * H
        ox, oy = offset
        out.append(Text(str(c.string()), float(c.confidence()), ox + x0 / scale, oy + y0 / scale, ox + x1 / scale, oy + y1 / scale))
    return out
