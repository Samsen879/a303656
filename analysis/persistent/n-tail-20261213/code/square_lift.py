#!/usr/bin/env python3
"""Here: python3 -I -B code/square_lift.py"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb,gcd,prod,isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angular import key
from block import kernel
from energy import fk


def mul(P,Q):
    R=defaultdict(int)
    for (i,j),a in P.items():
        for (u,v),b in Q.items():R[i+u,j+v]+=a*b
    return {k:v for k,v in R.items() if v}


def raised(P,n):
    R={(0,0):1}
    for _ in range(n):R=mul(R,P)
    return R


def norm(P):return sum(map(abs,P.values()))
def val(P,X,Y):return sum(c*X**i*Y**j for (i,j),c in P.items())
def act(P,d):return {(d*i,d*j):c for (i,j),c in P.items()}


def forced(X,Y,u,v):
    a,b=X**u-1,Y**v-1
    g=gcd(a,b)
    return {(u,0):b//g,(0,v):-a//g,(0,0):(a-b)//g}


def order_at(P,A,B):
    for t in range(1+max(i+j for i,j in P)):
        for a in range(t+1):
            b=t-a
            if sum(c*comb(i,a)*comb(j,b)*A**(i-a)*B**(j-b) for (i,j),c in P.items() if i>=a and j>=b):return t
    raise AssertionError


def moments(P,m,group):
    for a in range(m):
        for b in range(m-a):
            z=defaultdict(int)
            for (i,j),c in P.items():z[group(i,j)]+=c*comb(i,a)*comb(j,b)
            assert not any(z.values())


def product_test(X,Y,u,v,m,n,W=1):
    A=forced(X,Y,u,v);B=forced(X*X,Y*Y,u,v)
    P=mul(raised(A,m),raised(B,n))
    Q=mul(raised(act(A,2),m),raised(B,n))
    assert val(P,X,Y)==val(P,X*X,Y*Y)==0
    assert val(A,X*X,Y*Y)*val(B,X,Y)!=0 and val(Q,X,Y)!=0
    for f in (P,Q):
        assert order_at(f,1,1)==m+n
        moments(f,m+n,lambda i,j:(i%u,j%v))
    assert norm(A)**m*norm(B)**n<=norm(P)*2**((u+2*v)*(m+n))
    assert norm(Q)<=norm(A)**m*norm(B)**n
    assert (X**u-1)%W==(Y**v-1)%W==0
    assert not val(Q,X,Y)%W**(m+n)
    return len(P),len(Q)


def group_test():
    stats=[]
    for base,L,u,v,m,n in [(9,1,3,3,3,1),(-3,3,3,3,2,2),(9,1,9,9,2,1),
                           (-3,9,3,1,3,2),(9,57,3,1,2,1),(9,5,3,5,2,1)]:
        X,Y=base**L,25**L
        W=gcd(X**u-1,Y**v-1)
        stats.append((u,v,W,*product_test(X,Y,u,v,m,n,W)))
    # Include nontrivial angular slopes with the actual lifted primes.
    for q,L,d,r,A,B,p in [(5,5,1,3,1,2,31),(5,5,1,27,1,18,271),
                          (5,25,1,3,1,0,151),(7,7,1,5,1,7,71)]:
        X,Y=9**L,25**L
        assert fk.top_prime(p)==q and pow(X,d*A,p)==pow(Y,d*B,p)
        u=v=r*d
        assert pow(X,u,p)==pow(Y,v,p)==1
        # A factor whose two monomials collapse only after taking the angular quotient.
        f={(d*A,0):1,(0,d*B):-1}
        R=forced(X,Y,u,v);S=forced(X*X,Y*Y,u,v)
        T=mul(mul(act(R,2),S),raised(f,3))
        moments(T,5,lambda i,j:key(i,j,d,r,A,B))
        assert val(T,X,Y) and not val(T,X,Y)%p**5
    # The equivalence of Hasse moments in two bases includes rectangular systems.
    for cells in [[(3,1,3,1),(1,5,2,1)],[(1,1,5,1),(3,3,2,1),(9,9,1,1)]]:
        R,_,_=kernel(cells)
        for f in [R,act(R,2)]:
            for u,v,m,_ in cells:moments(f,m,lambda i,j:(i%u,j%v))
    print("simultaneous zeros before, selective squaring after",stats)
    print("angular and mixed rectangular moments PASS")


def constants():
    for B in (1,2,3,7,25,64,256,4096):
        assert 3*B<=4**B and 3*389+3*2<1200
        assert 389*B<1200*B*B
    assert 1200*(2*256)**2<3**18
    assert 1200*(2*42)**2<3**15
    for K in [21,50,100,288,1000,10**5,10**12,10**100]:
        A=K-1
        D=(A-18)//2
        if D>0: assert A>=18+2*D
    print("height and round constants PASS")


if __name__=="__main__":
    assert __debug__
    group_test()
    constants()
