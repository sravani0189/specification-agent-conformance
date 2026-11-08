from django.conf import settings

if not settings.configured:
    settings.configure(
        SECRET_KEY="verification-only",
        INSTALLED_APPS=[],
    )

import django
django.setup()

from django.db.models import Expression, Func, Value, Case, OrderBy

cases = [
    ("Expression", Expression(), "django.db.models.Expression"),
    ("Func", Func(Value(1)), "django.db.models.Func"),
    ("Value", Value(1), "django.db.models.Value"),
    ("Case", Case(), "django.db.models.Case"),
    ("OrderBy", OrderBy(Value(1)), "django.db.models.OrderBy"),
]

failures = 0

for name, expression, expected in cases:
    try:
        actual = expression.deconstruct()[0]
        passed = actual == expected

        print(
            f"{name}: actual={actual}, "
            f"expected={expected}, PASS={passed}"
        )

        if not passed:
            failures += 1

    except Exception as exc:
        print(
            f"{name}: ERROR={type(exc).__name__}: {exc}"
        )
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
