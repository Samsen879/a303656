"""Recover the one exact public JSON receipt from pinned ASCII payload parts."""
from base64 import b85decode
from hashlib import sha256
from pathlib import Path
from zlib import decompress

here=Path(__file__).resolve().parent
packed=b"".join(b"".join((here/f"receipt.b85.{i}").read_bytes().split())
               for i in range(1,5))
raw=decompress(b85decode(packed))
expected="ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192"
assert len(raw)==1235574 and sha256(raw).hexdigest()==expected
target=here/"receipt.json"
if target.exists():
    if target.read_bytes()!=raw:
        raise SystemExit("existing receipt.json has different bytes")
else:
    with target.open("xb") as f:
        f.write(raw)
print("Exact receipt restored:", expected)
