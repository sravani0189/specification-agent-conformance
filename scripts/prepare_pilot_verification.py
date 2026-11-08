from pathlib import Path
import subprocess
import pandas as pd

ROOT = Path.cwd()
COMMITS = pd.read_csv("annotations/pilot_base_commits.csv")
PATCHES = pd.read_csv("annotations/pilot_patch_review.csv")

REPOS = ROOT / "data/verification_repos"
WORKTREES = ROOT / "data/verification_worktrees"
WORKTREES.mkdir(parents=True, exist_ok=True)

def git(*args, cwd=None):
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        text=True,
        capture_output=True
    )

records = []

for _, task in COMMITS.iterrows():
    pilot_id = task["pilot_id"]
    repo = task["repo"]
    commit = task["base_commit"]

    source = REPOS / repo.replace("/", "_")
    target = WORKTREES / pilot_id

    if not source.exists():
        records.append({
            "pilot_id": pilot_id,
            "status": "REPOSITORY_NOT_AVAILABLE",
            "details": str(source)
        })
        continue

    if target.exists():
        records.append({
            "pilot_id": pilot_id,
            "status": "ALREADY_EXISTS",
            "details": str(target)
        })
        continue

    check = git("cat-file", "-e", f"{commit}^{{commit}}", cwd=source)

    if check.returncode != 0:
        records.append({
            "pilot_id": pilot_id,
            "status": "COMMIT_NOT_AVAILABLE",
            "details": commit
        })
        continue

    result = git(
        "worktree", "add", "--detach",
        str(target), commit,
        cwd=source
    )

    records.append({
        "pilot_id": pilot_id,
        "status": (
            "PREPARED" if result.returncode == 0
            else "PREPARATION_FAILED"
        ),
        "details": (
            str(target) if result.returncode == 0
            else result.stderr.strip()
        )
    })

output = Path("annotations/pilot_environment_preparation.csv")
pd.DataFrame(records).to_csv(output, index=False)

print("Environment preparation summary:")
print(pd.DataFrame(records)["status"].value_counts())
print("Saved:", output)
