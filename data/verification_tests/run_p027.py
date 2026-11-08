import os
import subprocess
import sys
import tempfile
import tarfile
import io
from pathlib import Path

repo = Path("data/verification_worktrees/P027").resolve()
test = Path("data/verification_tests/test_p027.py").resolve()

with tempfile.TemporaryDirectory() as tmp:
    baseline = Path(tmp) / "baseline"
    baseline.mkdir()

    archive = subprocess.run(
        ["git", "-C", str(repo), "archive", "HEAD"],
        capture_output=True,
        check=True,
    )

    with tarfile.open(fileobj=io.BytesIO(archive.stdout)) as tar:
        tar.extractall(baseline, filter="data")

    for label, source in [
        ("BASELINE", baseline),
        ("PATCHED", repo),
    ]:
        env = os.environ.copy()
        env["PYTHONPATH"] = str(source)

        result = subprocess.run(
            [sys.executable, str(test)],
            cwd=source,
            env=env,
            capture_output=True,
            text=True,
        )

        print(f"\n{'=' * 50}")
        print(label)
        print("=" * 50)
        print(result.stdout)

        if result.stderr:
            print("STDERR:", result.stderr)

        print("EXIT CODE:", result.returncode)
