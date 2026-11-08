from django.conf import settings

if not settings.configured:
    settings.configure(
        INSTALLED_APPS=[],
        SECRET_KEY="verification-only",
    )

import django
django.setup()

from django.db import models
from django.db.migrations.autodetector import MigrationAutodetector
from django.db.migrations.state import ProjectState


class CustomFKField(models.ForeignKey):
    def __init__(self, *args, **kwargs):
        kwargs["to"] = "testapp.HardcodedModel"
        super().__init__(*args, **kwargs)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        kwargs.pop("to", None)
        return name, path, args, kwargs


field = CustomFKField(on_delete=models.CASCADE)

autodetector = MigrationAutodetector(
    ProjectState(), ProjectState()
)

result = autodetector.only_relation_agnostic_fields(
    {"custom": field}
)

print("RESULT:", result)
print("TEST PASSED")
