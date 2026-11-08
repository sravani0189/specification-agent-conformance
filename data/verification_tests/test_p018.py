from unittest.mock import patch
from urllib.parse import parse_qs
import urllib.request

from _pytest.pastebin import create_new_paste

calls = []

class MockResponse:
    def read(self):
        return b'<a href="/raw/1234">Raw</a>'

def mock_urlopen(url, data=None):
    params = parse_qs(data.decode("ascii"))
    calls.append({
        "url": url,
        "params": params,
    })
    return MockResponse()

with patch.object(urllib.request, "urlopen", mock_urlopen):
    result = create_new_paste("sample pytest output")

assert len(calls) == 1

params = calls[0]["params"]
lexer = params.get("lexer", [None])[0]

print("URL:", calls[0]["url"])
print("LEXER:", lexer)
print("PASTE RESULT:", result)
print("REQUEST COUNT:", len(calls))

print("LEXER IS TEXT:", lexer == "text")
print(
    "EXPECTED URL:",
    result == "https://bpaste.net/show/1234"
)
