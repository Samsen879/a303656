# OPENBLAS_NUM_THREADS=1 python3 -I -B code/endpoint_rank.py
"""Truncated time rows, complementary zeros, and nonzero Cauchy remainders."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb,lcm
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from sympy import Matrix

C=Counter()
def ranktest(D,L):
    d=D-L
    for h in range(D+1):
        A=Matrix([[sum((-1)**j*comb(D,j)*comb(j,k)*j**l for j in range(h+1,D+1))
                      for l in range(L)] for k in range(d+1)])
        B=Matrix([[sum((-1)**j*comb(D,j)*comb(j,k)*j**l for j in range(h+1))
                      for l in range(L)] for k in range(d+1)])
        assert not any(A+B)
        for r in range(d+1):
            rank=min(L,r+1,h+1,D-h)
            assert A[:r+1,:].rank()==rank
            if rank:assert A[:rank,:rank].det()
            C['truncated ranks']+=1
            if r+1>=L:
                if h+1<L:
                    V=Matrix([[j**l for l in range(L)] for j in range(h+1)])
                elif D-h<L:
                    V=Matrix([[j**l for l in range(L)] for j in range(h+1,D+1)])
                    if not D-h: V=Matrix.zeros(0,L)
                else:
                    V=Matrix.eye(L)
                assert A[:r+1,:].col_join(V).rank()==rank
                C['edge kernels']+=1

def rows(D,L,Z,pan):
    C['panels']+=1
    d=D-L
    I=len(Z)
    cls=[]
    for p in pan:
        assert all(a%p for a in Z)
        g=defaultdict(list)
        for i,a in enumerate(Z):g[a%p].append(i)
        cls.extend(g.values())
    rows=[[z**t*comb(t,l) if i in block else 0 for i,z in enumerate(Z) for l in range(L+1)]
          for t in range(D+1) for block in cls]
    ker=Matrix(rows).nullspace()
    ntest=0
    for w in ker[:4]:
        w=[int(x) for x in w*lcm(*(int(t.q) for t in w))]
        def P(i,j):
            return sum(w[i*(L+1)+l]*comb(j,l) for l in range(L+1))
        A=[[(-1)**j*comb(D,j)*z**j*P(i,j) for j in range(D+1)] for i,z in enumerate(Z)]
        Vs=[]
        H=range(L-1,D-L+1)
        hit=False
        for h in range(D+1):
            Q=[sum(z**h*P(i,j) for i,z in enumerate(Z)) for j in range(D+1)]
            assert Q[h]==0
            for k in range(min(h,d)+1):
                # Direct integral division, compared to truncated divided differences.
                V=-sum(F(A[i][j]*comb(j,k),z**(j-h)*(j-h))
                         for j in range(h+1,D+1) for i,z in enumerate(Z))
                T=-sum(F((-1)**j*comb(D,j)*comb(j,k)*Q[j],j-h) for j in range(h+1,D+1))
                assert V==T
                if h in H and k<L and V:hit=True
                Vs.append((V,k))
                C['coefficient identities']+=1
        if L==0:
            assert not any(u for u,k in Vs)
            C['constant vanishing']+=1
        den=lcm(*range(1,D+2))
        C['nondivisible raw']+=int(any((u*den).numerator%pan[0]**(d+1-k) for u,k in Vs))
        if L>0 and d>=L-1 and len(H)>=I:
            # The range is empty of nonzero P in some scalar systems.
            assert hit
            C['Vandermonde detections']+=1
        C['seen nonzero']+=int(any(u for u,k in Vs))
        ntest+=1
    if ntest: C['nonempty kernels']+=1

def coupled(L,D,n):
    # One fold, many endpoints in a block. D-2L+2 >= n.
    assert D-2*L+2>=n
    rows(D,L,[9**(3*i) for i in range(n)],(7,))

def main():
    for D in range(1,14):
        for L in range(1,D+1):ranktest(D,L)
    for D,L in ((2,0),(3,1),(4,1),(5,2),(7,3),(6,4)):
        rows(D,L,[9**i*25**j for i,j in product(range(4),range(3))],(7,11))
    rows(2,0,[9**(3*i) for i in range(5)],(7,))
    for n in range(4,8):
        for L in range(1,4):coupled(L,n+2*L-2,n)
    print(C)
if __name__=="__main__":main()
