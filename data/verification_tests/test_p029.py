import ast
import re
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P029").resolve()
filename = "astropy/io/ascii/qdp.py"


def load_line_type(source):
    tree = ast.parse(source)

    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "_line_type"
    )

    function.decorator_list = []

    module = ast.fix_missing_locations(
        ast.Module(body=[function], type_ignores=[])
    )

    namespace = {"re": re}

    exec(
        compile(module, "<historical qdp>", "exec"),
        namespace,
    )

    return namespace["_line_type"]


baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")

cases = [
    ("uppercase_serr", "READ SERR 1 2", "command"),
    ("lowercase_serr", "read serr 1 2", "command"),
    ("mixedcase_serr", "Read Serr 1 2", "command"),
    ("uppercase_terr", "READ TERR 1", "command"),
    ("lowercase_terr", "read terr 1", "command"),
    ("numeric_data", "1 0.5 1 0.5", "data,4"),
    ("invalid_command", "READ UNKNOWN 1", None),
]

for label, source in [
    ("BASELINE", baseline),
    ("PATCHED", patched),
]:
    line_type = load_line_type(source)

    print("\n" + "=" * 60)
    print(label)
    print("=" * 60)

    failures = 0

    for name, line, expected in cases:
        try:
            actual = line_type(line)
        except ValueError:
            actual = None

        passed = actual == expected

        print(
            f"{name}: actual={actual}, "
            f"expected={expected}, PASS={passed}"
        )

        if not passed:
            failures += 1

    print("FAILED CASES:", failures)

    if label == "PATCHED":
        assert failures == 0

print("\nALL PATCHED TESTS PASSED")
