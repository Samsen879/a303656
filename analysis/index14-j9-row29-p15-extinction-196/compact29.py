from ast import literal_eval
from hashlib import sha256
from pathlib import Path
import json,re,sys
rows={}
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.startswith('ROW29 '): continue
    h,counts,n,s = re.fullmatch(r'ROW29 ([0-9a-f]{64}) (\([^)]*\)) (\d+) ([0-9a-f]{64})',line).groups()
    counts=literal_eval(counts)
    assert h not in rows and len(counts)==12 and sum(counts)==int(n)==121
    rows[h]=(counts,s)
assert len(rows)==200
prefixes={'58301f06','14a0c898','bb591b22','9fd67162'}
new=sorted((h,c,s) for h,(c,s) in rows.items() if h[:8] not in prefixes)
assert len(new)==196
assert all(c[0]==c[-1]==0 for _,c,_ in new)
assert tuple(sum(v[1][j] for v in new) for j in range(12))==(0,0,3993,0,0,0,5324,3872,5324,0,5203,0)
d=lambda x:sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
assert d(new)=='7e506810968c59e0bfb9b8937feb853b801a09ea170251bd29e0a113211afbae'
assert d([v[:2] for v in new])=='f662174b508b0a93f0860dd7617d5d3a5829563e7e032f3ff4052b55c561a318'
print('PASS: 196 additional charts, 23716 nonzero constant vetoes')

