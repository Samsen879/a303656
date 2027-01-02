"""Here: python3 -I -B -S code/bridgetoy.py | cmp - code/receipts/bridgetoy.txt"""
from collections import Counter
from math import gcd,lcm,prod
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import inflate,fk
from needle import gamma16
def parameters(M):
    found=Counter()
    for a in range(M):
        for b in range(M):
            h=M//gcd(a,M)
            g=M//gcd(b,M)
            D=lcm(h,g)
            if D==1:continue
            q=max(fk.factorize(D))
            r=D//q**fk.factorize(D)[q]
            f=F(gamma16(D,h,g),16*D)
            found[q,r,f,M//D]+=F(1,3*M*M)
    found[None]=1-sum(found.values())
    return found
@lru_cache(None)
def dot(a,b):
    if not a or not b or a[0]!=b[0]:return F()
    q=a[0]
    return (F(4,3)if q<=31 else F(1))*a[2]*b[2]*gcd(a[1],b[1])*inflate(lcm(a[1],b[1]))
def check(mods):
    v=list(map(parameters,mods))
    def U(a):return bool(a and a[-1]>1)
    L=sum(v,Counter())
    m=Counter();d=Counter();y=Counter();x=Counter()
    H=E=0
    for a,p in L.items():
        if not a:continue
        q=a[0]
        k=dot(a,a)
        H+=p*k*k;d[q]+=p*k
        if U(a):x[q]+=p*k
        for b,w in L.items():
            fee=dot(a,b)*w*p
            m[q]+=fee
            if U(a):E+=2*fee
            if U(a) and U(b):y[q]+=fee
    def proj(a):
        return sum(dot(a,b)*p for b,p in L.items())
    means={a:proj(a) for a in L}
    mm=sum(m.values())
    n=0
    t=Counter();s=Counter()
    def record(name,amount,w):
        t[name]+=amount*w;s[name]+=amount**2*w
    for z in product(*(u.keys() for u in v)):
        n+=1;w=prod(a[b]for a,b in zip(v,z))
        full=sum(dot(a,b) for a in z for b in z)
        part=sum(dot(a,b) for i,a in enumerate(z)for j,b in enumerate(z)if i!=j and (U(a)or U(b)))
        xi=full+mm-2*sum(means[a] for a in z)
        assert min(full,part,xi)>=0
        record('full',full,w);record('extra',part,w);record('xi',xi,w)
    var=lambda name:s[name]-t[name]**2
    V=2*(H+sum(z*z for z in d.values()))
    Vp=sum(m[q]*d[q] for q in d)
    Vf=4*sum(x[q]*(m[q]+d[q])+y[q]*d[q] for q in d)
    assert var('xi')<=V and t['xi']<=sum(d.values())
    assert t['extra']<=E and var('extra')<=Vf
    assert t['full']==mm+t['xi'] and var('full')<=2*V+8*Vp
    u=var('full')-V-4*Vp
    assert u<=0 or u*u<=16*V*Vp
    print(*mods,n,'means and variances PASS')
if __name__=='__main__':
    for z in [(3,5,7,9),(9,15,21,27),(15,35,45,63),(21,35,37,75)]:check(z)
