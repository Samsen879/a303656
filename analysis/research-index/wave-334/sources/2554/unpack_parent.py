from pathlib import Path
from base64 import b64decode
from hashlib import sha256
import json
p=Path(__file__).parent
d=json.loads((p/"pinned-parent.json").read_text())
assert d["filename"]=="D13_fixed_U_primitive_divisor_gap.zip"
b=b64decode("".join(d["base64"]),validate=True)
assert sha256(b).hexdigest()==d["sha256"]
(p/d["filename"]).write_bytes(b)
