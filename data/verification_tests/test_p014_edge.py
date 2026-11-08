import __main__
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from django.utils.autoreload import get_child_arguments

with tempfile.TemporaryDirectory() as tmp:
    script = Path(tmp) / "script.py"
    script.write_text("# test script\n")

    cases = [
        ("ordinary_script", None, str(script), "script"),
        (
            "directory_entry",
            SimpleNamespace(parent="", name="__main__"),
            tmp,
            "directory",
        ),
    ]

    for label, spec, entry, kind in cases:
        with (
            patch.object(__main__, "__spec__", spec),
            patch.object(sys, "argv", [entry, "runserver"]),
        ):
            try:
                result = get_child_arguments()

                if kind == "script":
                    passed = result[-2:] == [entry, "runserver"]
                else:
                    passed = result[-2:] == [entry, "runserver"]

                print(
                    f"{label}: result={result}, PASS={passed}"
                )
            except Exception as exc:
                print(
                    f"{label}: ERROR={type(exc).__name__}: {exc}"
                )
