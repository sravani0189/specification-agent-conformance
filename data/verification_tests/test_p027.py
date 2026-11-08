from django.conf import settings

if not settings.configured:
    settings.configure(
        INSTALLED_APPS=[],
        SECRET_KEY="verification-only",
    )

import django
django.setup()

from django.db import models
from django.forms.models import model_to_dict

class Sample(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    class Meta:
        app_label = "verification"

obj = Sample(name="Alice", age=25)

cases = [
    ("empty", [], {}),
    ("none", None, {"id": None, "name": "Alice", "age": 25}),
    ("selected", ["name"], {"name": "Alice"}),
]

failures = 0

for label, fields, expected in cases:
    actual = model_to_dict(obj, fields=fields)
    passed = actual == expected

    print(
        f"{label}: actual={actual}, "
        f"expected={expected}, PASS={passed}"
    )

    if not passed:
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL TESTS PASSED")
