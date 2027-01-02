"""Here: python3 -I -B -S code/packet.py | cmp - code/receipts/packet.txt"""
from collections import defaultdict,Counter
from decimal import Decimal as R,getcontext
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primitive import rays,red,fac,psi,ds,fk
from rays import invI
getcontext().prec=78
EPS=R(10)**-54
def close(x,y):
    assert abs(x-y)<EPS,(x,y)

@lru_cache(None)
def bend(k,d):
    return (R(k*k)/d)**(R(1)/3)

def weight(l,a,x,inside,i):
    if not a:return R(1)
    m=l**a
    t=invI(l) if inside else F(1)
    v=R(psi(m)**2*t.denominator)/(m*t.numerator)
    return v if not i else v*bend(gcd(x[0],m)*gcd(x[1],m),m)

def simplex(G,B,val):
    n=len(B)
    assert n>=2 and val>0
    for x,y in product(B,repeat=2):G[x,y]+=val if x==y else -val/(n-1)

stats=Counter()
@lru_cache(None)
def block(l,a,inside,sub,i):
    m=l**a;G=defaultdict(R)
    P=defaultdict(dict)
    for x in rays(m):
        z=red(m,x,m//l)
        w=weight(l,a,x,inside,i)
        if sub:w-=weight(l,a-1,z,inside,i)
        assert w>0
        P[z][x]=w
    for z,A in P.items():
        h=max(A.values());b=min(A.values())
        if h-b<EPS:
            stats['equal']+=1
            simplex(G,A,h)
        else:
            B=[x for x in A if abs(A[x]-b)<EPS]
            H=[x for x in A if abs(A[x]-h)<EPS]
            assert len(B)==l-1 and len(B)+len(H)==len(A)
            if len(H)==2:
                stats['two']+=1
                assert a==1
                simplex(G,H,h);simplex(G,B,b)
            else:
                stats['one']+=1
                assert len(H)==1 and a>=2
                n=len(B)
                close(h/b,bend(l,1)+(1 if sub else 0))
                assert h<n*n*b
                c={x:(R(1) if x in H else -R(1)/n) for x in A}
                for x,y in product(A,repeat=2):G[x,y]+=h*c[x]*c[y]
                simplex(G,B,b-h/(n*n))
        for x in A:
            close(G[x,x],A[x])
            close(sum(G[x,y] for y in A),0)
            assert all(G[x,y]==G[y,x] for y in A)
            assert sum(abs(G[x,y]) for y in A)<=4*A[x]+EPS
    return G

@lru_cache(None)
def tensor(f,q,e,i):
    Z=[]
    for l,a in fac(f).items():
        m=l**a
        G=block(l,a,l<q,(e*q)%(l**a)!=0,i)
        Z.append((m,G))
    entries=[]
    for x,y in product(rays(f),repeat=2):
        h=prod(B.get((red(f,x,m),red(f,y,m)),0) for m,B in Z)
        if h:entries.append((x,y,h))
    return entries

def formal(M):
    checks=nzero=0
    for D in ds(M):
        # Test directions in all coordinate types, including high-power axes.
        rays0=list(rays(D))
        for y in sorted(set(rays0[:2]+rays0[-2:]+rays0[::max(1,len(rays0)//7)])):
            k=gcd(y[0],D)*gcd(y[1],D)
            z={x:R(int(red(M,x,D)==y)) for x in rays(M)}
            parts=defaultdict(R)
            for f in ds(M):
                if f==1:continue
                q=max(fac(f));r=f//q**fac(f)[q]
                B=Counter()
                for x,t in z.items():
                    if t:B[red(M,x,f)]+=t*psi(f)/psi(M)
                for e in ds(r):
                    for i in range(2):
                        T=sum(t*B[x]*B[y] for x,y,t in tensor(f,q,e,i))/(R(psi(f))**2)
                        assert T>=-EPS
                        if D%f:close(T,0);nzero+=1
                        parts[q,e,i]+=T
            for (q,e,i),t in parts.items():
                T=R()
                if D%q==0:
                    d=prod(l**a for l,a in fac(D).items() if l<=q)
                    r=d//q**fac(D)[q]
                    if not r%e:
                        w=invI(r)
                        T=R(w.denominator)/(d*w.numerator*psi(D//d)**2)
                        if i:T*=bend(gcd(k,d),d)
                close(t,T);checks+=1
    return checks,nzero

def constants():
    assert 32**10 <128**2*prod(fk.primes_upto(31)[1:])
    assert 1536*4*3//16<2**11
    for l in fk.primes_upto(1000)[1:]:
        n=l-1
        assert (n*n-1)**3>l**2 and (l==3 or n**3>l**2)
        assert (n*n-n+1)**3>(n-1)**3*l*l
        assert F((l+1)**6,l**4)>1
        assert F(4,1)*(l-1)**2>=2*(l-1)**2+2*(l-2)*(l if l>3 else 4)
    for p,b in ((3,5),(5,3),(7,2),(11,2),(13,2),(17,1),(31,1),(37,1),(43,1)):
        for a in range(1,b+1):
            for inside,sub,i in product((0,1),repeat=3):
                block(p,a,inside,sub,i)
    print('forms, local fibers (uniform, one high, two high)',block.cache_info().currsize,
          stats['equal'],stats['one'],stats['two'],'PASS')

if __name__=='__main__':
    constants()
    tests=[formal(x) for x in (3,5,9,15,21,25,27,33,35,45,63,75,105)]
    print('tensor checks, zero tests',*(sum(z) for z in zip(*tests)),'PASS')
