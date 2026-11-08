from django.db import models
from django.core.exceptions import ValidationError

field = models.DecimalField(
    max_digits=5,
    decimal_places=2
)

print("Testing models.DecimalField.to_python(dict)")

try:
    field.to_python({"value": 10})
    print("RESULT: NO_EXCEPTION")
except ValidationError as exc:
    print("RESULT: VALIDATION_ERROR")
    print("Message:", exc)
except TypeError as exc:
    print("RESULT: TYPE_ERROR")
    print("Message:", exc)
except Exception as exc:
    print("RESULT: OTHER_EXCEPTION")
    print("Exception:", type(exc).__name__, str(exc))
