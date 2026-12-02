from pathlib import Path
from base64 import b64decode
from hashlib import sha256
import json
path=Path(__file__).parent
data=json.loads((path/"pinned-parent.json").read_text())
assert data["filename"]=="D13_fixed_U_common_order_bridge.zip"
archive=b64decode("".join(data["base64"]),validate=True)
assert sha256(archive).hexdigest()==data["sha256"]
(path/data["filename"]).write_bytes(archive)
