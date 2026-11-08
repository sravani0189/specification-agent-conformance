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


class Sample(models.Model):
    status = models.IntegerField(
        choices=[(1, "Old")],
        default=1,
    )

    class Meta:
        app_label = "verification"


with connection.schema_editor() as editor:
    editor.create_model(Sample)

old_field = Sample._meta.get_field("status")

new_field = models.IntegerField(
    choices=[(1, "New"), (2, "Other")],
    default=1,
)
new_field.set_attributes_from_name("status")

with connection.schema_editor(collect_sql=True) as editor:
    editor.alter_field(
        Sample,
        old_field,
        new_field,
        strict=True,
    )
    statements = editor.collected_sql

print("CHOICES-ONLY SQL COUNT:", len(statements))

for statement in statements:
    print("SQL:", statement)

print("CHOICES-ONLY NO-OP:", len(statements) == 0)
