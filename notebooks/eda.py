from datasets import load_dataset
import json

ds = load_dataset("naver-clova-ix/cord-v2")
print(ds)

sample = ds["train"][0]
print(sample.keys())

gt = json.loads(sample["ground_truth"])
print(json.dumps(gt["gt_parse"], indent=2, ensure_ascii=False))

sample["image"].show()