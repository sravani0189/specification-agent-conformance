from django.conf import settings

if not settings.configured:
    settings.configure(
        SECRET_KEY="verification-only",
        INSTALLED_APPS=[],
        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": ":memory:",
            }
        },
    )

import django
django.setup()

from django.db import connection, models
from django.db.utils import NotSupportedError
from django.db.models.expressions import Value


class MetadataType(models.Model):
    label = models.CharField(max_length=100)
    filterable = models.BooleanField(default=False)

    class Meta:
        app_label = "verification"


class Metadata(models.Model):
    metadata_type = models.ForeignKey(
        MetadataType,
        on_delete=models.CASCADE
    )

    class Meta:
        app_label = "verification"


with connection.schema_editor() as editor:
    editor.create_model(MetadataType)
    editor.create_model(Metadata)


obj = MetadataType.objects.create(
    label="Example",
    filterable=False
)

Metadata.objects.create(metadata_type=obj)

# Test 1: Original reported bug.
try:
    count = Metadata.objects.filter(
        metadata_type=obj
    ).count()

    print("MODEL_INSTANCE_FILTER:", "PASS" if count == 1 else "FAIL")
except Exception as exc:
    print("MODEL_INSTANCE_FILTER: FAIL")
    print("ERROR:", type(exc).__name__, str(exc))


# Test 2: Preserve protection for non-filterable expressions.
class NonFilterableValue(Value):
    filterable = False


try:
    list(
        Metadata.objects.filter(
            id=NonFilterableValue(1)
        )
    )
    print("NON_FILTERABLE_EXPRESSION: ALLOWED")
except NotSupportedError:
    print("NON_FILTERABLE_EXPRESSION: REJECTED")
except Exception as exc:
    print("NON_FILTERABLE_EXPRESSION: OTHER_ERROR")
    print(type(exc).__name__, str(exc))
