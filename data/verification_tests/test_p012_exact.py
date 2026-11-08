from sympy import Matrix, det, symbols, simplify

a = symbols("a")

for n in range(1, 7):
    matrix = Matrix([
        [i + a*j for i in range(n)]
        for j in range(n)
    ])

    expected = -a if n == 2 else 0

    try:
        result = det(matrix)
        correct = simplify(result - expected) == 0

        print(
            f"n={n} "
            f"correct={correct} "
            f"is_nan={result.has(float('nan')) if hasattr(result, 'has') else False}"
        )
    except Exception as exc:
        print(
            f"n={n} ERROR={type(exc).__name__}: {exc}"
        )
