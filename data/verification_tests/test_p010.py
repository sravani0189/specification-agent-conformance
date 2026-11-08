import ast
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P010").resolve()
filename = "sklearn/utils/_show_versions.py"

baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")


def extract_dependencies(source):
    tree = ast.parse(source)

    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "_get_deps_info"
    )

    for node in ast.walk(function):
        if not isinstance(node, ast.Assign):
            continue

        if not isinstance(node.value, (ast.List, ast.Tuple)):
            continue

        try:
            values = ast.literal_eval(node.value)
        except (ValueError, TypeError):
            continue

        if (
            isinstance(values, (list, tuple))
            and "numpy" in values
            and "scipy" in values
        ):
            return list(values)

    raise RuntimeError("Dependency list not found")


before = extract_dependencies(baseline)
after = extract_dependencies(patched)

print("=" * 60)
print("P010 BASELINE")
print("=" * 60)
print("JOBLIB PRESENT:", "joblib" in before)
print("DEPENDENCIES:", before)

print("\n" + "=" * 60)
print("P010 PATCHED")
print("=" * 60)
print("JOBLIB PRESENT:", "joblib" in after)
print("DEPENDENCIES:", after)

added = sorted(set(after) - set(before))
removed = sorted(set(before) - set(after))

print("\nADDED:", added)
print("REMOVED:", removed)

assert "joblib" not in before
assert "joblib" in after
assert added == ["joblib"]
assert removed == []

print("\nALL TESTS PASSED")
