"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    sx, sy = img_w / 1000.0, img_h / 1000.0

    def clip(v: float, hi: int) -> int:
        return int(min(max(round(v), 0), hi))

    return [clip(x1 * sx, img_w), clip(y1 * sy, img_h), clip(x2 * sx, img_w), clip(y2 * sy, img_h)]


def _font(size: int):
    try:
        return ImageFont.load_default(size=size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def _valid_box(box) -> bool:
    return isinstance(box, (list, tuple)) and len(box) == 4


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(w, h) / 200))
    font = _font(max(12, round(min(w, h) / 30)))

    for label, box, color in (("GOLD", gold_box, GOLD_COLOR), ("PRED", pred_box, PRED_COLOR)):
        if not _valid_box(box):
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        tx0, ty0, tx1, ty1 = draw.textbbox((0, 0), label, font=font)
        tw, th = tx1 - tx0 + 2 * width, ty1 - ty0 + 2 * width
        # nhãn nằm trên cạnh trên của box; nếu sát mép trên thì đặt vào trong box
        lx = min(max(x1, 0), max(w - tw, 0))
        ly = y1 - th if y1 - th >= 0 else y1
        draw.rectangle([lx, ly, lx + tw, ly + th], fill=color)
        draw.text((lx + width - tx0, ly + width - ty0), label, fill=(255, 255, 255), font=font)

    if caption:
        tx0, ty0, tx1, ty1 = draw.textbbox((0, 0), caption, font=font)
        pad = width
        draw.rectangle([0, 0, tx1 - tx0 + 2 * pad, ty1 - ty0 + 2 * pad], fill=(0, 0, 0))
        draw.text((pad - tx0, pad - ty0), caption, fill=(255, 255, 255), font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, format="PNG")
    return out
