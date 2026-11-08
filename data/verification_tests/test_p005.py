from requests.auth import HTTPDigestAuth

cases = [
    ("unquoted", "auth"),
    ("quoted", '"auth"'),
    ("multiple", '"auth,auth-int"'),
]

failures = 0

for name, qop in cases:
    auth = HTTPDigestAuth("user", "password")

    auth.last_nonce = ""
    auth.nonce_count = 0

    auth.chal = {
        "realm": "testrealm",
        "nonce": "testnonce",
        "qop": qop,
        "algorithm": "MD5",
    }

    try:
        header = auth.build_digest_header(
            "GET",
            "http://example.com/protected"
        )

        supported = header is not None
        quoted_response = (
            'qop="auth"' in header
            if header else False
        )

        print(f"{name}:")
        print("  HEADER:", header)
        print("  SUPPORTED:", supported)
        print("  QOP_QUOTED:", quoted_response)

        if not supported:
            failures += 1

    except Exception as exc:
        print(
            f"{name}: ERROR={type(exc).__name__}: {exc}"
        )
        failures += 1

print("FAILED CASES:", failures)

if failures:
    raise SystemExit(1)

print("ALL CHALLENGE CASES SUPPORTED")
