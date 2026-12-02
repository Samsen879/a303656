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
from pathlib import Path
import json, sys
defs={}
stack=sys.argv[1]
sys.argv=["read2829.py","read15.py",stack]
src=Path("read2829.py").read_text().split("\nfixtures=[",1)[0]
exec(compile(src,"<fixed readers>","exec"),defs)
raw=defs["raw"]
p=11
m=p**15
q=p**14
def rank(rows):
    a=[list(r) for r in rows];k=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if pivot is None: continue
        a[k],a[pivot]=a[pivot],a[k]
        a[k]=[(c*pow(a[k][j],-1,p))%p for c in a[k]]
        for i in range(k+1,len(a)):
            z=a[i][j]
            if z:a[i]=[(v-z*u)%p for v,u in zip(a[i],a[k])]
        k+=1
    return k
for v,bad,h in [
    ((284773845,101285746,30873908,4957809,861529),((14,10),(15,2)),"54b32b6027b2238214fbfae09de6878b0cff083d63eac53961be6c750db9614c"),
    ((345274087,122998712,37265491,6099565,956030),(),"92c0b6ef208acfab7993584151364d7e5dffdaaac2434299a2b2633552b42281")
]:
    _,x=raw((1,47,9,0),v,15);x=tuple(x)
    assert sha256((json.dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()==h
    f=original(x,m)
    assert len(f)==33 and all(z%q==0 for z in f)
    assert tuple((i,z//q) for i,z in enumerate(f) if z)==bad
    J=list(zip(*[[(a-b)%m//q for a,b in zip(original(x[:i]+(x[i]+q,)+x[i+1:],m),f)] for i in range(32)]))
    r,s=rank(J),rank([u+(z//q,) for u,z in zip(J,f)])
    assert (r,s)==(27,28 if bad else 27)
    print(h,r,s,0 if bad else p**(32-r),flush=True)
