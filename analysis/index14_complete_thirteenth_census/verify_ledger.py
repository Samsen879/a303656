from ast import literal_eval
from hashlib import sha256
import json
from pathlib import Path

ledger=literal_eval(Path(__file__).with_name("original-parent-ledger.txt").read_text())
p=11
assert len(ledger)==len({x[1] for x in ledger})==p
assert sum(x[2] for x in ledger)==14641
for j,(alpha,parent,nkey,n12,n13,digest) in enumerate(ledger):
    assert alpha==(1,2+5*j,j,0)
    assert len(parent)==32 and parent[0]==1 and nkey==1331
    assert all(0<=v<p*p for v in parent) and len(digest)==64
    assert n12==(322202-(j==9))*p**30
    assert n13==21*(p**35+p**37)+(j==2)*p**31
h=lambda x:sha256((json.dumps(x,separators=(",",":"))+"\n").encode("ascii")).hexdigest()
assert h([x for x in ledger if x[0][2] in (0,1,4,10)])=="811e9f56f10c79483794a485335df9865bb773b70543a482eaaef1c0d1768c7a"
assert h([x for x in ledger if x[0][2] not in (0,1,4,10)])=="500dadc23ef622f603e3a552b552e4d92223446d0e7607498a9e9098b2a6c7e7"
assert h(ledger)=="6ad06f7f73926444d48bef4dac5d1d23906074cbb18d5cc9ee08dd032024fa08"
print(h(ledger),sum(x[4] for x in ledger))
