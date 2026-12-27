# python3 -I -B -S code/gradient_average.py
"""On and off the table.  Work in the residue ring, including first log jets."""
from collections import Counter
from itertools import product
from math import lcm,gcd,prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
rng=Random(745); Z=Counter()
def val(a,p,H=20):
    r=0
    while r<H and a%p==0:
        a//=p;r+=1
    return r
def check(p):
    H=16;M=p**H
    def teich(x):return pow(x,p**(H-1),M)
    A=(9,25);d=lcm(*fk.periods(p))
    theta=tuple(map(teich,A))
    assert all(pow(x,d,M)==1 for x in theta)
    assert all(any(pow(x,d//q,M)!=1 for x in theta) for q in fac(d))
    e=min(val(a-x,p,H) for a,x in zip(A,theta))
    deltas=tuple((a-x)//p**e*pow(x,-1,M)%M for a,x in zip(A,theta))
    assert e>0 and min(val(x,p,H) for x in deltas)==0
    labels=[tuple(pow(x,n,M) for x in theta) for n in range(d)]
    table=[z for n,z in enumerate(labels) if gcd(n,d)==1]
    # All roots in F_p of order <=6, with the twists deduplicated.
    roots={t:[teich(x) for x in range(1,p) if pow(x,t,p)==1] for t in range(1,7)}
    twists=[eps for t,r in roots.items() for eps in product(r,repeat=2)]
    uniq=sorted(set(twists))
    Z["repetitions"]+=len(twists)-len(uniq)
    hist=Counter()
    for n,x in enumerate(labels):
        for eps in uniq:
            hist[tuple(a*b%M for a,b in zip(eps,x))]+=1
    assert max(hist.values())<=len(uniq)
    Z["multiple_psi"]+=sum(c>1 for c in hist.values())
    # Build Lagrange probes explicitly as products of affine factors.
    def mul(J,K):
        f,df=J;g,dg=K
        return f*g%M,(df*g+f*dg)%M
    for n,x in enumerate(labels):
        for eps in rng.sample(uniq,min(9,len(uniq))):
            psi=tuple(a*b%M for a,b in zip(eps,x))
            inside=psi in table
            if inside and eps!=(1,1):Z["twisted_in"]+=1
            mu=rng.randrange(3)
            if inside:
                delta=deltas if n==1 else (rng.randrange(p),1)
                k=next(i for i,v in enumerate(delta) if v%p)
            else:delta=(1,1)
            def factor(z,t):
                i=next(i for i in range(2) if (psi[i]-t[i])%p)
                c=pow(psi[i]-t[i],-1,M)
                return (z[i]-t[i])*c%M,z[i]*delta[i]*c%M
            def probe(z):
                J=p**mu,0
                for t in table:
                    if t!=psi:J=mul(J,factor(z,t))
                if inside:J=mul(J,(z[k]-psi[k],delta[k]*z[k]))
                return J
            J=probe(psi)
            for y in rng.sample(table,min(2,len(table))):
                assert probe(y)[0]==0
            assert val(J[int(inside)],p,H)==mu
            if inside:assert J[0]==0
            F=J;cost=mu
            for l in (1,2):
                r,s=rng.randrange(3),rng.randrange(1,4)
                i=0 if r<=s else 1
                t=psi[0]+p**r,psi[1]+p**s
                for _ in range(l):
                    F=mul(F,(psi[i]-t[i],delta[i]*psi[i]))
                cost+=l*min(r,s)
            assert val(F[int(inside)],p,H)==cost<H
            Z["jet" if inside else "value"]+=1
    # True Taylor congruence (and a synthetic lift with e=2).
    for j in (e,2):
        U=A if j==e else tuple(x+p**j for x in theta)
        dd=tuple((a-x)//p**j*pow(x,-1,M)%M for a,x in zip(U,theta))
        for k in range(2):
            def b(z):return (pow(z[0],d,M)-1)%M,(pow(z[1],d,M)-1)%M
            a,c=b(U)
            # F=(c*(X^d-1)-a*(Y^d-1))/p^j.
            assert (c*a//p**j-a*c//p**j)%M==0
            assert (dd[0]*(c//p**j)-dd[1]*(a//p**j))%p**j==0
            assert min(val(c//p**j,p),val(a//p**j,p))==0
            Z["direction"]+=1
            U=tuple(a+p**(j+1) for a in U)
            dd=tuple((a-x)//p**j*pow(x,-1,M)%M for a,x in zip(U,theta))
    Z["p"]+=1
for p in (7,11,19,31,43,71,151,163,211,251,271):
    d=lcm(*fk.periods(p))
    if all(q in (3,5) for q in fac(d)):check(p)
# Exponent slack at the stated threshold and above, in logarithms.
from decimal import Decimal as D,getcontext
getcontext().prec=80
for j in (60,61,101,1000):
    K=D(10)**j;logK=K.ln()
    assert K*D('0.00001')>20*logK+100
    assert K**(D(1)/3)>5000
    assert K**(D(1)/20)>2
    assert K**(D(1)/3-D(1)/20)>10000
    for a,b,c in [('0.85',2,216),('0.992',1,18),('0.998',1,6),('0.948',0,2**19)]:
        assert (D('.99999')-D(a))*K>b*logK+D(4*c).ln()
print(dict(Z))
