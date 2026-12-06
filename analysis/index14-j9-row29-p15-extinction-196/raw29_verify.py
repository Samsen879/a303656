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
from pathlib import Path
import json,re,sys
P,M=11**14,11**15
names=set()
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.startswith('RAW29 '): continue
    m=re.fullmatch(r'RAW29 (\S+) (\([^)]*\)) (\([^)]*\)) (\S+) (\([^)]*\)) ([0-9a-f]{64}) (\[[^\]]*\]) (\([^)]*\))',line)
    name,q,b,w,v,h,raw,x=m.groups()
    assert name not in names
    names.add(name)
    x=literal_eval(x)
    assert sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()==h
    f=original(x,M)
    assert len(f)==33 and all(z%P==0 for z in f)
    assert dict(literal_eval(raw))=={i:z//P for i,z in enumerate(f) if z}
    assert f[29] and f[29]//P==int(w)
    for j in range(len(x)):
        y=x[:j]+(x[j]+P,)+x[j+1:]
        assert original(y,M)[29]==f[29]
assert names
print('Independent RAW29 controls:',len(names))

