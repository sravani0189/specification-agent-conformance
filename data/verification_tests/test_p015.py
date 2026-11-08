from sympy import (
    symbols, pi, asin, S, Rational, Lambda,
    ConditionSet, Contains, Interval, imageset
)

x, y, z, n = symbols("x y z n")

base = imageset(
    Lambda(n, 2*n*pi + asin(y)),
    S.Integers
)

condition = Contains(y, Interval(-1, 1))

original = ConditionSet(x, condition, base)

value = Rational(1, 3)

expected = imageset(
    Lambda(n, 2*n*pi + asin(value)),
    S.Integers
)

cases = [
    ("ordinary_subs", original.subs(y, value)),
    ("simultaneous_subs", original.subs(
        {y: value}, simultaneous=True
    )),
    ("xreplace", original.xreplace({y: value})),
    ("imageset_subs", base.subs(y, value)),
]

failures = 0

for name, actual in cases:
    passed = actual == expected

    print(
        f"{name}: "
        f"PASS={passed}, "
        f"TYPE={type(actual).__name__}"
    )

    if not passed:
        print("  Actual:", actual)
        print("  Expected:", expected)
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
