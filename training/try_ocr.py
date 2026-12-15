from datasets import load_dataset
from src.ocr.baseline import run_ocr

ds = load_dataset("naver-clova-ix/cord-v2", split="validation")
for i in range(3):
    print(f"===== struk {i} =====")
    print(run_ocr(ds[i]["image"]))