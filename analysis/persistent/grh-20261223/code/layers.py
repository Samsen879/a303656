"""Here: python3 -I -B -S code/layers.py | cmp - code/receipts/layers.txt"""
from itertools import product
from functools import lru_cache
from math import gcd,prod
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from subfield import subgroups,exponent,det,tr,phi,fk
from rays import ds,mu,fac
from moments import logbounds

@lru_cache(None)
def scale(m,t):
    assert m%t==0
    x=1
    for p,b in fac(m).items():
        x*=phi(p**b)-(phi(p**(b-1)) if t%p**b else 0)
    assert x==sum(mu(m//u)*phi(u) for u in ds(m) if u%t==0)
    assert x>0
    return x

def hierarchy():
    ws=hs=coef=0
    for m in (1,3,5,7,9,11,13,15,21,25):
        G=subgroups(m)
        C={w:R for w,R in G.items() if len(w)==exponent(m,w)}
        sub={w:[u for u in C if u<=w] for w in G}
        for w in G:
            for a in (1,2):
                ws+=1
                value=0
                for x in sub[w]:
                    t=len(x)
                    for r in ds(a):
                        value+=phi(t*r)*sum(scale(k,t) for k in ds(m) if not k%t)
                        hs+=1
                assert value==len(w)*a*phi(m)
        for i,j,bit in product(range(m),range(m),range(2)):
            s={(w,z):len(w)*z*int((z==1 or not bit) and all((i*x+j*y)%m==0 for x,y in R))
               for w,R in G.items() for z in (1,2)}
            prim={(w,z):sum(mu(len(w)*z//(len(v)*u))*s[v,u] for v in sub[w] for u in ds(z))
                  for w in C for z in (1,2)}
            for w in G:
                for z in (1,2):
                    assert s[w,z]==sum(prim[v,u] for v in sub[w] for u in ds(z))
                    coef+=1
    print('W, cyclic incidences, exact character sums',ws,hs,coef,'PASS')

def local():
    mats=entries=pairs=0
    for p in fk.primes_upto(100)[1:]:
        for b in range(1,10):
            m=p**b;n=phi(m)
            if n>96:continue
            w=[tr(m,k) for k in range(m)]
            assert all(z==m*int(j==0)-m//p*int(j%(m//p)==0) for j,z in enumerate(w))
            assert all((z-w[(j+m//p)%m])%m==0 for j,z in enumerate(w))
            G=[[w[(j+k)%m] for k in range(n)] for j in range(n)]
            assert abs(det(G))==p**(b*n-n//(p-1))
            mats+=1
            for r in (1,2,3,5,7,9,15,25):
                if r%p==0:continue
                # Orthogonal character powers of a cyclic root; test the divisor filters.
                assert sum(gcd(k,r)==1 for k in range(r))==phi(r)
                for k in range(r):
                    assert sum(mu(r//e) for e in ds(r) if k%(r//e)==0)==int(gcd(k,r)==1)
                    entries+=1
    for h in range(1,128):
        for t in range(-2*h,2*h+1):
            i,j=divmod(t,h)
            assert t//h+(-t)//h==-(j!=0)
            for k in (0,1,h//3,h//2,h-1):
                assert -(k*t//h)-(-k*t//h) in (0,1)
                pairs+=1
    print('cyclotomic matrices, idempotent tests, paired valuations',mats,entries,pairs,'PASS')

def bounds():
    count=0
    for p in fk.primes_upto(500)[1:]:
        q=F(1,p-1)
        for b in range(1,25):
            for a in range(b+1):
                count+=1
                if b==a:v=b-q
                else:
                    r=F(phi(p**(b-1)),phi(p**b))
                    prev=b if a==0 else b-1+p*(a+2)*q+q*q
                    v=(b-q-r*prev)/(1-r)
                    if b>=2:assert v>=b-p*(b+2)*q*q
                    else:assert v>=1-F(1,p-2)
                assert v>=F(b,4)-(F(3,2) if p==3 else 0)
    assert F(3,2)*logbounds(3)[1]<2
    assert 1024*logbounds(2)[0]>700
    assert 12*10*logbounds(2)[1]+4<175
    assert 3*logbounds(3)[1]<4
    print('two-variable local bounds',count,'PASS')

if __name__=='__main__':hierarchy();local();bounds()
