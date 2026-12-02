from base64 import b64decode
from hashlib import sha256
from pathlib import Path
import json
d=json.loads(Path('pinned-parent.json').read_text())
assert d['filename']=='D13_fixed_U_mixed_q_order_caps.zip'
v=b64decode(''.join(d['base64']),validate=True)
assert sha256(v).hexdigest()==d['sha256']
Path(d['filename']).write_bytes(v)
