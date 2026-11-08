import ast
import inspect
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P016").resolve()
filename = "xarray/core/dataarray.py"


def load_method(source):
    tree = ast.parse(source)

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "DataArray"
    )

    method = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "integrate"
    )

    # Remove annotations for isolated execution.
    method.returns = None

    for arg in method.args.args:
        arg.annotation = None

    method.decorator_list = []

    module = ast.fix_missing_locations(
        ast.Module(body=[method], type_ignores=[])
    )

    namespace = {}

    exec(
        compile(module, "<historical xarray>", "exec"),
        namespace
    )

    return namespace["integrate"]


class FakeDataset:
    def __init__(self):
        self.calls = []

    def integrate(self, coord, datetime_unit=None):
        self.calls.append((coord, datetime_unit))
        return {
            "integrated_coord": coord,
            "datetime_unit": datetime_unit,
        }


class FakeDataArray:
    def __init__(self):
        self.dataset = FakeDataset()

    def _to_temp_dataset(self):
        return self.dataset

    def _from_temp_dataset(self, result):
        return result


baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")

for label, source in [
    ("BASELINE", baseline),
    ("PATCHED", patched),
]:
    method = load_method(source)
    obj = FakeDataArray()

    print("\n" + "=" * 55)
    print(label)
    print("=" * 55)

    print("SIGNATURE:", inspect.signature(method))

    try:
        result = method(obj, coord="x")
        print("COORD KEYWORD: PASS")
        print("RESULT:", result)
        print("DELEGATED CALLS:", obj.dataset.calls)
    except TypeError as exc:
        print("COORD KEYWORD: FAIL")
        print("ERROR:", exc)

    obj = FakeDataArray()

    try:
        result = method(obj, dim="x")
        print("DIM KEYWORD: PASS")
        print("RESULT:", result)
    except TypeError as exc:
        print("DIM KEYWORD: FAIL")
        print("ERROR:", exc)

    obj = FakeDataArray()

    result = method(obj, "x", datetime_unit="s")

    print("POSITIONAL ARGUMENT: PASS")
    print("DATETIME UNIT:", result["datetime_unit"])
