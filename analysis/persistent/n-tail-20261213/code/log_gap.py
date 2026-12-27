#!/usr/bin/env python3
"""Replay here with python3 -I -B code/log_gap.py"""
from fractions import Fraction as F
from math import ceil, gcd, isqrt


def log_int(a, terms=100):
    # a = 2^j u. Keep 1 <= u <= 2. Return rational lower, upper.
    assert a > 0

    def approx(u):
        z = (u - 1) / (u + 1)
        x = z
        val = F(0)
        for i in range(terms):
            val += x / (2*i+1)
            x *= z*z
        return 2*val, 2*val + 2*x/((2*terms+1)*(1-z*z))

    j = a.bit_length() - 1
    cut=max(0, j-180)
    c=a>>cut
    lower=approx(F(c,2**(j-cut)))[0]
    upper=approx(F(c+((c << cut) < a),2**(j-cut)))[1]
    return tuple(v*j+w for v,w in zip(approx(F(2)), (lower, upper)))


def log_gap_small():
    unit = 10**50
    (p,r), (q,s) = [(int(unit*x),ceil(unit*y)) for x,y in (log_int(3), log_int(5))]
    assert 1*unit < p < r < 11*unit//10 and q < s < 17*unit//10
    assert log_int(2)[0]*136 > 94
    assert log_int(2)[1] < F(7,10)
    assert log_int(3)[1] < F(11,10)
    # For each denominator check the two neighbours. Remainder interval wholly inside same integer cell.
    best = unit
    B=65536
    for v in range(1,B+1):
        u=v*q//r
        assert v*s//p==u
        for a in (u,u+1):
            if a<=B:
                d=max(a*p-v*s,v*q-a*r)
                assert d>unit//(10**6)
                if d<best:
                    best,a0,b0=d,a,v
    print("1..65536, min gap >=",F(best,unit),"at",a0,b0)
    for a,b in [(140803,96113),(265823332237880,181452653224483),
                (13071407583168838018,8922623786922130851)]:
        lo=max(a*p-b*s,b*q-a*r)
        hi=max(a*r-b*q,b*s-a*p)
        assert lo>unit//10**22 and hi<unit//10**5
        print("near",a,b,"gap * 10^24 in",lo//10**26,ceil(F(hi,10**26)))
    for B in [65537,10**6,10**9,10**32,10**100,3**5000]:
        l,h=log_int(2*B)
        S=ceil(8*l)
        assert S==ceil(8*h)
        T=2**14*S
        n=S*T
        R=4*isqrt(n)
        assert n>=1024 and R==512*S and R<=B and S>=94
        assert 2*n<=2**22*l*l
        assert T*F(11,10)+9*R*S < F(3,10)*n
        assert 4*R*S+log_int(n)[1] < F(1,5)*n
        assert F(T*n,2)*log_int(2*R*B)[1] <= F(n*n,8)
        # Check every small r and extreme cases of the determinant bound.
        ln_n=log_int(n,20)[1]
        for r0 in [*range(32),n//2,n-1,n]:
            m=n-r0
            assert (F(n*n,8)+F(3,10)*m*n-F(9,5)*n*r0-F(m*(m-1),2)
                    +2*n*ln_n+2*n < 0)
    print("constants and determinant ranges PASS")


def rank(a,b,S,T):
    n=S*T
    h=isqrt(2*n)+1
    assert a >= 2*h and gcd(a,b)==1
    mod=1000003
    assert all(mod%d for d in range(2,isqrt(mod)+1))
    pts=[(b*i+a*j,pow(3,i,mod)*pow(5,j,mod)%mod)
         for i in range(2*h) for j in range(2*h)]
    assert len({x for x,y in pts})==len(pts)
    rows=[[pow(x,r,mod)*pow(y,s,mod)%mod for x,y in pts] for s in range(S) for r in range(T)]
    pivots={}
    for row in rows:
        for k,v in enumerate(row):
            if v==0: continue
            if k not in pivots:
                inv=pow(v,-1,mod)
                pivots[k]=[t*inv%mod for t in row]
                break
            basis=pivots[k]
            for j in range(k,len(row)):
                row[j]=(row[j]-v*basis[j])%mod
    assert len(pivots)==n
    return n


if __name__=="__main__":
    assert __debug__
    log_gap_small()
    print("ranks",[[rank(a,b,S,T) for S,T in [(1,3),(2,4),(3,7),(4,12),(5,17)]]
                   for a,b in [(1673,1142),(140803,96113),(265823332237880,181452653224483)]])
