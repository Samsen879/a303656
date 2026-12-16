# python3 -I -B -S code/root_filter.py
"""Integer tests for torsion cone sizes, traces, Kummer slices and norm losses."""
from math import gcd,lcm,log,prod,comb
from itertools import product
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
C=Counter()
def cone():
    for f in (3,5,9,15,25,27,45):
        full={(x,y,n*x%f,n*y%f) for x,y,n in product(range(f),repeat=3)}
        assert len(full)<=f**3
        for k in (2,7,11):
            assert {tuple(k*u%f for u in z) for z in full}==full
            C['stable']+=1
        for v in product(range(-1,2),repeat=4):
            if not any(v):continue
            a,b,c,d=v
            n0=sum(f*gcd(f,a+c*n,b+d*n) for n in range(f))
            assert n0<=f*f*prod(h+1 for h in fac(f).values())
            if f<=27:
                J={z for z in full if sum(t*u for t,u in zip(v,z))%f==0}
                assert len(J)<=n0
                C['restricted']+=len(J)
            C['linear']+=1
        for l in fac(f):
            for b in range(f):
                for m in (0,1,f-1,l):
                    # A single orbit has one row per distinct conjugate even
                    # with repeated coordinates. Ramanujan trace is integral.
                    g=f//gcd(f,b,m)
                    s=[j for j in range(g) if gcd(j,g)==1]
                    for a in range(g):
                        tr=sum(h*mu(g//h) for h in range(1,g+1) if g%h==0 and a%h==0)
                        assert abs(tr)<=len(s)
                        C['traces']+=1
def mu(t):
    return (-1)**len(fac(t)) if not any(e>1 for e in fac(t).values()) else 0
def slices(F,k):
    E={}
    for m,c in F.items():
        a=tuple(u%k for u in m)
        E.setdefault(a,{})[tuple(u//k for u in m)]=c
    assert sum(sum(map(abs,G.values())) for G in E.values())==sum(map(abs,F.values()))
    return E
def ev(F,z):
    return sum(c*prod(x**a for a,x in zip(m,z)) for m,c in F.items())
def rootprod(z,k):
    # Q[Y]/(Y^k-z) determinant for (Y_1-Y_2), ...
    X,Y=z
    return (X-Y)**k
def tests():
    for p in fk.inert_primes(7,6000):
        d=lcm(*fk.periods(p))
        if max(fac(d),default=1)>5:continue
        for l,h in fac(d).items():
            f=l**h;u=d//f
            a,b=pow(9,u,p),pow(25,u,p)
            for k in (2,7,11,13):
                if p==k:continue
                inv=pow(k,-1,f)
                for n in range(4):
                    z=(9,25,p+pow(9,n,p),2*p+pow(25,n,p))
                    y=tuple(pow(v,u*inv,p) for v in z)
                    assert tuple(pow(t,k,p) for t in y)==(a,b,pow(a,n,p),pow(b,n,p))
                    assert tuple(pow(t,n,p) for t in y[:2])==y[2:]
                    assert all(pow(t,f,p)==1 for t in y)
                    C['hits']+=1
                # Two full steps force a genuine discard: original has a
                # factor X^f-1, but a final slice has only non-torsion roots.
                if k not in (2,7) or d>2000:continue
                X=9**u
                P={(a*k*k+k*j,):s*t for j,s in ((f,1),(0,-1))
                   for a,t in enumerate((X**(k+1),-X-X**k,1))}
                assert ev(P,(pow(a,inv,p),))%p==0
                E=slices(P,k)
                assert len(E)==1 and all(ev(T,(X,))==0 for T in E.values())
                assert ev(E[(0,)],(pow(a,inv,p),))%p==0
                T=slices(E[(0,)],k)[(0,)]
                assert ev(T,(X,))==0 and ev(T,(a,))%p==0
                assert 0<(X**f-1)*(X**(k*f)-1)<((1+X)*(1+X**k))**f
                assert (X**f-1)%p==0 and 0<X**f-1<(X+1)**f
                C["drop"]+=1
                C["inverse_lost"]+=ev(T,(pow(a,inv,p),))%p!=0
    for p in (7,11,19,31,43,67):
        for e in (1,2,3):
            m=p**e
            for k in (2,3,5,7):
                f=(p-1)//2
                if k==p or gcd(k,f)>1:continue
                w=pow(4,p**(e-1),m)
                assert pow(w,f,m)==1
                v=pow(w,pow(k,-1,f),m)
                assert pow(v,k,m)==w
                assert rootprod((w,w+m),k)%m==0
                assert (w**f-1)%m==0 and (w**f-1)<(1+w)**f
                C['deep']+=1
def scales():
    for K in (10**8,10**10,10**15,10**50):
        R=198*log(2)+126*log(K)
        assert R<.000025*K
        assert 4*(log(16*10**8)+4*R)+2*R+log(2)<(K-1)/10
        for r in (3,4):
            F=.3075*K+log(5)
            N=(r-1)*F+(log(2*K) if r==3 else 0)
            L=log(20)+N/r
            assert L<.231*K and N<.923*K
            assert log(20*K)+N<.9231*K
            assert log(8)+3*R+K-.3075*K+L+3*log(K)<.9237*K
            assert log(20*K**4)+.9237*K<.924*K
            C['margins']+=1
cone()
tests()
scales()
assert C['inverse_lost'] and C['drop']>C['inverse_lost']
print(sorted(C.items()))
