#!/usr/bin/env python3
"""Extract the original signed state-58 chart and pin its receiver source."""
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent

def pinned(path, expected):
    source = path.read_bytes()
    if sha256(source).hexdigest() != expected:
        raise ValueError(f"unexpected source bytes for {path}")
    return source

receipt = json.loads(pinned(ROOT / "upstream-3342.json",
    "e2433f064d96b8d025755ca3b417545618970f7c9d6bb56de027e6f7d450db03"))
handoff = json.loads(pinned(ROOT / "upstream-3016-handoff.json",
    "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
pinned(Path(sys.argv[1]), "9fdf22eb2ee4cecf496c91fbb6a70dc965efc0043abca8214eacff4d0dd9f27f")
if (receipt["j"], receipt["key"], receipt["receiver"], receipt["aux_prime"],
    receipt["stock_order_inventory"], receipt["whole_key_excluded"]) != (
        1, [1649, 17], handoff["receiver_U_tag"], 4297, [[31, 33], [33, 31]], False):
    raise ValueError("unexpected original signed scope")
row = next(row for row in receipt["native_bands"] if row["state"] == 58)
lo, hi, stride = row["original_u"]
eLo, eHi = handoff["e_inclusive"]
E = handoff["denominator"] * 1649
if not eLo <= E * lo <= E * hi <= eHi or E * lo % 32 != 17:
    raise ValueError("invalid original physical or phase bounds")
print("namespace Native1649Data")
for k,v in dict(denominator=handoff["denominator"],eLo=eLo,eHi=eHi,
                uLo=lo,uHi=hi,stride=stride).items():
    print(f"def {k} : Int := {v}")
for i in row["rejected_intervals"]:
    if i["step"] != 4297 * stride or E*i["first_u"] % 4297 != i["e_mod_p"]:
        raise ValueError("unexpected singular slice")
    a,b,n = (i[k] for k in ("first_u","last_u","count"))
    print(f"def slice{i['e_mod_p']} : Int × Int × Nat := ({a}, {b}, {n})")
print("end Native1649Data")
