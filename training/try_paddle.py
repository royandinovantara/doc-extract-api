import sys

from datasets import load_dataset

from src.ocr.paddle_ocr import run_ocr_paddle

idx = int(sys.argv[1])
ds = load_dataset("naver-clova-ix/cord-v2", split="validation")
print(run_ocr_paddle(ds[idx]["image"]))
