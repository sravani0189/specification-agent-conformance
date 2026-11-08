import json
from pathlib import Path

import pandas as pd
from datasets import load_from_disk

root = Path("data")
trajectory_dir = root / "agent_trajectories"
output_dir = root / "processed"
patch_dir = output_dir / "agent_patches"

results_path = (
    root / "swebench_experiments/evaluation/verified/"
    "20240620_sweagent_claude3.5sonnet/results/results.json"
)

output_dir.mkdir(parents=True, exist_ok=True)
patch_dir.mkdir(parents=True, exist_ok=True)

dataset = load_from_disk(
    str(root / "raw/swe_bench_verified")
)["test"]

with results_path.open(encoding="utf-8") as f:
    results = json.load(f)

resolved = set(results.get("resolved", []))
no_generation = set(results.get("no_generation", []))
no_logs = set(results.get("no_logs", []))

records = []

for task in dataset:
    task_id = task["instance_id"]
    trajectory_path = trajectory_dir / f"{task_id}.traj"

    submission = None
    steps = None
    exit_status = None
    parse_error = False

    if trajectory_path.exists():
        try:
            with trajectory_path.open(encoding="utf-8") as f:
                trajectory = json.load(f)

            info = trajectory.get("info", {})
            submission = info.get("submission")
            steps = len(trajectory.get("trajectory", []))
            exit_status = info.get("exit_status")

        except (OSError, ValueError, TypeError):
            parse_error = True

    patch_available = (
        isinstance(submission, str)
        and bool(submission.strip())
    )

    if patch_available:
        patch_path = patch_dir / f"{task_id}.patch"
        patch_path.write_text(submission, encoding="utf-8")

    if task_id in resolved:
        status = "resolved"
    elif task_id in no_generation:
        status = "no_generation"
    elif task_id in no_logs:
        status = "no_logs"
    else:
        status = "not_resolved_or_unreported"

    records.append({
        "instance_id": task_id,
        "repo": task["repo"],
        "difficulty": task["difficulty"],
        "problem_statement": task["problem_statement"],
        "requirement_words": len(
            task["problem_statement"].split()
        ),
        "agent": "SWE-agent + Claude 3.5 Sonnet",
        "agent_patch": submission if patch_available else None,
        "patch_available": patch_available,
        "trajectory_available": trajectory_path.exists(),
        "trajectory_parse_error": parse_error,
        "trajectory_steps": steps,
        "exit_status": exit_status,
        "resolved": task_id in resolved,
        "evaluation_status": status,
    })

df = pd.DataFrame(records)

output_path = output_dir / "research_dataset.csv"
df.to_csv(output_path, index=False)

print("=" * 60)
print("RESEARCH DATASET CREATED")
print("=" * 60)
print("Total tasks:", len(df))
print("Unique tasks:", df["instance_id"].nunique())
print("Trajectories available:", df["trajectory_available"].sum())
print("Patches available:", df["patch_available"].sum())
print("Parse errors:", df["trajectory_parse_error"].sum())
print("Resolved:", df["resolved"].sum())

print("\nEvaluation statuses:")
print(df["evaluation_status"].value_counts().to_string())

print("\nSaved to:", output_path)
