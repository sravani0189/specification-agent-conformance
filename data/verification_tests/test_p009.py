import ast
import subprocess
import warnings
from pathlib import Path

import numpy as np

# Compatibility with historical scikit-learn on NumPy 2.x.
if not hasattr(np, "infty"):
    np.infty = np.inf

repo = Path("data/verification_worktrees/P009").resolve()
filename = "sklearn/mixture/base.py"


def load_method(source):
    tree = ast.parse(source)

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "BaseMixture"
    )

    method = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "fit_predict"
    )

    method.decorator_list = []

    module = ast.fix_missing_locations(
        ast.Module(body=[method], type_ignores=[])
    )

    namespace = {
        "np": np,
        "warnings": warnings,
        "ConvergenceWarning": UserWarning,
        "_check_X": lambda X, *args, **kwargs: X,
        "check_random_state": lambda seed: seed,
    }

    exec(compile(module, "<historical mixture>", "exec"), namespace)
    return namespace["fit_predict"]


class FakeMixture:
    n_components = 2
    n_init = 2
    warm_start = False
    max_iter = 1
    tol = 0
    random_state = 0
    verbose = 0

    def __init__(self):
        self.current_init = -1
        self.selected = None

    def _check_initial_parameters(self, X):
        pass

    def _print_verbose_msg_init_beg(self, init):
        pass

    def _print_verbose_msg_iter_end(self, n_iter, change):
        pass

    def _print_verbose_msg_init_end(self, lower_bound):
        pass

    def _initialize_parameters(self, X, random_state):
        self.current_init += 1

    def _e_step(self, X):
        labels = (
            [0, 0, 1, 1]
            if self.current_init == 0
            else [1, 1, 0, 0]
        )

        log_resp = np.full((4, 2), -10.0)

        for i, label in enumerate(labels):
            log_resp[i, label] = 0.0

        return 0.0, log_resp

    def _m_step(self, X, log_resp):
        pass

    def _compute_lower_bound(self, log_resp, log_prob_norm):
        return 10.0 if self.current_init == 0 else 1.0

    def _get_parameters(self):
        return self.current_init

    def _set_parameters(self, params):
        self.selected = params

    def predict(self, X):
        if self.selected == 0:
            return np.array([0, 0, 1, 1])
        return np.array([1, 1, 0, 0])


baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")

X = np.zeros((4, 2))
expected = np.array([0, 0, 1, 1])

for label, source in [
    ("BASELINE", baseline),
    ("PATCHED", patched),
]:
    method = load_method(source)
    model = FakeMixture()

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        actual = method(model, X)

    passed = np.array_equal(actual, expected)

    print("\n" + "=" * 50)
    print(label)
    print("=" * 50)
    print("BEST INITIALIZATION:", model.selected)
    print("FIT_PREDICT LABELS:", actual.tolist())
    print("EXPECTED LABELS:", expected.tolist())
    print("CONSISTENT:", passed)
