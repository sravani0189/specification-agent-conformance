from sympy import (
    symbols, ConditionSet, Contains,
    Interval, FiniteSet, S
)

x, y = symbols("x y")

base = FiniteSet(1, 2, 3)
original = ConditionSet(
    x,
    Contains(y, Interval(0, 5)),
    base
)

cases = [
    ("condition_true", 2, base),
    ("condition_false", 10, S.EmptySet),
]

for name, value, expected in cases:
    try:
        actual = original.subs(y, value)
        passed = actual == expected

        print(
            f"{name}: "
            f"actual={actual}, "
            f"expected={expected}, "
            f"PASS={passed}"
        )
    except Exception as exc:
        print(
            f"{name}: ERROR={type(exc).__name__}: {exc}"
        )
