import ast
import subprocess
from pathlib import Path

import numpy as np
import pandas as pd

repo = Path("data/verification_worktrees/P011").resolve()
filename = "sklearn/ensemble/_iforest.py"


def get_source(label):
    if label == "BASELINE":
        return subprocess.run(
            ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    return (repo / filename).read_text(encoding="utf-8")


def extract_validation_block(source):
    tree = ast.parse(source)

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "IsolationForest"
    )

    fit = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "fit"
    )

    statements = fit.body

    index = next(
        i for i, node in enumerate(statements)
        if isinstance(node, ast.Assign)
        and any(
            isinstance(t, ast.Name) and t.id == "X"
            for t in node.targets
        )
        and isinstance(node.value, ast.Call)
        and isinstance(node.value.func, ast.Attribute)
        and node.value.func.attr == "_validate_data"
    )

    selected = [statements[index]]

    if index + 1 < len(statements):
        next_node = statements[index + 1]

        if (
            isinstance(next_node, ast.Expr)
            and isinstance(next_node.value, ast.Call)
            and isinstance(next_node.value.func, ast.Name)
            and next_node.value.func.id == "print"
        ):
            selected.append(next_node)
            index += 1

    if index + 1 < len(statements):
        next_node = statements[index + 1]

        if isinstance(next_node, ast.If):
            condition = ast.unparse(next_node.test)

            if "pd.DataFrame" in condition:
                selected.append(next_node)

    module = ast.fix_missing_locations(
        ast.Module(body=selected, type_ignores=[])
    )

    return compile(module, "<P011 validation block>", "exec")


class FakeEstimator:
    def _validate_data(self, X, **kwargs):
        if isinstance(X, pd.DataFrame):
            self.feature_names_in_ = np.asarray(
                X.columns,
                dtype=object
            )

        return np.asarray(X, dtype=np.float32)


X = pd.DataFrame({
    "a": [-1.1, 0.3, 0.5, 100.0]
})

for label in ("BASELINE", "PATCHED"):
    estimator = FakeEstimator()

    namespace = {
        "self": estimator,
        "X": X.copy(),
        "np": np,
        "pd": pd,
        "tree_dtype": np.float32,
    }

    code = extract_validation_block(get_source(label))
    exec(code, namespace)

    names = getattr(estimator, "feature_names_in_", None)

    print("\n" + "=" * 55)
    print(label)
    print("=" * 55)
    print("VALIDATED TYPE:", type(namespace["X"]).__name__)
    print("FEATURE_NAMES_IN:", names)
    print("FEATURE NAMES PRESERVED:", (
        names is not None and
        list(names) == ["a"]
    ))
