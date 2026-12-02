# join53.py
import base64, json, sys, zlib
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

def enc(x): return json.dumps(x,separators=(",",":"))
def digest(x): return sha256((enc(x)+"\n").encode()).hexdigest()
def decode(x): return json.loads(zlib.decompress(base64.b64decode(x)))

R=[]; S=defaultdict(list)
for name in sys.argv[1:]:
    for row in Path(name).read_text().splitlines():
        if row.startswith("LEDGER64 "): R.extend(decode(row.split()[1]))
        if row.startswith("SCREENS64 "):
            for a,*t in decode(row.split()[1]): S[enc(a)].append(t)
R.sort()
assert len(R)==len({enc(r[:2]) for r in R})==211
assert digest([r[:3] for r in R])=="d62f6b652a07b74ec0fa7afe2d015d25e4a41384f93820b11cd7130cfb1345ef"
assert digest(R)=="ec9765794fb7854517791db7d1166253065cc008a62175833600415f9ebe4bab"
T=Counter((r[3][-1],r[-2]//11**11) for r in R)
assert T=={(11,11):33,(121,11):165,(121,121):11,(1331,121):2}
assert sum(r[-2] for r in R)*11**23==31*11**36
A=[]
for a,t in S.items():
    a=json.loads(a)
    assert len(t)==11 and len({enc(x[1:4]) for x in t})==1
    g=(a[2][0],a[-1][0])
    def addr(u):
        if g==(101,6): return u[0]%11
        if g in ((9,6),(80,12),(94,0)): return (u[1]+u[2])%11
        return u[1]%11
    if g in ((9,6),(80,12),(94,0)):
        assert all(len({x[0][j]%11 for x in t})<11 for j in range(9))
    if g in ((9,6),(94,0)):
        assert all(any((x[0][j]-y[0][j])%11==0 and x[-1]!=y[-1]
                       for x in t for y in t) for j in range(9))
    h={addr(u):c for u,W,L,cov,c in t}
    assert len(h)==11
    f=(h[0],6*(h[1]-h[10])%11,6*(h[1]+h[10]-2*h[0])%11)
    assert all((f[0]+f[1]*s+f[2]*s*s)%11==h[s] for s in range(11))
    zero=not any(t[0][2])
    assert zero==(g==(55,10)) and (not zero or f==(0,0,0))
    A.append((a,*t[0][1:4],f))
assert len(A)==16
assert digest(sorted(A))=="aca8844fa597fcd28d21f78e8bbf898331410bed0e9337422eca4cf3dde264ef"
print(digest(R),31*11**36,T)
print("ATLAS",digest(sorted(A)))
