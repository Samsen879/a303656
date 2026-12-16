# OPENBLAS_NUM_THREADS=1 python3 -I -B code/fold_balance.py
"""Projector bound for vector-valued folded Hasse polynomials."""
from collections import Counter
from itertools import product
from pathlib import Path
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from sympy import Matrix,eye,zeros,binomial,Rational as Q
stats=Counter()

def bound(z,blocks,E,s,kappa):
    n=len(z)
    B=Matrix([[int(i in b) for partition in blocks for b in partition] for i in range(n)]).T
    D=sum(e.cols for e in E)
    S=Matrix.diag(*E)
    F=Matrix.vstack(*[Matrix.hstack(*[B[i,j]*eye(s) for j in range(n)]) for i in range(B.rows)])
    t=D-(F*S).rank()
    # The exact row projector is admissible after normalizing by the diagonal.
    independent=B.T.rref()[1]
    R=B[list(independent),:]
    P=R.T*(R*R.T).inv()*R
    assert P*P==P and P*B.T==B.T
    assert D<=s*kappa
    c=B.T*B/len(blocks)
    for K in (c,P):
        ratios=[K[i,j]/K[i,i] for i in range(n) for j in range(n) if i!=j]
        for h in (0,(max(ratios)+min(ratios))/2):
            if h>=1:continue
            rho=max(abs(a-h) for a in ratios)/(1-h)
            assert t<=(D-t)*rho**2*(kappa-1)
            stats['projector tests']+=1
            if t:stats['positive t']+=1
            if t and rho<1:stats['gain']+=1
            if t and t==(D-t)*rho**2*(kappa-1):stats['exact']+=1

def whole(z,primes):
    blocks=[[{i for i,a in enumerate(z) if a%p==r} for r in sorted(set(a%p for a in z))]
            for p in primes]
    for M in range(3,9):
        for d in range(2,M):
            for s in [1,min(2,d),d]:
                # Generate s-dimensional proper U. Every scalar subspace has injective generic s-1 jet.
                # Test a common-factor model with relations f_i=f_j when M is sufficiently large.
                if s==1:
                    H=Matrix([(-1)**j*sum(comb(d,j-k)*z[0]**(j-k)*comb(d,k)*z[1]**k
                       for k in range(max(j-d,0),min(j,d)+1)) for j in range(M)])
                    if 2*d>=M:continue
                else:
                    H=Matrix([[int(j==k) for k in range(s-1)]+[(-z[0])**j*comb(d,j)]
                              for j in range(M)])
                E=[]
                for a in z:
                    K=Matrix([[comb(j,i)/Q(a)**(j-i) for j in range(M)] for i in range(d)])
                    V=(K*H).nullspace()
                    E.append(Matrix.hstack(*V) if V else zeros(s,0))
                bound(z,blocks,E,s,Q(M-1,d-s+1))
                stats['scalar']+=1

def diagonal(n,d,edges,parts):
    # Vector polynomial model with injective order-zero evaluations.
    z=[9**i for i in range(n)]
    # Coordinate l is multiplied by the product over its listed endpoints.
    s=len(edges)
    E=[eye(s)[:,[j for j,e in enumerate(edges) if i in e]] for i in range(n)]
    M=1+d*max(map(len,edges))
    bound(z,parts,E,s,Q(M-1,d))
    stats['vector']+=1

def main():
    for z,ps in [([9**i for i in range(5)],(7,)),([1,9**3,9**6,25],(7,11))]:
        for p in ps:assert (p-1)%fk.order(9,p)==0
        whole(z,ps)
    for n in range(3,11):
        for d in (1,2):
            single=[[set(range(n))]]
            bipart=[[set(range(0,n,2)),set(range(1,n,2))]]
            miss=[[set(range(n))-{i},{i}] for i in range(n)]
            diagonal(n,d,[set(range(n))],single)
            diagonal(n,d,[set(range(n)),set(range(n))-{0}],bipart)
            diagonal(n,d,[{i,i+1} for i in range(n-1)],miss)
    for d in (1,2):
        for k in (2,3,4):
            n=2**k
            # All coordinate folds on the cube. Alternating signs give a common null vector.
            parts=[[{i for i in range(n) if ((i>>u)&1)==v} for v in (0,1)] for u in range(k)]
            diagonal(n,d,[set(range(n))],parts)
            # Use every pair direction of the binary cube as the paired folds.
            parts=[[{i,i^a} for i in range(n) if i<(i^a)] for a in range(1,n) if a.bit_count()%2]
            diagonal(n,d,[set(range(n))],parts)
    print(stats)
if __name__=='__main__':main()
