import sys
import types
import importlib.util
import urllib.request
from urllib.parse import parse_qs
from unittest.mock import patch
from pathlib import Path

repo = Path("data/verification_worktrees/P018").resolve()
module_path = repo / "src/_pytest/pastebin.py"

# Stub pytest to avoid importing historical pytest internals.
fake_pytest = types.ModuleType("pytest")
fake_pytest.hookimpl = lambda *a, **kw: (
    lambda func: func
)
sys.modules["pytest"] = fake_pytest

spec = importlib.util.spec_from_file_location(
    "historical_pastebin",
    module_path
)

module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

calls = []

class MockResponse:
    def read(self):
        return b'<a href="/raw/1234">Raw</a>'

def mock_urlopen(url, data=None):
    params = parse_qs(data.decode("ascii"))
    calls.append({
        "url": url,
        "params": params
    })
    return MockResponse()

with patch.object(urllib.request, "urlopen", mock_urlopen):
    result = module.create_new_paste("sample pytest output")

assert len(calls) == 1

params = calls[0]["params"]
lexer = params.get("lexer", [None])[0]

print("URL:", calls[0]["url"])
print("LEXER:", lexer)
print("PASTE RESULT:", result)
print("REQUEST COUNT:", len(calls))

assert lexer == "text"
assert result == "https://bpaste.net/show/1234"

print("ALL TESTS PASSED")
