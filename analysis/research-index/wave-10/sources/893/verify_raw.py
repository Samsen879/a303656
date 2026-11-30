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
import json,re
from pathlib import Path
mod,prev=11**15,11**14
want={
 "f7118bcdc8ee35051c914f7b8c0976c1468b72a7d40e70c3774d5dfab3dab5b5":{},
 "97094682936e3a0f55a78121f1522bcbe58cef0480d96178b0af261ea3d0c1f5":{14:8,15:7,28:3},
}
seen=set()
for line in Path(__file__).with_name("replay-output.txt").read_text().splitlines():
    m=re.fullmatch(r"CONTROL15 ([a-f0-9]{64}) \[.*\] (\([^()]+\))",line)
    if not m: continue
    d,coords=m[1],literal_eval(m[2])
    assert len(coords)==32 and d not in seen
    dump=(json.dumps(coords,separators=(",",":"))+"\n").encode()
    assert sha256(dump).hexdigest()==d
    f=original(coords,mod)
    assert len(f)==33 and not any(a%prev for a in f)
    assert {i:a//prev for i,a in enumerate(f) if a}==want[d]
    if want[d]:
        for j in range(32):
            y=coords[:j]+(coords[j]+prev,)+coords[j+1:]
            assert original(y,mod)[28]==f[28]
    seen.add(d)
    print(d,want[d])
assert seen==set(want)
