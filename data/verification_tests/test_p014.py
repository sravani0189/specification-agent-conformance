import sys
import __main__
from types import SimpleNamespace
from unittest.mock import patch

from django.utils.autoreload import get_child_arguments

cases = [
    (
        "custom_package",
        SimpleNamespace(
            parent="my_custom_package",
            name="my_custom_package.__main__",
        ),
        ["-m", "my_custom_package", "runserver"],
    ),
    (
        "nested_package",
        SimpleNamespace(
            parent="company.tools",
            name="company.tools.__main__",
        ),
        ["-m", "company.tools", "runserver"],
    ),
    (
        "standalone_module",
        SimpleNamespace(
            parent="",
            name="custom_module",
        ),
        ["-m", "custom_module", "runserver"],
    ),
]

failures = 0

for label, spec, expected_suffix in cases:
    with (
        patch.object(__main__, "__spec__", spec),
        patch.object(sys, "argv", ["entrypoint", "runserver"]),
    ):
        try:
            result = get_child_arguments()
            passed = result[-len(expected_suffix):] == expected_suffix

            print(
                f"{label}: result={result}, "
                f"expected_suffix={expected_suffix}, PASS={passed}"
            )

            if not passed:
                failures += 1

        except Exception as exc:
            print(
                f"{label}: ERROR={type(exc).__name__}: {exc}"
            )
            failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
