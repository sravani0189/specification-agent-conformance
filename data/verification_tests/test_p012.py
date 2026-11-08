from sympy import Matrix, symbols, simplify

a = symbols("a")

for n in range(1, 7):
    matrix = Matrix([
        [i + a*j for i in range(n)]
        for j in range(n)
    ])

    expected = {
        1: 0,
        2: -a,
    }.get(n, 0)

    try:
        actual = matrix.det()
        passed = simplify(actual - expected) == 0

        print(
            f"n={n}: actual={actual}, "
            f"expected={expected}, PASS={passed}"
        )

    except Exception as exc:
        print(
            f"n={n}: ERROR={type(exc).__name__}: {exc}"
        )
