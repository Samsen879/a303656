"""Here: python3 -I -B -S code/avgcheck.py | cmp - code/receipts/avgcheck.txt"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm,prod,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native import ds,fee16
from selector import fk,params,fac
def constants():
    # Endpoint checks after dividing all large powers by their leading term.
    b=F(7,10);eps=F(1,10**18)
    assert sum(b**k/factorial(k) for k in range(6))>2
    assert 1024/2-5-1>500
    assert 250-b*b>240
    assert (10-2*b-20*b*eps)>1
    assert (b+1)/(1-b*eps)**2<4
    assert F(1,2)+80*b+1<70
    assert F(2,64)*2+F(400,2*64*64)<1
    assert F(14,2)+4*b+1<12
    assert 80-40-12>26
    for m in (2,3,4,13,50,1000):
        a=10**20*m*m
        assert (1+F(10*m,a))*(1-m*b/a)**2>1+F(2,a)
        assert 1-F(1,a)-F(250*m*m,a*a) <= (1-m*b/a)*(1-(1-m*b)/a-F(240*m*m,a*a))
        assert (1+2/(a-m*b))/(1-m*b/a)<=1+F(4*m,a)
    # a>=2^30, x>=a^1000, H=x/a, eta>=1024/sqrt(a), m<=a.
    a=2**30
    assert (1+16000*(3*a)**2)*32*a*a<1024*a**1000
    assert (3+24*a)*16*a*a*a<1024*a**1000
    print('constants PASS')
def real():
    tests=savings=0
    for p in (606131,608659,615343,1084103,1164811,2161279,2161927):
        _,q,h,g,n,D,_,_,r=params(p)
        t=F(D,max(h,g));k=D//n
        v=gcd(n,r);G=F(fee16(D,k,int(t)),16)
        # Compare to R exactly by cubing the radical branch.
        def at_most_R(y):
            return y<=t and (y<=F(v,n)+F(4*D,p) or
                    (y-F(v,n))**3<=F('2.08')**3*F(D*v,n*n))
        a=3;left={}
        for i in range(h):left[a]=i;a=a*9%p
        b=1;hits=[]
        for j in range(g):
            if (4-b)%p in left:hits.append((left[(4-b)%p],j))
            b=b*25%p
        assert hits and D>300001 and t.denominator==1
        for d in ds(r):
            c=Counter((i%gcd(h,d),j%gcd(g,d)) for i,j in hits)
            assert at_most_R(F(max(c.values())*gcd(n,d),n))
            assert F(gcd(n,d)*sum(a*a for a in c.values()),n*n)<=G*G
            tests+=1
        savings+=int(G<t or not at_most_R(t))
    print('large-k projections, labels with smaller R or L',tests,savings)
@lru_cache(None)
def body(p,c,z):
    _,q,h,g,n,D,_,_,r=params(p)
    a=[pow(3,c//2+2*i,p) for i in range(D)]
    b=[pow(5,c%2+2*i,p) for i in range(D)]
    T=[0]*(r*r)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if (x+y)%p==z:T[(i%r)*r+j%r]+=1
    return r,D,T
def density(t,R,d):
    f=[0]*(d*d)
    for i,u in enumerate(t):f[i//R%d*d+i%d]+=u
    return f
def measures(p,c,z):
    r,D,t=body(p,c,z)
    u=w=F()
    for d in ds(r):
        f=density(t,r,d)
        u=max(u,F(d*max(f),D))
        w=max(w,F(d*sum(x*x for x in f),D*D))
    return u,w
def sample():
    pairs=trials=again=0
    primes=list(fk.inert_primes(7,501))
    for q,c in product((5,7,11,13,17),range(4)):
        tab={}
        for p in primes:
            if params(p)[1]!=q or params(p)[-1]>15:continue
            for z in (0,(3**(c//2)+5**(c%2))%p):
                Y,V=measures(p,c,z)
                if not Y:continue
                tab[p,z]=Y*Y*V
        for (p,z),(u,w) in product(tab,repeat=2):
            r,D,t=body(p,c,z);s,E,v=body(u,c,w);R=lcm(r,s)
            data=[t[i%r*r+j%r]*v[i%s*s+j%s] for i in range(R) for j in range(R)]
            pairs+=1
            for d in ds(R):
                # Compare squared second moments to the products R_p^2 L_p^2.
                f=density(data,R,d)
                val=F(d*gcd(r,s)**2*sum(x*x for x in f),D**2*E**2)
                assert val*val<=tab[p,z]*tab[u,w]
                trials+=1;again+=p==u
    print('Haar pairs, common divisors, repeats',pairs,trials,again)
def kernel():
    # Prior coordinates 3 and 5. On 5 let the density depend on coordinate 3.
    ps=[p for p in fk.inert_primes(7,3000) if params(p)[5] in (21,35,105)]
    assert len(ps)==3
    cells=list(product(range(15),repeat=2))
    f=lambda v,p:1 if v%p==0 else -1 if v%p==2 else 0
    test=nonzero=steps=0
    for c,turn,k in product(range(5),(1,-1),(1,2,9,50)):
        dens=[(1+F(turn*f(x-y,3),5))*(1+F(turn*f(x-y,5)*(-1 if x%3 else 1),4)) for x,y in cells]
        assert sum(dens)==225
        rows={};hit={}
        for p in ps:
            _,q,h,g,n,D,_,_,r=params(p)
            if c==4:
                # Same Haar direction for each r. These are formal density tables.
                rows[D]=F(k);hit[D]=[F(k if (i-j)%r==0 else 0,7) for i,j in cells];continue
            z=(3**(c//2)+5**(c%2))%p
            r,D,t=body(p,c,z)
            rows[D]=F(k*D,max(h,g))
            hit[D]=[F(k*t[i%r*r+j%r],(D//r)**2) for i,j in cells]
        avg=lambda u:sum(a*b for a,b in zip(dens,u))/225
        U={D:avg(hit[D])*D/rows[D] for D in rows}
        V={(D,E):avg([a*b for a,b in zip(hit[D],hit[E])])*D*E/(rows[D]*rows[E]*gcd(D//7,E//7))
           for D,E in product(rows,repeat=2)}
        J={D:1+D//21 for D in rows}
        w={(D,E):F(J[D]*J[E]*gcd(D//7,E//7),D*E) for D,E in V}
        val=avg([min(sum(x),F(1))**2 for x in zip(*hit.values())])
        for m in (2,3,5,9):
            prodval=sum(b*U[D]**(m-1)*V[D,E] for (D,E),b in w.items())
            # Z_m uses a rational power. Take J=rows in an independent check.
            norm=sum(rows[D]/D for D in rows)
            prod2=sum(rows[D]*rows[E]*gcd(D//7,E//7)/(D*E)*U[D]**(m-1)*V[D,E] for D,E in V)
            assert val**m<=2**m*norm**(m-1)*prod2
            steps+=1
            for mode in range(5):
                R={u:lcm(*u)//7 for u in w}
                T={u:{p for p in (3,5) if R[u]%p==0 and mode and (mode==4 or (u[0]+mode*p+u[1]//p)%4!=0)} for u in w}
                I=lambda d:F(4,3)**len(fac(d))
                G=lambda u,l:prod((I(p) for p in (3,5) if R[u]%p==0 and p>l and p not in T[u]),start=F(1))
                gap=prodval-sum(w[u]*G(u,0)**m for u in w)
                rhs=F(0)
                for l in (3,5):
                    r=lambda u:gcd(R[u],3) if l==5 else 1
                    rhs+=I(l)*sum(w[u]*w[v]*(I(R[u])*I(R[v]))**(m-1)*G(u,l)*G(v,l)*I(lcm(r(u),r(v)))*gcd(r(u),r(v)) for u,v in product(w,repeat=2) if l in T[u]&T[v])
                assert gap<=0 or gap*gap<=m*m*rhs
                nonzero+=gap>0;test+=1
    assert nonzero>0
    print('split price, change of measure, positive differences',steps,test,nonzero)
if __name__=='__main__':
    constants();real();sample();kernel()
