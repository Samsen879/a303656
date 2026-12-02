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
want={1:10,2:2,3:10,5:10,6:3,8:2,9:8,10:6}
checked=set()
def rank(A):
    A=[list(row) for row in A]
    i=0
    for j in range(len(A[0])):
        k=next((k for k in range(i,len(A)) if A[k][j]%11),None)
        if k is None: continue
        A[i],A[k]=A[k],A[i]
        a=pow(A[i][j]%11,-1,11)
        for r in range(i+1,len(A)):
            b=A[r][j]*a
            A[r]=[(x-b*y)%11 for x,y in zip(A[r],A[i])]
        i+=1
    return i
for line in Path(sys.argv[1]).read_text().splitlines():
    if not line.startswith('RAW29 '): continue
    s,k,h,raw,x=re.fullmatch(r'RAW29 (\([^)]*\)) (\([^)]*\)) ([0-9a-f]{64}) (\[[^\]]*\]) (\([^)]*\))',line).groups()
    s=literal_eval(s)
    i,c=s[:2]; c=(i+c)%11
    assert i==0 and c not in checked and s[2:]==((3+3*c-4*i)%11,(5-2*c-3*i)%11,5)
    x=literal_eval(x)
    assert h==sha256((json.dumps(x,separators=(',',':'))+'\n').encode()).hexdigest()
    f=original(x,M)
    assert len(f)==33 and all(z%P==0 for z in f)
    assert dict(literal_eval(raw))=={i:z//P for i,z in enumerate(f) if z}
    assert f[29]//P==want[c]
    cols=[]
    for j in range(len(x)):
        y=x[:j]+(x[j]+P,)+x[j+1:]
        g=original(y,M)
        assert g[29]==f[29]
        cols.append(tuple((u-v)%M//P for u,v in zip(g,f)))
    J=list(zip(*cols))
    assert rank(J)==27 and rank([row+(z//P,) for row,z in zip(J,f)])==28
    checked.add(c)
assert checked==set(want)
print('All eight independent original raw controls passed')

