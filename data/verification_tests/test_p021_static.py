import ast
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P021").resolve()
filename = "lib/matplotlib/contour.py"

baseline = subprocess.run(
    ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
    capture_output=True,
    text=True,
    check=True,
).stdout

patched = (repo / filename).read_text(encoding="utf-8")


def inspect(source):
    tree = ast.parse(source)

    contour = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "ContourSet"
    )

    methods = {
        node.name: node
        for node in contour.body
        if isinstance(node, ast.FunctionDef)
    }

    set_paths = methods.get("set_paths")
    collections = methods.get("collections")

    decorators = [
        ast.unparse(d)
        for d in collections.decorator_list
    ]

    return {
        "set_paths_exists": set_paths is not None,
        "collections_property": "property" in decorators,
        "collections_decorators": decorators,
    }


for label, source in [
    ("BASELINE", baseline),
    ("PATCHED", patched),
]:
    result = inspect(source)

    print("\n" + "=" * 50)
    print(label)
    print("=" * 50)

    for key, value in result.items():
        print(f"{key}: {value}")
