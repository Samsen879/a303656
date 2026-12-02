from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
root=Path(__file__).resolve().parent
names={"D13_fixed_U_qp2_periodic_mask_product.zip","D13_fixed_U_qp2_low_prime_split.zip","D13_fixed_U_qp2_stride_saturation.zip"}
items=json.loads((root/"pinned-parents.json").read_text())
assert {x["filename"] for x in items}==names and len(items)==3
for x in items:
    data=b64decode("".join(x["base64"]),validate=True)
    assert sha256(data).hexdigest()==x["sha256"]
    (root/x["filename"]).write_bytes(data)
