import ast
from pathlib import Path

source = Path(
    "data/verification_tests/test_p009.py"
).read_text(encoding="utf-8")

tree = ast.parse(source)

# Reuse only the test harness definitions and compatibility setup.
cutoff = next(
    i for i, node in enumerate(tree.body)
    if isinstance(node, ast.Assign)
    and any(
        isinstance(t, ast.Name) and t.id == "baseline"
        for t in node.targets
    )
)

namespace = {"__file__": "data/verification_tests/test_p009.py"}

module = ast.fix_missing_locations(
    ast.Module(body=tree.body[:cutoff], type_ignores=[])
)

exec(compile(module, "<P009 harness>", "exec"), namespace)

load_method = namespace["load_method"]
FakeMixture = namespace["FakeMixture"]
repo = namespace["repo"]
np = namespace["np"]
warnings = namespace["warnings"]

import subprocess

filename = "sklearn/mixture/base.py"

baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")

X = np.zeros((4, 2))
failures = 0

for label, source in [("BASELINE", baseline), ("PATCHED", patched)]:
    method = load_method(source)

    for n_init, max_iter in [(1, 1), (2, 1), (2, 3)]:
        model = FakeMixture()
        model.n_init = n_init
        model.max_iter = max_iter

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            actual = method(model, X)

        expected = model.predict(X)
        passed = np.array_equal(actual, expected)

        print(
            f"{label}: n_init={n_init}, max_iter={max_iter}, "
            f"consistent={passed}, selected={model.selected}"
        )

        if label == "PATCHED" and not passed:
            failures += 1

assert failures == 0, f"{failures} patched cases failed"
print("ALL PATCHED EDGE CASES PASSED")
