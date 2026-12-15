import json

import mlflow
import pandas as pd
from datasets import load_dataset

from src.extract.rules import find_total, parse_amount
from src.ocr.paddle_ocr import run_ocr_paddle

N = 50

mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("baseline-ocr-regex")

ds = load_dataset("naver-clova-ix/cord-v2", split="validation").select(range(N))


def gt_total(row):
    gt = json.loads(row["ground_truth"])["gt_parse"]
    t = gt.get("total", {})
    if isinstance(t, list):
        t = t[0] if t else {}
    val = t.get("total_price") if isinstance(t, dict) else None
    return parse_amount(val) if isinstance(val, str) else None


with mlflow.start_run(run_name="paddleocr-en"):
    rows, correct, found, valid = [], 0, 0, 0
    for i, row in enumerate(ds):
        truth = gt_total(row)
        if truth is None:
            continue
        valid += 1
        pred = find_total(run_ocr_paddle(row["image"]))
        found += pred is not None
        ok = pred == truth
        correct += ok
        rows.append({"idx": i, "truth": truth, "pred": pred, "ok": ok})

    mlflow.log_params({"ocr": "paddleocr", "lang": "en", "preprocess": False,
                       "n_images": valid})
    mlflow.log_metric("total_exact_match", correct / valid)
    mlflow.log_metric("total_found_rate", found / valid)

    pd.DataFrame(rows).to_csv("errors_paddleocr.csv", index=False)
    mlflow.log_artifact("errors_paddleocr.csv")
    print(f"paddleocr: exact match {correct}/{valid} = {correct/valid:.2%}, "
          f"total ditemukan {found}/{valid}")