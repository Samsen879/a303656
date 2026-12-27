"""Here: python3 -I -B -S code/signstrata.py"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import prod, gcd, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from signenergy import fk,ds
tally=Counter()
@lru_cache(None)
def chi(p):
    sq={i*i%p for i in range(1,p)}
    return (0,)+tuple(1 if i in sq else -1 for i in range(1,p))

def count(p,h,g,X,Y):
    # Enumerate accepted shifts directly, before the sign relaxation discards more.
    assert len(X)==h and len(Y)==g
    A=set(X);B=set(Y);U=A&B;T=len(U)
    assert T==gcd(h,g)
    ch=chi(p)
    def f(t):
        return sum(ch[(t-a)%p] for a in U)
    def reps(S):
        use=set(S)
        while use:
            z=min(use)
            yield z
            use.difference_update(z*a%p for a in U)
    den=(p-1)//T
    R=list(reps(A));S=list(reps(B))
    assert len(R)*len(S)<=den and len(R)*T==h and len(S)*T==g
    whole=list(reps(range(1,p)))
    assert sum(f(t)**2 for t in whole)==p-2*T
    D=Counter()
    for x in X[1:]:
        for y in Y[1:]:
            if x!=y:
                D[ch[y-1]*ch[(x-y)%p],ch[(1-x)%p]*ch[(x-y)%p]]+=1
    for i,j in product((1,-1),repeat=2):
        if (p,h,g,i,j)==(499,83,249,-1,1):
            assert 5042==D[i,j] and len(fk.fibre(p,(1,0),p-1))==41
            tally['example']+=1
        y=sum((i*f(b)+j*f(a))*f(a*b%p) for a in R for b in S)
        base=(h-1)*(g-1)+(i*j-1)*(T-1)+i*(g-1)+j*(h-1)
        assert 4*D[i,j]==base-y
        if y<0:
            # -y<=(sqrt(d)-s)(p-2T)/2
            z=p-2*T
            assert any(2*(-y)+s*z<=0 or (2*(-y)+s*z)**2<=d*z*z for d,s in ((h//T,i),(g//T,j)))
        tally['correlation']+=1
        if i==j==1 and (h-1)*(g-1)-(T-1)**2 and (h-1)*(g-1)*2-(T-1)*(T-3)>base:
            L=2*(h-1)*(g-1)-(T-1)*(T-3)-base
            if 2*L>(p-2*T)*(-1) and (2*L+p-2*T)**2>max(h,g)//T*(p-2*T)**2:
                tally['tighter']+=1

def strata(p,h,g,X,Y):
    n=gcd(h,g);D=lcm(h,g)
    ch=chi(p)
    groups=Counter()
    # Keep the actual differences and their two signs.
    for dx,x in enumerate(X[1:],1):
        for dy,y in enumerate(Y[1:],1):
            if x==y:continue
            i=ch[y-1]*ch[(x-y)%p];j=ch[(1-x)%p]*ch[(x-y)%p]
            groups[gcd(dx,h),gcd(dy,g),i,j]+=1
    for e in ds(D):
        if e==1:continue
        u=gcd(e,h);w=gcd(e,g);n0=gcd(e,n)
        H=h//u;G=g//w;T=n//n0
        assert T==gcd(H,G)
        P=list(fk.factorize(e))
        def complete(l,d):
            z=1
            while d%l==0:
                z*=l;d//=l
            return z
        B=[l for l in P if complete(l,h)==complete(l,g)]
        def t(l,d):return l if d%complete(l,e)==0 else 1
        m={l:l*t(l,n) for l in P}
        J=u*w*prod(F(m[l]-1,m[l]) for l in P)
        assert J.denominator==1
        def sigma(A,d):
            y=[F(t(l,d)-1,m[l]-1) for l in A]
            return (prod(1-z for z in y)+prod(1+z for z in y))/F(2)
        def size(A):return 1<<max(0,len(A)-1)
        # Direct sum of the joint Ramanujan kernel, via conditions on both deltas.
        values=Counter()
        ms=[]
        for d in ds(e):
            c=e//d
            if any(c%(l*l)==0 for l in P):continue
            a=gcd(h,d);b=gcd(g,d)
            ms.append((a,b,a*b*(-1)**sum(c%l==0 for l in P)))
        for (x,y,i,j),mult in groups.items():
            kernel=sum(z for a,b,z in ms if x%a==0 and y%b==0)
            if kernel>0:values[i,j]+=mult*kernel
        for i,j in product((1,-1),repeat=2):
            delta=int(i!=j);eps=int((i,j)!=(1,1))
            U1=(size(P)*H*G-H*sigma(P,h)-G*sigma(P,g)+1)/F(2)-delta*(T*sigma(P,n)-1)
            U2=(size(B)*T*T-4*T*sigma(B,n)+3)/F(4)+(eps-delta)*(T*sigma(B,n)-1)
            assert U1>=U2>=0
            assert values[i,j]<=J*(U1-U2)<=J*size(P)*H*G/2
            if h==g:
                assert values[i,j]==J*(U1-U2)
                tally['exact']+=1
            tally['strict']+=values[i,j]<J*(U1-U2)
            tally['strata']+=1
            tally['distinct']+=len(P)>=2

def check(p):
    h,g=fk.periods(p)
    X=[pow(9,x,p) for x in range(h)]
    Y=[pow(25,y,p) for y in range(g)]
    assert X[0]==Y[0]==1
    for a,b in product(ds(h),ds(g)):
        count(p,h//a,g//b,X[::a],Y[::b])
    strata(p,h,g,X,Y)
    if p<=199:
        for a,b in product(ds(h),ds(g)):
            if a*b>1:strata(p,h//a,g//b,X[::a],Y[::b])
    tally['primes']+=1

if __name__=='__main__':
    for p in fk.inert_primes(7,499):check(p)
    print(dict(tally))
    assert all(tally[k]>0 for k in ('correlation','tighter','exact','strata','distinct','strict'))
