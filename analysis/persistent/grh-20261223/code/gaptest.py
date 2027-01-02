"""Here: python3 -I -B -S code/gaptest.py"""
from pathlib import Path
import sys,random,itertools
from fractions import Fraction as F
from functools import lru_cache
from math import prod,comb
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowcheck import infl,fk,psi
@lru_cache(None)
def finite(l):
    z=F(1,l);t=z/(1-z);I=infl(l)
    return z,t,I
@lru_cache(None)
def c(l,i):
    z,t,I=finite(l)
    return I*z**i*(i+1+t) if i else 1+I*t
@lru_cache(None)
def Z(l):
    z,_,I=finite(l)
    return 1-I+I*(1+z)/(1-z)**2
@lru_cache(None)
def K(l,i,j):return infl(l)*F(1,l**max(i,j)) if i or j else F(1)
@lru_cache(None)
def pi(l,i):return c(l,i)/Z(l)
@lru_cache(None)
def pair(l,x,y):return K(l,x,y)*Z(l)/(c(l,x)*c(l,y))
def local():
    n=0
    for l in fk.primes_upto(3000):
        if l<=2:continue
        t=F(1,l-1);I=infl(l)
        def mean(i):
            return F(i,2)+t/2+t*(1+t)/(2*(i+1+t)) if i else I*t*(1+t)/(1+I*t)
        for i in range(8):
            m=sum(K(l,i,j) for j in range(i+1))+K(l,i,i+1)*(1+t)
            assert m==c(l,i)
            num=sum(j*K(l,i,j) for j in range(i+1))+K(l,i,i+1)*(1+t)*(i+1+t)
            assert num==m*mean(i) and 0<=mean(i+1)-mean(i)<=F(1,2)
            s=u=F(0)
            for j in range(11):
                s+=K(l,i,j)/m
                u+=K(l,i+1,j)/c(l,i+1)
                assert s>=u
                n+=1
    print('cdf checks',n)
def compare(q,b):
    ps=[l for l in fk.primes_upto(q-1) if l>2]
    n=len(ps);kappa=F(4,3) if q<=31 else 1
    L=F(kappa,(q-1)**2)*prod(map(Z,ps))
    D=lambda a,i:q**a*prod(p**e for p,e in zip(ps,i))
    lam=lambda a,i:F(kappa,q**a*(q-1))*prod(c(l,r) for l,r in zip(ps,i))
    m={(a,i):lam(a,i)*w for (a,i),w in b.items()}
    U=sum(b[x]*v for x,v in m.items())
    for (a,i),w in b.items():
        h=D(a,i);x=prod(infl(l) for l,j in zip(ps,i) if j)
        Q=prod(c(l,0) for l in ps)*prod((j+1+F(1,l-1))/c(l,0) for l,j in zip(ps,i) if j)
        assert lam(a,i)==kappa*x/h*F(Q,q-1)
    E=sum(b[a,i]*b[d,j]*F(kappa,q**(a+d))*prod(K(l,r,t) for l,r,t in zip(ps,i,j))
        for a,i in b for d,j in b)
    F0=[];J0=[];V=[];W=[]
    for s in range(n+1):
        x=y=F(0)
        for T in itertools.combinations(range(n),s):
            data=defaultdict(F)
            for (a,i),v in m.items():
                data[tuple(i[h] for h in T)]+=v
            x+=sum(value**2/prod(pi(ps[h],r) for h,r in zip(T,i)) for i,value in data.items())/L
            y+=sum(u*v*prod(pair(ps[h],r,t) for h,r,t in zip(T,i,j))
                  for i,u in data.items() for j,v in data.items())/L
        F0.append(x);J0.append(y)
        V.append(sum((-1)**(s-t)*comb(n-t,s-t)*F0[t] for t in range(s+1)))
        W.append(sum((-1)**(s-t)*comb(n-t,s-t)*J0[t] for t in range(s+1)))
        assert 0<=2**s*W[s]<=V[s]
    assert sum(W)==E and sum(V)<=U
    last=prev=U
    for d in range(n+1):
        e=(U-sum(V[:d+1]))/2**(d+1)
        sharp=e+sum(W[:d+1]);cheap=e+sum(V[t]/2**t for t in range(d+1))
        assert E<=sharp<=cheap<=last and sharp<=prev
        prev,last=sharp,cheap
    return len(b)**2,len(W)
def main():
    local()
    r=random.Random(382021191)
    pairs=levels=sets=0
    for q in (3,5,7,11,13,17):
        n=len(fk.primes_upto(q-1))-1
        for _ in range(7):
            b={(r.randrange(1,4),tuple(r.randrange(5) for _ in range(n))):F(r.randrange(-12,24),r.randrange(1,7)) for j in range(15)}
            x,y=compare(q,b);pairs+=x;levels+=y;sets+=1
    print('signed panels',sets,'pairs',pairs,'truncations',levels,'PASS')
    n=0
    for u,v in itertools.product(range(1,31),repeat=2):
        b=F(u,v)
        for i in range(1,30):
            d=lambda t:psi(t,i)-psi(t,i-1)
            assert 0<=d(b)<=d(b+F(1,31))<=2 and d(b)<=psi(b,i+1)-psi(b,i)
            n+=1
    print('clip checks',n,'PASS')
if __name__=='__main__':main()
