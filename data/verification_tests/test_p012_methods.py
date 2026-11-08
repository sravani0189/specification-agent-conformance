from unittest.mock import patch
from sympy import Matrix, symbols

a = symbols("a")
matrix = Matrix([
    [a, 1, 2, 3],
    [1, 2, 3, 4],
    [2, 3, 5, 7],
    [3, 4, 7, 11],
])

for method in ("bareiss", "berkowitz", "lu"):
    with patch.object(
        type(matrix),
        "_eval_det_berkowitz",
        wraps=matrix._eval_det_berkowitz
    ) as berkowitz:
        try:
            result = matrix.det(method=method)
            print(
                f"requested={method}, "
                f"berkowitz_called={berkowitz.called}, "
                f"result={result}"
            )
        except Exception as exc:
            print(
                f"requested={method}, "
                f"ERROR={type(exc).__name__}: {exc}"
            )
