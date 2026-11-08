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
    status = models.IntegerField(default=1)

    class Meta:
        app_label = "verification"


with connection.schema_editor() as editor:
    editor.create_model(Sample)

old_field = Sample._meta.get_field("status")

new_field = models.CharField(max_length=20, default="1")
new_field.set_attributes_from_name("status")

with connection.schema_editor(collect_sql=True) as editor:
    editor.alter_field(
        Sample,
        old_field,
        new_field,
        strict=True,
    )
    statements = editor.collected_sql

print("TYPE-CHANGE SQL COUNT:", len(statements))

for statement in statements:
    print("SQL:", statement)

assert len(statements) > 0, (
    "A real database field-type change must generate SQL."
)

print("CONTROL TEST PASSED")
