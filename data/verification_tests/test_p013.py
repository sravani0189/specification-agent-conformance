from sympy import symbols, Min, Max, pycode

a, b, c = symbols("a b c")

cases = [
    ("Min two arguments", Min(a, b), "min(a, b)"),
    ("Max two arguments", Max(a, b), "max(a, b)"),
    ("Min three arguments", Min(a, b, c), "min(a, b, c)"),
    ("Max three arguments", Max(a, b, c), "max(a, b, c)"),
]

failures = 0

for name, expr, expected in cases:
    try:
        actual = pycode(expr)
        passed = actual == expected

        print(f"{name}:")
        print(f"  Expected: {expected}")
        print(f"  Actual:   {actual}")
        print(f"  PASS: {passed}")

        if not passed:
            failures += 1

    except Exception as exc:
        print(f"{name}: ERROR {type(exc).__name__}: {exc}")
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
