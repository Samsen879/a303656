"""Here: python3 -I -B -S code/hardy.py | cmp - code/receipts/hardy.txt"""
from math import prod,comb
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk

def nums():
    n=567
    f=F(47,100)
    assert sum(F(2,3**(2*r+1)*(2*r+1)) for r in range(5))>F(693,1000)
    assert F(693,1000)*819>n and F(693,1000)*1023>F(7089,10)
    # exp(5)>105 and exp(34)>2^48
    import math
    c=sum(F(5**i,math.factorial(i)) for i in range(11))
    assert c>105 and c**6*sum(F(4**i,math.factorial(i)) for i in range(9))>2**48
    assert 4/(F(4,3)*F(16,15)*F(36,35)*(f-F(5,n))**2)<F('12.86')
    assert (1-2*f)*n>34 and (1+(1+f*n)**2)*n**2<2**48//1000
    y=F(7089,10)
    assert 13*(y**-2+1/(2*y))<F('.0092')
    assert 6*F(13,n*n)**2<F('.0001')**2
    assert F('1.0001')/5<F('.9954')*F('.201')
    assert (F('1.415')+F('.4'))**2*27<128 and F('1.415')**2>2
    # Local sieve weights include the prime 2.
    primes=set(fk.primes_upto(500))
    checks=0
    for z in (2,4,6,10,19,25,39,53,70,90):
        rho={p:1 if p==2 else 2 for p in primes if p<=z}
        def h(d):return prod(F(rho[p],p-rho[p]) for p in fk.factorize(d))
        def g(d):return prod(F(rho[p],p) for p in fk.factorize(d))
        D={d:(-1)**len(fk.factorize(d)) for d in range(1,z+1)
           if all(e==1 for e in fk.factorize(d).values())}
        G=sum(map(h,D))
        W=sum(F(prod(a+1 for a in fk.factorize(j).values()),j) for j in range(1,z+1))
        assert W<=2*G
        lam={d:D[d]*sum(h(e) for e in D if e%d==0)/G/g(d) for d in D}
        assert lam[1]==1 and max(map(abs,lam.values()))<=1
        assert sum(lam[d]*lam[e]*g(math.lcm(d,e)) for d in D for e in D)==1/G
        checks+=len(lam)**2
    print('constants ok, Selberg pairs',checks)
def real():
    cnt=sem=both=one=0
    for p in fk.inert_primes(7,1<<21):
        cnt+=1
        factors=fk.factorize((p-1)//2)
        if len(factors)!=2 or any(m!=1 for m in factors.values()):continue
        t,q=sorted(factors)
        sem+=1
        h,g=fk.periods(p)
        one+=int(t in (h,g) or q in (h,g))
        both+=int(sorted((h,g))==[t,q])
    print('actual inert, M=tq, at least one order prime, both separate',cnt,sem,one,both)
def synthetic():
    # Synthetic matchings. No assertions on ord_p(9) or ord_p(25) here.
    q=17
    T=[3,7,13]
    X=list(product(range(q),repeat=2))
    checks=rows=steps=0
    drift=[0,0,0]
    for k in range(4):
        for orient in product((0,1),repeat=3):
            mats=[{j:(2*j+i+k)%q for j in range(t) if (j+i+k)%4!=0} for i,t in enumerate(T)]
            # independent Cartesian computation using actual covered q coordinates
            def cover(vals):
                cols=[set(),set()]
                for col,m,v in zip(orient,mats,vals):
                    if v in m:cols[col].add(m[v])
                return q*q-prod(q-len(c) for c in cols)
            direct=sum(cover(vals) for vals in product(*(range(t) for t in T)))
            a=[[int(x[col] in mat.values()) for x in X] for col,mat in zip(orient,mats)]
            den=q*q*prod(T)
            hp=den-sum(prod(t-a[i][j] for i,t in enumerate(T)) for j in range(q*q))
            assert direct==hp
            S=sum(F(1,t) for t in T)
            mass=sum(F(len(m),q*t) for m,t in zip(mats,T))
            assert (1-S/2)*mass<=F(hp,den)<=mass
            def rec(i,prev,alive,total):
                nonlocal checks,steps
                if i==len(T):
                    assert total==cover(prev)*prod(T)
                    checks+=1
                    return
                t=T[i]
                W=[prod(T[:i])*prod(T[h]-a[h][j] for h in range(i+1,len(T)))
                   for j in alive]
                obs=[sum(w for j,w in zip(alive,W) if X[j][orient[i]]==mats[i].get(v)) for v in range(t)]
                base=sum(w*a[i][j] for j,w in zip(alive,W))
                assert sum(obs)==base
                assert max(obs)*q*t<=den
                u=F(len(mats[i]),q*t)
                for D in (2,4):
                    h=(sum(prev)+k+sum(orient)+D)%(t+1)
                    alpha=F(h,t)
                    for rev in (False,True):
                        b=sorted(range(t),key=obs.__getitem__,reverse=rev)[:h]
                        def kernel(v):
                            if alpha<=F(1,D):
                                return 0 if v in b else 1/(1-alpha)
                            return (alpha-F(1,D))/alpha*F(D,D-1) if v in b else F(D,D-1)
                        P=[kernel(v)*F(1,t) for v in range(t)]
                        assert sum(P)==1 and min(P)>=0
                        A=[F(o*t,den) for o in obs]
                        e=sum(p*v for p,v in zip(P,A))
                        d=e-F(base,den)
                        assert -alpha/q<=d<=2*u*alpha
                        assert sum(p*(v-e)**2 for p,v in zip(P,A))<=2*u/q
                        drift[1+(d>0)-(d<0)]+=1
                        steps+=1
                for v in range(t):
                    rec(i+1,prev+[v],[j for j in alive if X[j][orient[i]]!=mats[i].get(v)],total+t*obs[v]-base)
            rec(0,[],list(range(q*q)),hp)
            rows+=1
    print('synthetic Haar rows, paths, conditional checks, drift (-,0,+)',rows,checks,steps,*drift)
if __name__=='__main__':
    nums()
    real()
    synthetic()
