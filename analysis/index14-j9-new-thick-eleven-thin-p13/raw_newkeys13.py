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
P,M=11**12,11**13
got={}
for path in sys.argv[1:]:
    for line in Path(path).read_text().splitlines():
        if not line.startswith(('RAW ','SHIFT15 ')): continue
        m=re.search(r' ([0-9a-f]{64}) (?:\[[^\]]*\] )?(\([^)]*\))$',line)
        h,x=m.groups()
        x=literal_eval(x)
        assert h==sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
        f=original(x,M)
        assert len(f)==33 and all(z%P==0 for z in f)
        tag=h[:16]
        if tag=='1b0b917ad49fc7ce':
            assert not any(f); continue
        row=15 if tag=='6477f574ff6e19c2' else 29
        if row==29: assert f[29]//P==8
        for i in range(len(x)):
            y=x[:i]+(x[i]+P,)+x[i+1:]
            assert original(y,M)[row]==f[row]
        got[tag]=(f[15]//P,f[29]//P)
assert got['6477f574ff6e19c2'][0]==3
assert got['77b271086d5f7df7']==(8,8)
assert got['05a143c9f8caff1d']==(9,8)
print('Independent original rows: one positive and three vetoed controls')

