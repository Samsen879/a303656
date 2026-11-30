# join51.py
import base64, hashlib, json, sys, zlib
from pathlib import Path

def digest(x):
    return hashlib.sha256(
        (json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()

rows=[]
for name in sys.argv[1:]:
    [payload]=[l[9:] for l in Path(name).read_text().splitlines()
               if l.startswith("LEDGER64 ")]
    rows.extend(json.loads(zlib.decompress(base64.b64decode(payload))))
rows.sort()
assert len(rows)==len({digest(row[:2]) for row in rows})==211
assert digest([row[:3] for row in rows])==(
    "7e02e2fa4cebfed496ee41f6a351ac3e957cc10097a17c506c6d29f400859bd3")
assert digest(rows)==(
    "5acde32afc4a4951187c82c4b71994a508e7b6a687b86b1817a0a31988315855")
N=sum(row[-2] for row in rows)*11**23
assert N==31*11**36
print("K51",len(rows),N,digest(rows))
