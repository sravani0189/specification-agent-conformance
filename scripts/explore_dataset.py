from datasets import load_from_disk
from collections import Counter
from pathlib import Path
import pandas as pd

# Load the local dataset
ds = load_from_disk("data/raw/swe_bench_verified")
df = ds["test"].to_pandas()

# Create output directory
Path("results").mkdir(exist_ok=True)

print("=" * 60)
print("SWE-BENCH VERIFIED: INITIAL DATASET EXPLORATION")
print("=" * 60)

print("\nTotal tasks:", len(df))
print("Total repositories:", df["repo"].nunique())

print("\nTASKS PER REPOSITORY")
print(df["repo"].value_counts().to_string())

print("\nTASK DIFFICULTY DISTRIBUTION")
print(df["difficulty"].value_counts().to_string())

print("\nREQUIREMENT LENGTH (WORDS)")
df["requirement_words"] = (
    df["problem_statement"].fillna("").str.split().str.len()
)
print(df["requirement_words"].describe().to_string())

print("\nMISSING OR EMPTY REQUIREMENTS")
print(
    df["problem_statement"]
    .fillna("")
    .str.strip()
    .eq("")
    .sum()
)

# Save summary
summary = df[
    [
        "instance_id",
        "repo",
        "difficulty",
        "requirement_words",
        "problem_statement",
    ]
].copy()

summary.to_csv(
    "results/dataset_overview.csv",
    index=False
)

print("\nSaved: results/dataset_overview.csv")

print("\nFIRST FIVE TASKS")
for _, row in df.head(5).iterrows():
    print("-" * 60)
    print("ID:", row["instance_id"])
    print("Repository:", row["repo"])
    print("Difficulty:", row["difficulty"])
    print("Requirement words:", row["requirement_words"])
    print("Requirement preview:")
    print(str(row["problem_statement"])[:500])
    print()

