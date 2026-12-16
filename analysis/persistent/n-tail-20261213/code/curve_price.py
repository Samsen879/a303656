# python3 -I -B -S code/curve_price.py
"""Compressed anchor orbits, congruence of each group, costs of all coefficient layers."""
from collections import defaultdict,Counter
from itertools import product
from math import gcd,lcm,isqrt,prod,log
from pathlib import Path
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,fk
from tangent_form import val

C=Counter()
S=(2,3,5)
mats=((1,0,0,1),(1,2,-2,1),(1,3,0,9),(5,8,4,10),(0,1,7,-1),
      (1,-1,1,1),(3,2,0,25),(10,9,3,1))
def image(M,x,y):
    a,b,c,d=M
    return (a*x+b*y,c*x+d*y)
def determ(M):
    a,b,c,d=M
    return abs(a*d-b*c)
def phi(n):
    return prod((p-1)*p**(e-1) for p,e in fac(n).items())
def smooth(n):
    return prod(p**e for p,e in fac(n).items() if p in S)
def short(M,D):
    m=isqrt(gcd(D,determ(M)))
    # Find by the kernel at D, independently of the particular prime.
    H=[(x,y) for x,y in product(range(D),repeat=2)
       if all(w%D==0 for w in image(M,x,y))]
    assert len(H)==gcd(D,determ(M))
    return next((r,s) for r,s in product(range(-m,m+1),repeat=2)
                if (r or s) and all((r*x+s*y)%D==0 for x,y in H))
def panel(k):
    for p in range(7,12000,4):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
        d=lcm(*fk.periods(p))
        if (k//2)%d:continue
        f=gcd(k,p-1)
        z=next(z for z in range(2,p) if pow(z,f,p)==1 and
               all(pow(z,f//q,p)!=1 for q in fac(f)))
        w=tuple(k//f*next(i for i in range(f) if pow(z,i,p)==a) for a in (3,5))
        e=min(val(9**d-1,p),val(25**d-1,p))
        yield p,e,w
def groups():
    for k,M in product((30,90,150,450),mats):
        G=defaultdict(list);N=determ(M)
        for p,e,w in panel(k):
            D=gcd(k,*image(M,*w))
            G[D].append((p,e))
            C['primes']+=1
            for b,g in product(range(1,35),(1,3,5,6,7,12)):
                if b*g%p==0:continue
                t=b//gcd(b,g);r=gcd(t,k);v=t//r
                delta=gcd(t,D)
                assert r//delta==r//gcd(r,*image(M,*w))
                assert 15*v*v*phi(r//delta)*delta>=4*t*v
                if t==k and M==mats[0] and v==1:
                    assert phi(r//delta)<t*t
                    C['thin']+=1
                C['powers']+=1
        for D,rows in G.items():
            a,b=short(M,D)
            x,y=a*(k//D),b*(k//D)
            z=3**max(x,0)*5**max(y,0)-3**max(-x,0)*5**max(-y,0)
            Q0=prod(p**e for p,e in rows)
            assert z and z%Q0==0
            C['groups']+=1;C['mixed']+=len(rows)>1
def kernels():
    for M,v in product(mats,range(1,41)):
        N=determ(M)
        H={tuple(i%v for i in image(M,x,y)) for x,y in product(range(v),repeat=2)}
        assert len(H)==v*v//gcd(v,N)
        H2={tuple(2*i%v for i in z) for z in H}
        assert 4*len(H2)>=len(H)
        C['kernel']+=1
def layers():
    for B,n,p in product(range(3,13),(0,1,3,6),(7,11)):
        rows=[(a,b,1+(2*a+b)%5) for b in range(1,B+1)
              for a in range(-B,B+1) if a and b%p and gcd(a,b)==1]
        z=0
        for h in range(6):
            w=sorted([1+val(a,p) for a,b,m in rows for _ in range(max(m-h,0))],
                     reverse=True)
            # Every possible index j in the positive range of GC10.
            for j in range(max(h,n),max(h,n)+len(w)):
                z+=sum(w[j-max(n,h):])
                C['layers']+=1
        x=sum((1+log(abs(a),7))*m**1.5 for a,b,m in rows)
        assert z<=x*x
        C['tables']+=1
def scale():
    assert 16>prod(1/(1-p**(-.5)) for p in S)
    assert 4>prod(Q(p,p-1) for p in S)
    assert 2*sum(Q((i+2)**4,2**i) for i in range(300))<1196
    assert (2**23)**2>(6*16)**2*15**3*2048*2*4*2*2*16
    for k,M,g,D in product((30,90,450),mats,(1,7,12,45),range(1,91)):
        if k%D:continue
        N=determ(M);T=max(map(abs,M));N0=smooth(N);R=N//N0
        for b in range(1,130):
            d=gcd(b,g);t=b//d;l=g//d
            r=gcd(t,k);v=t//r;delta=gcd(t,D)
            w=t//smooth(t)
            P=v//gcd(N,v);P0=w//gcd(w,R)
            assert P>=P0
            assert (delta//gcd(delta,t))==1
            assert N0*R<=2*T*T
            C['scales']+=1
if __name__=='__main__':
    groups();kernels();layers();scale()
    print(dict(C))
