import json
from pathlib import Path
from datasets import load_from_disk

dataset = load_from_disk("data/raw/swe_bench_verified")["test"]
tasks = {task["instance_id"]: task for task in dataset}

trajectory_dir = Path("data/agent_trajectories")
output_dir = Path("data/processed/agent_patches")
output_dir.mkdir(parents=True, exist_ok=True)

for path in sorted(trajectory_dir.glob("*.traj")):
    task_id = path.stem

    with path.open(encoding="utf-8") as f:
        trajectory = json.load(f)

    patch = trajectory.get("info", {}).get("submission")

    print("\n" + "=" * 65)
    print("TASK:", task_id)
    print("EXIT STATUS:", trajectory["info"].get("exit_status"))

    if not isinstance(patch, str) or not patch.strip():
        print("No submitted patch found.")
        continue

    output_path = output_dir / f"{task_id}.patch"
    output_path.write_text(patch, encoding="utf-8")

    changed_files = [
        line.removeprefix("diff --git a/").split(" b/")[0]
        for line in patch.splitlines()
        if line.startswith("diff --git a/")
    ]

    print("Patch saved:", output_path)
    print("Patch characters:", len(patch))
    print("Changed files:")
    for filename in changed_files:
        print(" -", filename)

    if task_id in tasks:
        print("Repository:", tasks[task_id]["repo"])

print("\nExtraction complete.")
