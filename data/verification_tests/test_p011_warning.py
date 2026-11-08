import ast
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

repo = Path("data/verification_worktrees/P011")
source = (repo / "sklearn/base.py").read_text(encoding="utf-8")

tree = ast.parse(source)

base_estimator = next(
    node for node in tree.body
    if isinstance(node, ast.ClassDef)
    and node.name == "BaseEstimator"
)

method = next(
    node for node in base_estimator.body
    if isinstance(node, ast.FunctionDef)
    and node.name == "_check_feature_names"
)

method.decorator_list = []

module = ast.fix_missing_locations(
    ast.Module(body=[method], type_ignores=[])
)

def _get_feature_names(X):
    if isinstance(X, pd.DataFrame):
        return np.asarray(X.columns, dtype=object)
    return None

namespace = {
    "np": np,
    "warnings": warnings,
    "_get_feature_names": _get_feature_names,
}

exec(
    compile(module, "<historical feature validation>", "exec"),
    namespace
)

check_feature_names = namespace["_check_feature_names"]

class FakeEstimator:
    pass

cases = [
    ("BASELINE", np.array(["a"], dtype=object)),
    ("PATCHED", None),
]

for label, names in cases:
    estimator = FakeEstimator()

    if names is not None:
        estimator.feature_names_in_ = names
    else:
        estimator.feature_names_in_ = None

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")

        check_feature_names(
            estimator,
            np.array([[1.0]]),
            reset=False
        )

    print("\n" + "=" * 55)
    print(label)
    print("=" * 55)

    print("FEATURE_NAMES_IN:", names)
    print("WARNING COUNT:", len(caught))

    for warning in caught:
        print("WARNING:", str(warning.message))
