import re
from pathlib import Path

import pandas as pd

ROOT = Path("data/processed")
PATCH_DIR = ROOT / "agent_patches"
OUTPUT_DIR = Path("annotations")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

pilot = pd.read_csv("annotations/pilot_requirements.csv")

records = []

for _, task in pilot.iterrows():
    task_id = task["instance_id"]
    patch_path = PATCH_DIR / f"{task_id}.patch"

    patch = ""
    if patch_path.exists():
        patch = patch_path.read_text(
            encoding="utf-8", errors="replace"
        )

    changed_files = re.findall(
        r"^diff --git a/(.*?) b/.*$",
        patch,
        flags=re.MULTILINE
    )

    added = sum(
        line.startswith("+") and not line.startswith("+++")
        for line in patch.splitlines()
    )

    removed = sum(
        line.startswith("-") and not line.startswith("---")
        for line in patch.splitlines()
    )

    test_files = [
        f for f in changed_files
        if (
            Path(f).name.startswith("test_")
            or "/tests/" in f"/{f}"
            or f.startswith("tests/")
        )
    ]

    records.append({
        "pilot_id": task["pilot_id"],
        "instance_id": task_id,
        "repo": task["repo"],
        "problem_statement": task["problem_statement"],
        "patch_available": bool(patch.strip()),
        "changed_files": "; ".join(changed_files),
        "changed_file_count": len(changed_files),
        "added_lines": added,
        "removed_lines": removed,
        "test_files_changed": len(test_files),
        "agent_patch": patch,
    })

df = pd.DataFrame(records)

output = OUTPUT_DIR / "pilot_patch_review.csv"
df.to_csv(output, index=False)

print("=" * 65)
print("BATCH PATCH INSPECTION")
print("=" * 65)

print("Total pilot tasks:", len(df))
print("Patches available:", df["patch_available"].sum())
print("Patches missing:", (~df["patch_available"]).sum())

print("\nPatch statistics:")
print(
    df[[
        "changed_file_count",
        "added_lines",
        "removed_lines",
        "test_files_changed"
    ]].describe().round(2)
)

print("\nChanged files by task:")
print(
    df[[
        "pilot_id",
        "changed_file_count",
        "test_files_changed"
    ]].to_string(index=False)
)

print("\nSaved:", output)
