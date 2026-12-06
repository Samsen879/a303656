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

from hashlib import sha256
import json,re
from ast import literal_eval
from pathlib import Path
counts=0
P,M=11**15,11**16
for line in Path(__import__('sys').argv[1]).read_text().splitlines():
    if not line.startswith('RAW16 '):
        continue
    _,h,want,x=re.fullmatch(r'RAW16 (\(.*?\)) ([0-9a-f]{64}) (\{.*?\}) (\(.*\))',line).groups()
    x,want=literal_eval(x),literal_eval(want)
    assert sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()==h
    f=original(x,M)
    assert len(f)==33 and not any(t%P for t in f)
    assert {i:t//P for i,t in enumerate(f) if t}==want
    if want:
        for i in range(len(x)):
            y=x[:i]+(x[i]+P,)+x[i+1:]
            assert original(y,M)[28]==f[28]
    counts+=1
assert counts==3
print("PASS: three independent 33-row literal controls at p16; row 28 rejects all last digits for the negative")
