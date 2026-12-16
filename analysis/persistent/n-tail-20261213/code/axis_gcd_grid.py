# Replay: python3 -I -B -S code/axis_gcd_grid.py
from collections import Counter
from itertools import product, combinations
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import index

def q(h,g):
    return gcd(9**h-1,25**g-1)

def grids(c):
    for X,Y in [(2,3),(3,3),(2,7),(7,2),(6,10),(10,5),(9,15)]:
        cases=list(product([X,X+1,2*X-1],[Y,Y+1,2*Y-1]))
        if min(X,Y)>=6:
            cases=list(product([X,X+3,2*X-1],[Y,Y+3,2*Y-1]))
        cases=sorted(set(cases))
        for n in [1,2,3,4,len(cases)]:
            for S in list(combinations(cases,n))[:14]:
                H=max(h for h,g in S)
                G=max(g for h,g in S)
                pts=[(H-h,G-g) for h,g in S]+[(H,G)]
                M=prod(q(h,g) for h,g in S)
                for r in range(1,n+2):
                    N=r*max(X,Y)
                    E=[(i,j) for i in range(N//X+1) for j in range((N-X*i)//Y+1)]
                    R=[[9**(a*i)*25**(b*j) for i,j in E] for a,b in pts]
                    rank,vol=index(R)
                    assert max(max(row) for row in R)<=25**(2*N)
                    c['rank_trials']+=1
                    if rank==n+1:
                        assert vol%M==0
                        c['fullrank']+=1
                        if n>1:
                            c['overlap']+=1
                            if M//lcm(*(q(h,g) for h,g in S))>8**(n-1):
                                c['extra']+=1
                        break
                else:
                    raise AssertionError(S)
                for h in {h for h,g in S}:
                    gs=[g for a,g in S if a==h]
                    Q=prod(q(h,g) for g in gs)
                    assert ((9**h-1)*prod(25**abs(a-b)-1 for a,b in combinations(gs,2)))%Q==0
                    c['column']+=len(gs)>1
                for g in {g for h,g in S}:
                    hs=[h for h,b in S if b==g]
                    Q=prod(q(h,g) for h in hs)
                    assert ((25**g-1)*prod(9**abs(a-b)-1 for a,b in combinations(hs,2)))%Q==0
                    c['row']+=len(hs)>1

def params(c):
    for v in list(range(1,2501))+[10**k for k in range(5,151,5)]:
        b=v.bit_length()
        K=10**32*v*v*b
        J=10**24*b
        assert (2*K).bit_length()<=120*b
        assert K>=10**8*v*v*J
        assert (K+1)*(K+1)*4*K <= 32*K*(K*(K-1)//3)
        assert 2*10**21*(2*K).bit_length()<=4*J
        k=30000*v*v
        m=2*k
        assert 100*m*m.bit_length() <10**8*v*v*b
        assert 10**8*v*v*b*30*b*K**3<=10**110*v**8*b**5
        assert (24*v*v).bit_length()+2 <= 10*b
        c['dyadic']+=1
    for n in range(1,5000):
        for J in [1,10**24,10**24*7]:
            N=isqrt(256*J*n-1)+1
            u=2*n//(N+2)
            if u:
                assert 8*u<=N
                assert (2*n+J*u*(N-u+3))*4<N*(N-u+3)
            c['hilbert']+=1

def main():
    c=Counter()
    grids(c)
    params(c)
    print(dict(c))
if __name__=='__main__':main()
