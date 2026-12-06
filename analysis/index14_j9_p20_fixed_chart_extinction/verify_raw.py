from fractions import Fraction

def conv(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def original(x,M):
    labels=(1740,1722,1688,1362)
    polys=[(k,)+x[8*i:8*i+8] for i,k in enumerate(labels)]
    v=[conv(t,t) for t in polys]
    f=[sum(c*w[j] for c,w in zip((705,-571,-189,55),v)) for j in range(1,17)]
    for i,c in enumerate((405,25,91125),1):
        v[i][0]-=c
    def mix(r):
        return [Fraction(sum(c*v[i+1][j] for i,c in enumerate(r)),-22560)
                for j in range(17)]
    a,b,k=map(mix,((100,-120,20),(-728,648,80),(-18100,-6480,2020)))
    h=conv(a,b)
    h[:17]=[x-y for x,y in zip(h,k)]
    c=[609]
    for j in range(1,17):
        c.append((h[j]-sum(c[i]*c[j-i] for i in range(1,j)))/1218)
    d=conv(c,c)
    f += [h[j]-d[j] for j in range(17,33)]+[x[0]-1]
    return [q.numerator*pow(q.denominator,-1,M)%M for q in f]

from ast import literal_eval
from hashlib import sha256
import json, re
from pathlib import Path

mod=11**20
prev=11**19
expected={
4: ({14:5,15:1,28:4,29:2},"826303deebddd7acd14a7f8e8460aada5c2ba688a4f6fc610223c4a172e83795"),
7: ({14:10,15:5,28:10,29:2},"78d76f2871d3d3ed0e1037e5afa48cb000bfc4305b5c4ad138e2f2956e7e2449"),
}
seen=set()
for line in Path(__file__).with_name("replay-output.txt").read_text().splitlines():
    m=re.fullmatch(r"RAW20 (\d+) \([^()]+\) ([a-f0-9]{64}) \[.*\] (\([^()]+\))",line)
    if not m: continue
    lam,digest,coords=int(m[1]),m[2],literal_eval(m[3])
    assert lam not in seen and len(coords)==32
    want,d=expected[lam]
    b=(json.dumps(coords,separators=(",",":"))+"\n").encode("ascii")
    assert sha256(b).hexdigest()==digest==d
    f=original(coords,mod)
    assert len(f)==33 and all(x%prev==0 for x in f)
    assert {i:x//prev for i,x in enumerate(f) if x}==want
    for j in range(32):
        y=coords[:j]+(coords[j]+prev,)+coords[j+1:]
        assert original(y,mod)[29:32]==f[29:32]
    seen.add(lam)
    print(lam,want,d)
assert seen==set(expected)
