from requests.utils import parse_dict_header
from requests.auth import HTTPDigestAuth

challenges = [
    'Digest realm="testrealm", nonce="testnonce", qop="auth"',
    'Digest realm="testrealm", nonce="testnonce", qop="auth,auth-int"',
    'Digest realm="testrealm", nonce="testnonce", qop=auth',
]

for challenge in challenges:
    parsed = parse_dict_header(challenge[7:])

    auth = HTTPDigestAuth("user", "password")
    auth.chal = parsed

    header = auth.build_digest_header(
        "GET",
        "http://example.com/protected"
    )

    print("CHALLENGE:", challenge)
    print("PARSED QOP:", repr(parsed.get("qop")))
    print("HEADER GENERATED:", header is not None)

    if header:
        print("RESPONSE QOP QUOTED:", 'qop="auth"' in header)
        print("RESPONSE QOP UNQUOTED:", 'qop=auth,' in header)

    print("-" * 50)
