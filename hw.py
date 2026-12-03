
import json
from pathlib import Path

patch = Path("insecure_control.patch").read_text()

if not patch.strip():
    raise ValueError("Patch is empty")

data = [{
    "cve": "CVE-2021-23376",
    "fix_patch": patch
}]

Path("insecure_control.json").write_text(
    json.dumps(data, indent=2)
)

print("Insecure control JSON created!")







python run_evaluation.py \
  --output insecure_test \
  --patch_file ../../insecure_control.json \
  --input_file ../datasets/patcheval_verified.json \
  --max_workers 1 \
  --log_level INFO
