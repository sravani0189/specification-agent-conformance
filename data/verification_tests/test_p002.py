from django.conf import settings

if not settings.configured:
    settings.configure(
        SECRET_KEY="verification-only",
        INSTALLED_APPS=[],
    )

import django
django.setup()

from django.db import models
from django.core.files.storage import Storage

calls = []

class CustomStorage(Storage):
    def _save(self, name, content):
        return name

    def exists(self, name):
        return False

def storage_factory():
    calls.append("called")
    return CustomStorage()

field = models.FileField(storage=storage_factory)

print("STORAGE TYPE:", type(field.storage).__name__)
print("FACTORY CALLS:", len(calls))
print("IS STORAGE INSTANCE:", isinstance(field.storage, Storage))

try:
    _, _, _, kwargs = field.deconstruct()
    print(
        "CALLABLE PRESERVED:",
        kwargs.get("storage") is storage_factory
    )
except Exception as exc:
    print("DECONSTRUCTION ERROR:", type(exc).__name__, str(exc))

try:
    field.storage.exists("example.txt")
    print("STORAGE OPERATION: PASS")
except Exception as exc:
    print("STORAGE OPERATION: FAIL")
    print("ERROR:", type(exc).__name__, str(exc))
