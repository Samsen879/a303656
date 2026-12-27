# python3 -I -B -S code/fan_lines.py
"""Exact rechecks for entropy of short-line layers, pruning and local separation."""
from collections import defaultdict,Counter
from math import gcd,lcm,prod,log
from itertools import product
from random import Random
from decimal import Decimal,localcontext
R=Random(319721)
C=Counter()

def layers(inds,primes,mass,stop):
    t=sorted(mass,reverse=True)[stop] if len(mass)>stop else 0
    S=sum(max(0,m-t) for m in mass)
    H=sum(mass)-S
    keep=[] if S*4>=H else [i for i,m in enumerate(mass) if m<=2*t]
    assert sum(mass)-sum(mass[i] for i in keep)<=5*S
    if keep:
        assert stop*max(mass[i] for i in keep)<=3*sum(mass[i] for i in keep)
        C['positive retained']+=1
    cost=0
    tables=Counter()
    for n in range(1,max(mass)+1):
        J=[i for i,m in enumerate(mass) if m>=n]
        if len(J)>stop:continue
        cost+=len(J);h=1
        for a,p in enumerate(primes):
            fibers=Counter(inds[i][:a]+inds[i][a+1:] for i in J)
            for k in fibers.values():h*=k**k
            for f in fibers:
                tables[a,f]=max(tables[a,f],n)
            C['pruned layer']+=1
        assert h<=len(J)**len(J)
        C['entropy']+=1
    assert cost==S
    for a,p in enumerate(primes):
        img={}
        for f,m in zip(inds,mass):
            y=f[:a]+f[a+1:]
            img[y]=max(img.get(y,0),m)
        assert all(tables[a,y]<=img[y] for y in img)
    C["tables"]+=1

def crt():
    for primes in [(2,3),(3,5,7),(7,11,13,17)]:
        grid=list(product(*(range(p) for p in primes)))
        for z in range(120):
            M=R.sample(grid,R.randint(1,min(len(grid),95)))
            cap=R.randint(1,max(1,len(M)+1))
            mass=[R.randint(1,16) for i in M]
            if z%3==0:mass[0]*=8
            layers(M,primes,mass,cap)
        for j in range(1,3):
            M=grid[:min(len(grid),105)]
            layers(M,primes,[1+i%j for i in range(len(M))],len(M))
            layers(M,primes,[1+i%j for i in range(len(M))],2)

def intersects():
    for n in (6,15,21,30,35):
        grid=list(product(range(n),repeat=2))
        for z in range(60):
            v,w=[R.choice([(a,b) for a in range(-5,6) for b in range(0,6) if gcd(a,b)==1]) for _ in range(2)]
            d=v[0]*w[1]-v[1]*w[0]
            if d==0:continue
            F=Counter(((a*v[0]+b*v[1])%n,(a*w[0]+b*w[1])%n) for a,b in grid)
            assert max(F.values())==gcd(n,abs(d))
            C['two characters']+=1
    for L,Q in [(7,45),(77,15),(11*13,27)]:
        for r in range(1,L):
            for s in range(Q):
                e=L*Q//gcd(L*Q,r*Q-s*L)
                assert e>1 and gcd(e,L)>1
                p=next(q for q in range(2,L+1) if e%q==0)
                t=e
                while t%p==0:t//=p
                if t==1:
                    assert L%p==0 and e==p
                    C["ramified"]+=1
                C['local order']+=1

def counts():
    for n in [100,1000,10000,100000,1000000]:
        p=bytearray(b'\1')*(n+1)
        for k in range(2,n+1):
            if p[k]:p[2*k:n+1:k]=bytes(n//k-1)
        assert sum(p[n//20+1:])*log(n)>=n/10
        C["primes"]+=1

def scale(x):
    with localcontext() as ctx:
        ctx.prec=70;ctx.Emax=8000000000;ctx.Emin=-ctx.Emax
        U=Decimal(10)**x;K=U**100000;D=U**1000000;b=U**100
        R=D*U**11;H=D*U**21;n=U**10000000
        for P in (U**44000/2,U**44000):
            assert 10*P.ln()*n.ln()/P<Decimal('0.1')*P.ln()
            r=5*20*P.ln()/P**Decimal('.2')*U**336*R
            h=5*400*P.ln()/P**Decimal('1.2')*U**336*D*U**46001
            assert r+D*U**(873+11-43000)+3*U**1450*R/n<D/U**6000
            assert h+D*U**(873+24501-43000)+3*U**1450*H/n<D/U**6000
            assert 18*b**4*(2*R+H)*U**1000/D<U**1450
            assert 4*(K*D*U**2000+K+2*K)/n+10*K<D/U**5000
            C['scales']+=1

if __name__=='__main__':
    crt();intersects();counts()
    for x in (100,200,300):scale(x)
    print(C)
