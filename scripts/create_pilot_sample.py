from pathlib import Path
import pandas as pd

SEED = 42
df = pd.read_csv("data/processed/research_dataset.csv")

resolved = df[
    (df["evaluation_status"] == "resolved")
    & (df["patch_available"])
]

other = df[
    (df["evaluation_status"] == "not_resolved_or_unreported")
    & (df["patch_available"])
]

sample = pd.concat([
    resolved.sample(n=15, random_state=SEED),
    other.sample(n=15, random_state=SEED),
], ignore_index=True)

sample = sample.sample(
    frac=1, random_state=SEED
).reset_index(drop=True)

sample.insert(
    0, "pilot_id",
    [f"P{i:03d}" for i in range(1, len(sample) + 1)]
)

Path("annotations").mkdir(exist_ok=True)

# Phase A: blind requirements-quality annotation
phase_a = sample[
    ["pilot_id", "instance_id", "repo",
     "problem_statement"]
].copy()

for column in [
    "clarity",
    "completeness",
    "ambiguity",
    "verifiability",
    "annotation_notes",
]:
    phase_a[column] = ""

phase_a.to_csv(
    "annotations/pilot_requirements.csv",
    index=False
)

# Private linkage file; do not use during Phase A
sample[
    ["pilot_id", "instance_id", "difficulty",
     "evaluation_status", "patch_available"]
].to_csv(
    "data/processed/pilot_outcome_key.csv",
    index=False
)

print("Pilot tasks:", len(sample))
print("Resolved:", (sample["evaluation_status"] == "resolved").sum())
print("Other submitted:", (
    sample["evaluation_status"] == "not_resolved_or_unreported"
).sum())

print("\nRepository distribution:")
print(sample["repo"].value_counts().to_string())

print("\nCreated:")
print("annotations/pilot_requirements.csv")
print("data/processed/pilot_outcome_key.csv")
