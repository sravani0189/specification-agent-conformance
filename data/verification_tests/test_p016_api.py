import ast
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P016").resolve()

def get_source(filename, baseline=False):
    if baseline:
        return subprocess.run(
            ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
            capture_output=True,
            text=True,
            check=True
        ).stdout

    return (repo / filename).read_text(encoding="utf-8")


def inspect_method(source, class_name):
    tree = ast.parse(source)

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == class_name
    )

    method = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "integrate"
    )

    arguments = [
        arg.arg for arg in method.args.args
    ]

    return method, arguments


for label, baseline in [
    ("BASELINE", True),
    ("PATCHED", False),
]:
    print("\n" + "=" * 60)
    print(label)
    print("=" * 60)

    for class_name, filename in [
        ("DataArray", "xarray/core/dataarray.py"),
        ("Dataset", "xarray/core/dataset.py"),
    ]:
        method, arguments = inspect_method(
            get_source(filename, baseline),
            class_name
        )

        print(class_name, "arguments:", arguments)

        if class_name == "DataArray":
            print("ACCEPTS coord:", "coord" in arguments)
            print("ACCEPTS dim:", "dim" in arguments)

            calls = [
                ast.unparse(node)
                for node in ast.walk(method)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "integrate"
            ]

            print("INTEGRATION DELEGATION:", calls)

    print("-" * 60)
