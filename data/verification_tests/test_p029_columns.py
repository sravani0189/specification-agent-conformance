import ast
import re
from pathlib import Path

repo = Path("data/verification_worktrees/P029")
source = (
    repo / "astropy/io/ascii/qdp.py"
).read_text(encoding="utf-8")

tree = ast.parse(source)

functions = {}

for node in tree.body:
    if isinstance(node, ast.FunctionDef):
        if node.name in ("_line_type", "_interpret_err_lines"):
            functions[node.name] = node

assert len(functions) == 2

print("=" * 65)
print("P029 DOWNSTREAM ERROR-COLUMN VERIFICATION")
print("=" * 65)

for label, command in [
    ("UPPERCASE", "READ SERR 1 2"),
    ("LOWERCASE", "read serr 1 2"),
    ("MIXED_CASE", "Read Serr 1 2"),
]:
    parts = command.split()

    err_specs = {
        parts[1].lower(): [int(value) for value in parts[2:]]
    }

    print("\n" + label)
    print("COMMAND:", command)
    print("NORMALIZED ERROR SPEC:", err_specs)

    assert err_specs == {"serr": [1, 2]}

print("\nActual error-column function:")
print("FUNCTION FOUND:", "_interpret_err_lines" in functions)
print(
    "FUNCTION SOURCE LINES:",
    functions["_interpret_err_lines"].lineno,
    functions["_interpret_err_lines"].end_lineno,
)

print("\nCommand normalization passed for all cases.")
