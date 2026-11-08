import ast
import subprocess
from pathlib import Path

repo = Path("data/verification_worktrees/P021").resolve()
filename = "lib/matplotlib/contour.py"


def get_source(label):
    if label == "BASELINE":
        return subprocess.run(
            ["git", "-C", str(repo), "show", f"HEAD:{filename}"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout

    return (repo / filename).read_text(encoding="utf-8")


def get_methods(source):
    tree = ast.parse(source)

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "ContourSet"
    )

    return {
        node.name: node
        for node in cls.body
        if isinstance(node, ast.FunctionDef)
    }


for label in ("BASELINE", "PATCHED"):
    methods = get_methods(get_source(label))

    print("\n" + "=" * 50)
    print(label)
    print("=" * 50)

    set_paths = methods.get("set_paths")
    collections = methods["collections"]

    if set_paths is not None:
        # Execute the actual set_paths method in isolation.
        isolated = ast.FunctionDef(
            name=set_paths.name,
            args=set_paths.args,
            body=set_paths.body,
            decorator_list=[],
            returns=set_paths.returns,
            type_comment=None,
        )

        namespace = {}
        module_ast = ast.Module(
            body=[isolated],
            type_ignores=[],
        )
        module_ast = ast.fix_missing_locations(module_ast)

        exec(
            compile(
                module_ast,
                "<isolated set_paths>",
                "exec",
            ),
            namespace,
        )

        class FakeContour:
            pass

        contour = FakeContour()
        old_paths = [object()]
        new_paths = [object(), object()]

        contour._paths = old_paths

        namespace["set_paths"](contour, new_paths)

        print(
            "SET_PATHS_REPLACED:",
            contour._paths is new_paths
        )
    else:
        print("SET_PATHS_EXISTS: False")

    decorators = [
        ast.unparse(node)
        for node in collections.decorator_list
    ]

    print(
        "COLLECTIONS_PROPERTY:",
        "property" in decorators
    )

    # Model Python's property descriptor behavior.
    def get_collections(self):
        return ["collection"]

    class Example:
        pass

    if "property" in decorators:
        Example.collections = property(get_collections)
    else:
        Example.collections = get_collections

    instance = Example()

    print(
        "COLLECTIONS_ACCESS_TYPE:",
        type(instance.collections).__name__
    )
    print(
        "COLLECTIONS_IS_METHOD:",
        callable(instance.collections)
    )
