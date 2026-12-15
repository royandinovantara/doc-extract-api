import json

import mlflow
import pandas as pd
from datasets import load_dataset

from src.extract.rules import find_total, parse_amount
from src.ocr.baseline import run_ocr

N = 50  # jumlah struk validation yang diuji; naikkan ke 100 kalau sudah lancar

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


for use_pre in (False, True):
    name = "tesseract-" + ("preprocess" if use_pre else "raw")
    with mlflow.start_run(run_name=name):
        rows, correct, found, valid = [], 0, 0, 0
        for i, row in enumerate(ds):
            truth = gt_total(row)
            if truth is None:
                continue
            valid += 1
            text = run_ocr(row["image"], use_preprocess=use_pre)
            pred = find_total(text)
            found += pred is not None
            ok = pred == truth
            correct += ok
            rows.append({"idx": i, "truth": truth, "pred": pred, "ok": ok})

        mlflow.log_params({"ocr": "tesseract", "lang": "ind+eng",
                           "preprocess": use_pre, "n_images": valid})
        mlflow.log_metric("total_exact_match", correct / valid)
        mlflow.log_metric("total_found_rate", found / valid)

        pd.DataFrame(rows).to_csv(f"errors_{name}.csv", index=False)
        mlflow.log_artifact(f"errors_{name}.csv")
        print(f"{name}: exact match {correct}/{valid} = {correct/valid:.2%}, "
              f"total ditemukan {found}/{valid}")