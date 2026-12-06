"""Recover the one exact public JSON receipt from four ASCII payload parts."""
from base64 import b85decode
from hashlib import sha256
from pathlib import Path
from zlib import decompress

here=Path(__file__).resolve().parent
packed=b"".join(b"".join((here/f"receipt.b85.{i}").read_bytes().split())
               for i in range(1,5))
raw=decompress(b85decode(packed))
expected="5bf5873f112bda5a472a1ebbeb6b2fe2b3d9b2adba13fda27264cbc08c579153"
assert len(raw)==1401029 and sha256(raw).hexdigest()==expected
target=here/"receipt.json"
if target.exists():
    if target.read_bytes()!=raw:
        raise SystemExit("existing receipt.json has different bytes")
else:
    with target.open("xb") as f:
        f.write(raw)
print("Exact receipt restored:", expected)
