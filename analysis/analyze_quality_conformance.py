from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Load datasets
# --------------------------------------------------

requirements = pd.read_csv(
    "annotations/pilot_requirements.csv"
)

conformance = pd.read_csv(
    "annotations/pilot_conformance.csv"
)

quality_columns = [
    "clarity",
    "completeness",
    "ambiguity",
    "verifiability",
]

# --------------------------------------------------
# 2. Merge by pilot ID
# --------------------------------------------------

assert requirements["pilot_id"].is_unique
assert conformance["pilot_id"].is_unique

df = requirements[
    ["pilot_id", "instance_id", *quality_columns]
].merge(
    conformance[
        ["pilot_id", "conformance_label"]
    ],
    on="pilot_id",
    how="inner",
    validate="one_to_one",
)

assert len(df) == 30, "Expected exactly 30 tasks"

for col in quality_columns:
    assert df[col].notna().all()
    assert df[col].isin([1, 2, 3]).all()

print("=" * 70)
print("REQUIREMENTS QUALITY VS IMPLEMENTATION CONFORMANCE")
print("=" * 70)

print("\nTOTAL TASKS:", len(df))

# --------------------------------------------------
# 3. Conformance distribution
# --------------------------------------------------

print("\nCONFORMANCE DISTRIBUTION")
print("-" * 70)

print(
    df["conformance_label"]
    .value_counts(dropna=False)
)

# --------------------------------------------------
# 4. Requirements-quality distribution
# --------------------------------------------------

print("\nREQUIREMENTS QUALITY DISTRIBUTION")
print("-" * 70)

for dimension in quality_columns:
    print(f"\n{dimension.upper()}")
    print(
        df[dimension]
        .value_counts()
        .sort_index()
    )

# --------------------------------------------------
# 5. Cross-tabulations
# --------------------------------------------------

print("\n" + "=" * 70)
print("QUALITY-CONFORMANCE CROSS-TABULATIONS")
print("=" * 70)

output_dir = Path("analysis/results")
output_dir.mkdir(parents=True, exist_ok=True)

for dimension in quality_columns:

    print("\n" + "-" * 70)
    print("DIMENSION:", dimension.upper())
    print("-" * 70)

    counts = pd.crosstab(
        df[dimension],
        df["conformance_label"]
    )

    percentages = pd.crosstab(
        df[dimension],
        df["conformance_label"],
        normalize="index"
    ) * 100

    print("\nCOUNTS:")
    print(counts)

    print("\nROW PERCENTAGES:")
    print(percentages.round(1))

    counts.to_csv(
        output_dir / f"{dimension}_counts.csv"
    )

    percentages.round(2).to_csv(
        output_dir / f"{dimension}_percentages.csv"
    )

# --------------------------------------------------
# 6. Binary full-conformance outcome
# --------------------------------------------------

# Exclude insufficient-evidence cases from
# the primary binary comparison.

valid = df[
    df["conformance_label"]
    != "INSUFFICIENT_EVIDENCE"
].copy()

valid["fully_conformant"] = (
    valid["conformance_label"] == "CONFORMANT"
).astype(int)

print("\n" + "=" * 70)
print("FULL CONFORMANCE BY REQUIREMENTS QUALITY")
print("=" * 70)

print("Tasks with determinate labels:", len(valid))
print(
    "Excluded insufficient-evidence tasks:",
    len(df) - len(valid)
)

summary_records = []

for dimension in quality_columns:

    summary = valid.groupby(
        dimension
    )["fully_conformant"].agg(
        ["count", "sum", "mean"]
    )

    summary["conformance_rate_pct"] = (
        summary["mean"] * 100
    )

    print("\nDIMENSION:", dimension.upper())
    print(
        summary[
            ["count", "sum", "conformance_rate_pct"]
        ].round(2)
    )

    for score, row in summary.iterrows():
        summary_records.append({
            "dimension": dimension,
            "score": score,
            "task_count": int(row["count"]),
            "conformant_count": int(row["sum"]),
            "conformance_rate_pct": round(
                row["conformance_rate_pct"], 2
            ),
        })

# --------------------------------------------------
# 7. Save results
# --------------------------------------------------

summary_df = pd.DataFrame(summary_records)

summary_df.to_csv(
    output_dir / "quality_conformance_summary.csv",
    index=False
)

df.to_csv(
    output_dir / "pilot_quality_conformance_merged.csv",
    index=False
)

print("\n" + "=" * 70)
print("ANALYSIS COMPLETED")
print("=" * 70)

print("\nSaved files:")
for path in sorted(output_dir.glob("*.csv")):
    print(" ", path)
