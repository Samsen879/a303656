from pathlib import Path
from base64 import b64decode
from hashlib import sha256
import json
for p in sorted(Path(__file__).parent.glob("pin-*.json")):
    j=json.loads(p.read_text())
    name=j["filename"]
    assert name in ("D13_fixed_U_linked_slopes_13adic.zip","D13_fixed_U_shallow_top_complement.zip")
    data=b64decode("".join(j["base64"]),validate=True)
    assert sha256(data).hexdigest()==j["sha256"]
    (p.parent/name).write_bytes(data)
