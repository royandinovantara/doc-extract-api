import cv2
import numpy as np

_ocr = None


def _get_ocr():
    global _ocr
    if _ocr is None:
        from paddleocr import PaddleOCR

        _ocr = PaddleOCR(
            lang="en",
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False,
        )
    return _ocr


def boxes_to_text(items, y_tol=0.6):
    """items: list of (x_left, y_center, height, text) -> teks per baris."""
    items = sorted(items, key=lambda it: it[1])
    lines, cur, cur_y, cur_h = [], [], None, None
    for x, yc, h, t in items:
        if cur and abs(yc - cur_y) > y_tol * cur_h:
            lines.append(cur)
            cur = []
        if not cur:
            cur_y, cur_h = yc, h
        cur.append((x, t))
    if cur:
        lines.append(cur)
    return "\n".join(" ".join(t for _, t in sorted(line)) for line in lines)


def run_ocr_paddle(img):
    """img: PIL.Image -> teks, satu baris per baris struk."""
    arr = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2BGR)
    res = _get_ocr().predict(arr)[0]
    items = []
    for poly, text in zip(res["rec_polys"], res["rec_texts"]):
        poly = np.asarray(poly)
        x1, x2 = poly[:, 0].min(), poly[:, 0].max()
        y1, y2 = poly[:, 1].min(), poly[:, 1].max()
        items.append((float(x1), float((y1 + y2) / 2), float(y2 - y1), text))
    return boxes_to_text(items)