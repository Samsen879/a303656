"""Retain the actual nonempty p13 identities across all eleven K5 keys."""
from pathlib import Path
import sys,json,base64,zlib

ROOT=Path(__file__).resolve().parent
source=ROOT/'inputs/p13-source.py'
s=source.read_text()
needle='universe=set(range(11))-{8 if typ==5 else 0}'
assert s.count(needle)==1
# Do not reuse the expected digest for the ten-key run. The actual generator
# is unchanged apart from admitting key 8 and exporting the resulting rows.
s=s.replace(needle,'universe=set(range(11)) if typ==5 else set(range(1,11))')
needle='if wanted==universe:'
assert s.count(needle)==1
s=s.replace(needle,'if wanted==universe and typ!=5:')
stack, *keys = sys.argv[1:]
sys.argv=[str(source),stack,'5',*keys]
env={}
exec(compile(s,str(source),'exec'),env)
computed={i:[] for i in env['wanted']}
for (center,path),rank,d,degree,sizes,w,h in env['new13rows']:
    if not sizes:
        continue
    assert center==path[0] and len(path)==7
    computed[center[0]%11].append((path[:-1],path[-1],h,(*rank,d,degree,sum(v for _,v in sizes)),
                                  sum(11**j*c for j,c in sizes),w))
for i,r in computed.items():
    assert len(r)==211
    payload=json.dumps(sorted(r),separators=(',',':')).encode()
    print('IDENTITY64',i,base64.b64encode(zlib.compress(payload)).decode())
