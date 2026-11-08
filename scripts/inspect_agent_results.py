import json
from pathlib import Path
from datasets import load_from_disk

# Load our 500 SWE-bench Verified tasks
dataset = load_from_disk("data/raw/swe_bench_verified")["test"]

# Load SWE-agent evaluation results
path = Path(
    "data/swebench_experiments/evaluation/verified/"
    "20240620_sweagent_claude3.5sonnet/results/results.json"
)

with path.open() as f:
    results = json.load(f)

task_ids = {task["instance_id"] for task in dataset}

print("=" * 60)
print("SWE-AGENT + CLAUDE 3.5 SONNET: RESULTS")
print("=" * 60)

print("\nTotal benchmark tasks:", len(task_ids))

print("\nRESULT CATEGORIES")
for key, value in results.items():
    if isinstance(value, (list, dict)):
        print(f"{key}: {len(value)}")
    else:
        print(f"{key}: {value}")

print("\nCATEGORY MATCHING")
for key, value in results.items():
    if isinstance(value, list):
        matched = task_ids.intersection(set(value))
        print(f"{key}: {len(matched)} matching tasks")

resolved = set(results.get("resolved", []))

print("\nResolved benchmark tasks:", len(task_ids & resolved))

print("\nSAMPLE RESOLVED TASKS")
for task_id in sorted(task_ids & resolved)[:10]:
    print(task_id)

print("\nRESULTS FILE:")
print(path)
