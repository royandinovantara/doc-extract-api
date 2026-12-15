import sys

from datasets import load_dataset

from src.ocr.baseline import run_ocr

idx = int(sys.argv[1])
ds = load_dataset("naver-clova-ix/cord-v2", split="validation")
img = ds[idx]["image"]
img.save(f"case_{idx}.png")
print(run_ocr(img))