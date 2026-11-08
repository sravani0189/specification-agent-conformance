import io
import sys
import types
import importlib.util
import urllib.request
from urllib.error import HTTPError
from unittest.mock import patch
from pathlib import Path

repo = Path("data/verification_worktrees/P018").resolve()
module_path = repo / "src/_pytest/pastebin.py"

fake_pytest = types.ModuleType("pytest")
fake_pytest.hookimpl = lambda *a, **kw: lambda func: func
sys.modules["pytest"] = fake_pytest

spec = importlib.util.spec_from_file_location(
    "historical_pastebin", module_path
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

calls = []

def mock_urlopen(url, data=None):
    calls.append((url, data))

    raise HTTPError(
        url,
        400,
        "Bad Request",
        {},
        io.BytesIO(b"Bad Request")
    )

with patch.object(urllib.request, "urlopen", mock_urlopen):
    try:
        module.create_new_paste("sample pytest output")
        print("RESULT: NO_EXCEPTION")
    except HTTPError as exc:
        print("RESULT: HTTP_ERROR")
        print("HTTP STATUS:", exc.code)

print("REQUEST COUNT:", len(calls))
print("IDENTICAL REQUESTS:", (
    len(calls) == 2 and calls[0] == calls[1]
))
