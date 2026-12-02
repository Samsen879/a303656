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
import json
from hashlib import sha256
from pathlib import Path
import re,sys
M,P=11**17,11**16
nums={True:0,False:0}
for line in Path(sys.argv[1]).read_text().splitlines():
    tag=line.split(' ',1)[0]
    if tag not in {'RAW17','POS17'}:
        continue
    n=re.fullmatch(r'(RAW17|POS17) (\d+) (\([^)]*\)) (\([^)]*\)) ([0-9a-f]{64}) ((?:\[[^\]]*\] )?)(\(.*\))',line)
    kind,s,label,v,h,w,x=n.groups()
    x=literal_eval(x)
    want=dict(literal_eval(w.strip())) if w.strip() else {}
    assert sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()==h
    f=original(x,M)
    assert len(f)==33 and all(t%P==0 for t in f)
    assert {i:t//P for i,t in enumerate(f) if t}==want
    if 29 in want:
        for i in range(len(x)):
            y=x[:i]+(x[i]+P,)+x[i+1:]
            assert original(y,M)[29]==f[29]
    nums[kind=='POS17']+=1
assert all(nums.values())
print('independent all 33 original rows', nums)

