"""Resume the frozen #1134 driver from an ordered prefix of completed FAST rows."""
import ast
from hashlib import sha1
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
source = here / "sources/1134/verify.py"
blob = source.read_bytes()
header = b"blob "+str(len(blob)).encode()+b"\0"
assert sha1(header+blob).hexdigest()=="18264ecec27ace1659c3a3a04992220420ddcaca"
checkpoint=sys.argv.pop(1)
lines=Path(checkpoint).read_bytes().splitlines(keepends=True)
last=max(i for i,l in enumerate(lines) if l.startswith(b"FAST ") and l.endswith(b"\n"))
prefix=b"".join(lines[:last+1])
prefix_path=here / "receipts/1134-prefix.stdout"
prefix_path.write_bytes(prefix)
scans=[ast.literal_eval(l[5:].decode()) for l in lines[:last+1] if l.startswith(b"FAST ")]
done={x[2]:x for x in scans}
assert 0<len(done)==len(scans)<189
raw_seen=set()
for l in lines[:last+1]:
    if not l.startswith(b"NATIVE "):
        continue
    h=l.split()[1].decode()
    row=done[h]
    c=row[6][0][0]
    nc=(c,row[3])
    assert nc not in raw_seen
    raw_seen.add(nc)
s=blob.decode()
def patch(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)
patch("fast=r'''    m=p**11\n","""fast=r'''    if h in finished:
        return
    m=p**11
""")
patch('ns=dict(adapted=s,meta={},scans=[],skipped=skip,original=ra["original"])',
      """assert lift.count('raw15ctl=set()')==1
lift=lift.replace('raw15ctl=set()','raw15ctl=set(previous_controls)')
ns=dict(adapted=s,meta={},scans=previous_scans,skipped=skip,original=ra["original"],
        finished=finished_ids,previous_controls=previous_controls)""")
exec(compile(s,str(source),"exec"),dict(previous_scans=scans,finished_ids=set(done),
                                       previous_controls=raw_seen))
