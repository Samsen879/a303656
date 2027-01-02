"""Here: python3 -I -B -S code/sharedfactors.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors

def endpoints():
    steps=0
    old=F(1)
    for L in range(262,8193):
        j=1<<L
        b=L-9-L.bit_length()
        assert b>=244 and (1<<b)*(L+1)*512<=j
        assert (100*(L+1)*j*16*L**4<j*j and
                4*L*L*(30*(L+1)+11)<j)
        assert 2*(L+1)**3<3*L**3
        assert (L+1)**3<(2*L**3) and (L+1)**4*(L+2)<2*L**4*(L+1)
        delta=(F(1,3)+F(1,512))/b+F(1,L*L)
        assert delta<=old
        old=delta
        if L in [262,512,1024,4096]:
            print('L upper1 upper2 x1e5 down',L,int((F(1,3)-delta)*10**5),int((F(3,10)-delta)*10**5))
        steps+=1
    assert F(2*(28+4),5*((1<<262)-1)**5)<F(1,1<<1000)
    print('bounds',steps,'PASS')

def parts(n,top):
    if n==0:
        yield ()
        return
    for i in range(min(n,top),0,-1):
        for t in parts(n-i,i):
            yield (i,)+t

def support():
    # Logarithms are integers in 1/96 units. Repeated parts mean one repeated prime.
    # Relax 2*c+delta to 2*(c+delta), allowing even more cases.
    hits=Counter()
    N=96
    for S in range(1,N//3+1):
        for a in parts(S,S):
            g=Counter(a)
            h=tuple(g)
            W=0
            for use in product(*(range(g[l]+1) for l in h)):
                x=sum(t*l for t,l in zip(use,h))
                y=sum(l for t,l in zip(use,h) if t)
                W=max(W,min(3*x,N//2-y,N//3))
            U=sum(h[:3])
            for z in range(max(W+1,S),N//3+1):
                if a[0]+U+W>=2*z:continue
                for e in (1,2,3,4):
                    F0=e*a[0]
                    if F0+U+W>=2*z:continue
                    hits['survives']+=1
                    assert 3*a[0]<z
                    if 3*S<z:
                        hits['small']+=1
                        continue
                    hits['pair']+=1
                    if len(a)>2:hits['extra']+=1
                    R=N//2-z
                    assert e==1 and a[0]>a[1] and 3*a[1]>3*R-z
                    assert a[0]+a[1]>R and 3*(S-a[1])<z
                    assert g[a[0]]==g[a[1]]==1
                    assert 3*S<2*z and 10*z>3*N
                    assert 2*a[0]>R and F0<2*z-N//2
    assert hits['pair'] and hits['small'] and hits['extra']
    print('parts',sorted(hits.items()))

def actual():
    count=Counter()
    by=defaultdict(list)
    for p in fk.inert_primes(7,250000):
        M=(p-1)//2
        h,g=fk.periods(p)
        D=lcm(h,g); C=M//D
        if C<=1:continue
        X=1<<(p.bit_length()-1)
        B=prod(l**a for l,a in fac(C).items() if D%l==0)
        R=prod(fac(B))
        assert D%R==0 and gcd(C//B,D)==1
        by[X,D].append(C)
        count['C>1']+=1
        count['B>1']+=B>1
        count['B not divide D']+=D%B!=0
        for s in divisors(B):
            a=prod(fac(s))
            for t in divisors(C//s):
                m=s*t*a
                assert M%m==0
                assert pow(9,(p-1)//(s*t),p)==pow(25,(p-1)//(s*t),p)==1
                count['split']+=1
                count['common s,t']+=gcd(s,t)>1
                W=min(F(s**3*t*t),F(isqrt(X),a*t))
                assert W/(m*s*s*t*t)<=F(1,t*a) and W<=F(isqrt(X),t*a)
    assert count['B not divide D'] and count['common s,t']
    for (X,D),cs in sorted(by.items()):
        assert len(cs)==len(set(cs))
        small=set(u for C in cs for u in divisors(C))
        vals=sorted(small)
        norm=sum(range(1,len(vals)+1))
        data={k:F(i,norm) for i,k in enumerate(vals,1)}
        S=sum(max(u*data[u] for u in divisors(C))/C**2 for C in cs)
        A=sum(data[u]*sum(F(u,C*C) for C in cs if C%u==0) for u in vals)
        assert S<=A<=F(2*D*(X.bit_length()-1),X)
        count['groups']+=1
        count['multiple C']+=len(cs)>1
    print('multiple C in tiny sample',count['multiple C'])
    print('true',sorted(count.items()))

def unions():
    # Check the price before Cauchy even if the marking changes with the divisor.
    hits=Counter()
    for size,marks,step in product(range(2,32),range(1,6),range(1,5)):
        E=tuple(range(1,5))
        w={(i,d):F(((i*step+d+1)%5+1)**2,1+((i*d+7)%11)) for i in range(size) for d in E}
        tag={(i,d):(3*i+d*step)%marks for i in range(size) for d in E}
        L=F(7*step)
        pre=set()
        for d in E:
            total=0
            for i in range(size-1,-1,-1):
                if total+w[i,d]<=L:
                    total+=w[i,d];pre.add((i,d))
        keep=list(range(size))
        while True:
            before=len(keep)
            for i in list(keep):
                if all((i,d) in pre or sum(w[t,d] for t in keep if tag[t,d]==tag[i,d])<=L for d in E):
                    keep.remove(i)
            if before==len(keep):break
        for d in E:
            assert sum(w[i,d] for i in range(size) if i not in keep)<=(marks+1)*L
            hits['checks']+=1
        hits['removed']+=size-len(keep)
        hits['remain']+=len(keep)
    assert hits['remain'] and hits['removed']
    print('sets',sorted(hits.items()))

if __name__=='__main__':
    endpoints();support();actual();unions()
