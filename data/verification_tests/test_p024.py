import ast
import sys
import types
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P024").resolve()
filename = "src/_pytest/python.py"

class ImportMismatchError(Exception):
    pass

class FakePath:
    ImportMismatchError = ImportMismatchError

    def __init__(self):
        self.calls = 0

    def pyimport(self, **kwargs):
        self.calls += 1
        raise ImportMismatchError(
            "test_example",
            "C:/Project/PIsys/test_example.py",
            "c:/project/pisys/test_example.py",
        )

    def __str__(self):
        return "C:/Project/PIsys/test_example.py"

class FakeConfig:
    def getoption(self, name):
        return "prepend"

class CollectError(Exception):
    pass

def load_method(source):
    tree = ast.parse(source)

    module_class = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "Module"
    )

    method = next(
        node for node in module_class.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "_importtestmodule"
    )

    namespace = {
        "sys": sys,
        "_pytest": types.SimpleNamespace(),
    }

    # The patched handler imports this helper.
    helper = types.ModuleType("_pytest.pathlib")
    helper.case_insensitive_path_compare = (
        lambda a, b: a.lower() == b.lower()
    )

    previous = sys.modules.get("_pytest.pathlib")
    sys.modules["_pytest.pathlib"] = helper

    try:
        code = compile(
            ast.Module(body=[method], type_ignores=[]),
            "<historical pytest>",
            "exec"
        )
        exec(code, namespace)
    finally:
        if previous is None:
            sys.modules.pop("_pytest.pathlib", None)
        else:
            sys.modules["_pytest.pathlib"] = previous

    return namespace["_importtestmodule"], helper

for label in ("BASELINE", "PATCHED"):
    if label == "BASELINE":
        source = subprocess.run(
            ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    else:
        source = (repo / filename).read_text()

    method, helper = load_method(source)

    fake_path = FakePath()
    fake_self = types.SimpleNamespace(
        fspath=fake_path,
        config=FakeConfig(),
        CollectError=CollectError,
    )

    previous = sys.modules.get("_pytest.pathlib")
    sys.modules["_pytest.pathlib"] = helper

    try:
        method(fake_self)
        outcome = "NO_EXCEPTION"
    except Exception as exc:
        outcome = type(exc).__name__
        print(f"{label}: EXCEPTION={outcome}")
        print(f"{label}: MESSAGE={exc}")
    finally:
        if previous is None:
            sys.modules.pop("_pytest.pathlib", None)
        else:
            sys.modules["_pytest.pathlib"] = previous

    print(f"{label}: PYIMPORT_CALLS={fake_path.calls}")
    print("-" * 60)
