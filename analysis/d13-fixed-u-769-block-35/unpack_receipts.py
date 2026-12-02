from base64 import b64decode
from hashlib import sha256
from gzip import decompress
import json
from pathlib import Path
p = Path(__file__).resolve().parent
info = json.loads((p/'pinned-receipts.json').read_text())
data = decompress(b64decode(''.join(info['gzip_base64']), validate=True))
assert sha256(data).hexdigest() == info['sha256']
(p/'block35_receipts.json').write_bytes(data)
