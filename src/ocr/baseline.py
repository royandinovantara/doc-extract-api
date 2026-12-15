import shutil

import cv2
import numpy as np
import pytesseract
from PIL import Image

_tess = shutil.which("tesseract")
if _tess:
    pytesseract.pytesseract.tesseract_cmd = _tess


def preprocess(img):
    gray = cv2.cvtColor(np.array(img.convert("RGB")), cv2.COLOR_RGB2GRAY)
    gray = cv2.fastNlMeansDenoising(gray, h=10)
    return cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 31, 15
    )


def run_ocr(img, use_preprocess=True, lang="ind+eng"):
    if isinstance(img, str):
        img = Image.open(img)
    data = preprocess(img) if use_preprocess else np.array(img.convert("L"))
    return pytesseract.image_to_string(data, lang=lang, config="--psm 6")