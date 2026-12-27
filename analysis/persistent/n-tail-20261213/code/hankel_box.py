#!/usr/bin/env python3
"""Here: python3 -I -B -S code/hankel_box.py"""
from itertools import combinations, product
from math import comb,gcd,factorial
from collections import Counter

def det(A):
    A=[list(a) for a in A];n=len(A);c=1;sg=1
    for j in range(n):
        i=next((k for k in range(j,n) if A[k][j]),None)
        if i is None:return 0
        if i!=j:A[i],A[j]=A[j],A[i];sg=-sg
        u=A[j][j]
        for k in range(j+1,n):
            for t in range(j+1,n):
                v=A[k][t]*u-A[k][j]*A[j][t]
                assert v%c==0
                A[k][t]=v//c
        c=u
    return sg*c

def minor(H,C):
    return det([[r[c] for c in C] for r in H])

def test_h(z,p,b,stats):
    J=len(z)-1
    for d in range(1,(J+2)//2+1):
        rows=[z[i:i+d+1] for i in range(J+1-d)]
        for H in combinations(rows,d):
            C=range(d+1)
            q=[(-1)**i*minor(H,[j for j in C if j!=i]) for i in C]
            g=gcd(*q)
            if g:break
        if g and all(sum(x*y for x,y in zip(r,q))==0 for r in rows):break
    else:raise AssertionError
    q=[x//g for x in q]
    assert sum(x*b**i for i,x in enumerate(q))%(p//gcd(z[0],p))==0
    N=J-d+2;R=N-d
    H=[z[i:i+N] for i in range(d)]
    W=[[0]*i+q+[0]*(R-1-i) for i in range(R)]
    Z=0;scale=0;G=0
    for C in combinations(range(N),d):
        a=abs(minor(H,C))
        c=abs(minor(W,[i for i in range(N) if i not in C]))
        assert a%p**(d-1)==0 and (a==0)==(c==0)
        if c:
            if not scale:scale=a//c
            assert a==scale*c
        G=gcd(G,c);Z+=c*c
        stats['complements']+=1
    assert G==1
    assert sum(map(abs,q))**(2*R)<=2**(2*R*d)*Z
    assert Z<=(N*max(map(abs,z))**2)**d
    stats['d'+str(d)]+=1

def vp(x):
    v=0
    if not x:return 10**8
    while x%3==0:x//=3;v+=1
    return v

def test_b(L,T,S,jmax,stats):
    n=T*S;b=25**L
    cols=[(i//jmax,i%jmax) for i in range(n)]
    assert max(i for i,j in cols)<L
    def value(t):
        return det([[comb(i+j*L,r)*(25**i*t**j)**s for i,j in cols]
                    for r in range(T) for s in range(S)])
    B=(S-1)*sum(j for i,j in cols)
    V=[value(b+t) for t in range(B+1)]
    F=[0]*(B+1);P=[1]
    for h in range(B+1):
        assert V[0]%factorial(h)==0
        for i,t in enumerate(P):F[i]+=t*(V[0]//factorial(h))
        P=[a-h*t for a,t in zip([0]+P,P+[0])]
        V=[b-a for a,b in zip(V,V[1:])]
    assert F[0] and sum(c*(-b-1)**i for i,c in enumerate(F))==value(-1)
    for j,c in enumerate(F):
        m=max(n-j,0)
        assert vp(c)>=sum(max(0,(i-T+2)//2-vp(factorial(T-1))) for i in range(m))
        stats['coefficients']+=1
    cut=(n+1)//2
    for M in (1,3,n,2*n):
        q=3**M
        u,v=[sum(a*(-q)**i for i,a in enumerate(F[r::2])) for r in (0,1)]
        assert vp(u*u+q*v*v)>=min(min(map(vp,F[:cut])),M*cut)
        stats['resultants']+=1

def run_box(L,J,c,I,stats):
    a,b=9**L,25**L
    s={sum(x*b**j for j,x in enumerate(t))%a
       for t in product(range(c),repeat=J+1)}
    if len(s)<a:
        stats['missed small boxes']+=1
        return
    q=a**I
    r={0}
    for i in range(I):
        r={(x*a+y)%q for x in r for y in s}
    assert len(r)==q
    stats['filled boxes']+=1

def main():
    C=Counter()
    for p,b in [(9**i,25**i) for i in range(1,8)]+[(101,7),(19**4,2),(7,4)]:
        for h in (1,2,5,7,11,13,23):
            if h%p==0:continue
            z=[(h*b**i+p//2)%p-p//2 for i in range(8)]
            test_h(z,p,b,C)
    for case in ((7,1,6,2),(8,2,6,3),(9,3,5,3),(10,2,9,2)):
        test_b(*case,C)
    for L in (1,2):
        for J,c in product(range(2,6),range(2,5)):
            run_box(L,J,c,2,C)
    print(C)
if __name__=='__main__':
    assert __debug__
    main()
