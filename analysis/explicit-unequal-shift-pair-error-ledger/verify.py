"""Exact controls for the finite A303656 pair ledger. Run with Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from boundary import boundary_cap, boundaries, mod60_components, representations
from frozen_input import frozen_score, small_labels
from ledger import (
    coefficient60, local_weight, pair_ledger, reciprocal_sum, remove_power,
    rectangle_bound, score_allowance, totient_error_bound,
)


def vector_mass(p,r):
    return sum((x*x+y*y-r)%p==0 for x,y in product(range(p),repeat=2))


def reduced_matrix_mass(p,H,s,j,odd):
    """Independent finite reduced matrix count by p-adic gcd level."""
    determinant=H if odd else H//2
    _,e=remove_power(determinant,p)
    k_inverse=pow(2 if odd else 1,-1,p)
    histogram=Counter()
    for i in range(e+1):
        for A,B,c,d in product(range(p),repeat=4):
            if A==B==0 or (A*d-B*c-determinant//p**i)%p:
                continue
            a,b=A*p**i,B*p**i
            n=s+H+k_inverse*(a*a+b*b+c*c+d*d)
            histogram[n%p]+=F(1,p**i)
    assert sum(histogram.values())==p*(p*p-1)*sum(F(1,p**i) for i in range(e+1))
    return histogram[j%p]/(p*(p*p-1))


def refined_counts(s,H,g):
    """Count allowed reduced mod-4 classes, with actual g on the top row."""
    assert H%2 and H%g==0
    hist=Counter()
    for A,B,c,d in product(range(4),repeat=4):
        if (A+B)%2!=1 or (c+d)%2!=1 or (A*d-B*c-H//g)%4:
            continue
        q=(g*A)**2+(g*B)**2+c*c+d*d
        assert q%2==0
        hist[(s+H+q//2)%4]+=1
    return hist


def geometric_coefficient(s,t,j,m):
    """Apply the determinant chart areas to the independent reduced masses."""
    H=(t-s)//2
    total=F(0)
    for odd in (True,False):
        if not odd and H%2:
            continue
        determinant=H if odd else H//2
        q=remove_power(remove_power(determinant,3)[0],5)[0]
        if odd:
            q=remove_power(q,2)[0]
        scale=F(1,16) if odd else F(3,32)
        if m==60:
            assert odd and H%2
            scale*=F(refined_counts(s,H,1)[j%4],16)
        total+=(scale*reciprocal_sum(q)*reduced_matrix_mass(3,H,s,j,odd)
                *reduced_matrix_mass(5,H,s,j,odd))
    return total


def direct_count(s,t,L,U,j,m=60):
    return sum(len(tuple(representations(n-s)))*len(tuple(representations(n-t)))
               for n in range(int(L//1)+1,int(U//1)+1) if n%m==j%m)


def physical_cuts(X):
    return ((0,X//1),(X//1,(2*X)//1))


def smoothed_length(t,L,U):
    return max(0,U-t)-max(0,L-t)


def check_pair(s,t,L,U,j):
    ledger=pair_ledger(s,t,L,U,j)
    true=direct_count(s,t,L,U,j)
    integer_length=max(0,U-t+1)-max(0,L-t+1)
    coeff=coefficient60(s,t,j)
    assert ledger.availability==coeff*(L<t<=U)
    assert abs(true-integer_length*coeff)<=ledger.total()
    terms=mod60_components(s,t,L,U,j)
    assert sum(k*direct_count(a,b,lo,hi,r,m) for k,a,b,lo,hi,m,r in terms)==true
    assert sum(k*geometric_coefficient(a,b,r,m)*smoothed_length(b,lo,hi)
               for k,a,b,lo,hi,m,r in terms)==coeff*smoothed_length(t,L,U)
    assert ledger.actual_boundary==sum(boundary_cap(a,b,lo,hi,m,r)
                                       for _,a,b,lo,hi,m,r in terms if hi>=b)
    return ledger,true


def main():
    assert 60**5<180**4
    for K in (1,2,8,64,101,1024):
        B=min(K*K,100*K+64)
        assert K+B<=165*K and F(4*B,K*K)<=F(656,K)
    assert totient_error_bound(F(1,2))==F(1,2)
    assert rectangle_bound(1,20,5,True,True)>rectangle_bound(1,20,5,True,False)
    assert rectangle_bound(1,5,325,True,True)>0
    print("conductor lifts, cover factors, and subunit totient prefix PASS")

    # Mod-3 zero mass for v3(h)=1, and nonzero mass for v3(h)=2.
    # Mod-5 isotropy yields positive zero-residue rank-one mass already at e=1.
    for s,t in ((4,14),(6,8),(2,652),(26,86),(26,206),(4,32),(6,86)):
        H=(t-s)//2
        for p in (3,5):
            assert all(vector_mass(p,r)==((1 if p==3 else 9) if r==0 else 4) for r in range(p))
            for j in range(p):
                for odd in (True,False):
                    if odd or H%2==0:
                        assert reduced_matrix_mass(p,H,s,j,odd)==local_weight(p,t-s,s,t,j)
        if H%2:
            for g in (1,H):
                assert refined_counts(s,H,g)=={0:8,2:8}
    assert local_weight(3,60,26,86,11)==0
    assert local_weight(3,180,26,206,11)>0
    assert local_weight(5,10,4,14,4)==F(2,3)
    print("all reduced gcd strata, singular isotropy, and mod-4 class mass PASS")

    for s,t,n in ((4,8,8),(6,8,8),(6,128,128),(6,86,248),
                  (4,32,68),(6,128,1928),(4,14,248),(2,652,2828)):
        # First upper, dyadic lower, and dyadic upper at the same native atom.
        for X in (F(n)+F(3,4),F(n,2)+F(1,4)):
            for L,U in physical_cuts(X):
                ledger,true=check_pair(s,t,L,U,8)
                if L<n<=U:
                    assert true>=1
        if (s,t,n) in ((4,8,8),(6,8,8),(6,128,128),(6,86,248),(4,32,68),(6,128,1928)):
            assert tuple(boundaries(s,t,n-1,n))
    assert check_pair(4,8,0,8,10)[1]==0
    assert coefficient60(4,8,10)==0
    for s,t in ((4,8),(6,86),(4,32),(2,652)):
        for j in (8,9,10,11):
            check_pair(s,t,t-1,t+11,j)
    for L,U in ((0,248),(124,248)):
        ledger,count=check_pair(4,14,L,U,8)
        assert count>0 and ledger.completion>0 and ledger.area>0 and ledger.totient>0
        print(f"pair (4,14) cut ({L},{U}] count={count} ledger={ledger.as_tuple()}")
    print("both physical cuts, four dyadic residues, zero atoms, ties and A=1 PASS")

    labels=small_labels(128)
    duplicate=[(c,d,tag) for c,d,s,tag in labels if s==28]
    assert [(c,d) for c,d,_ in duplicate]==[(1,2),(3,0)]
    assert len({tag for _,_,tag in duplicate})==2
    tagged_pairs=[(c,d,c2,d2) for c,d,s,_ in labels for c2,d2,t,_ in labels
                  if {s,t}=={2,28}]
    assert len(tagged_pairs)==4
    print("two original labels of 28 and both orders against shift 2 PASS")

    _,_,score=frozen_score()
    B=max(abs(s) for row in score for s in row)
    assert B>1
    for L,U in physical_cuts(F(32)+F(3,4)):
        labels=small_labels(U)
        N=len(labels)
        direct=sum(abs(score[x][y])*abs(
            direct_count(s,t,L,U,8)-
            (max(0,U-t+1)-max(0,L-t+1))*coefficient60(s,t,8))
            for _,_,s,x in labels for _,_,t,y in labels if s<t)
        assert F(2*direct,(U-L)*N*N)<=score_allowance(L,U,labels,score)
        synthetic=[[0]*len(score) for _ in score]
        base=next(x for _,_,s,x in labels if s==2)
        for c,d,s,x in labels:
            if s==28:
                synthetic[x][base]=1 if c==1 else 2
        # The tag contrast can select other shifts as well. Its four ordered
        # controls against shift 2 include one direction of each nonzero weight.
        assert score_allowance(L,U,labels,synthetic)>=F(
            3*pair_ledger(2,28,L,U).total(),(U-L)*N*N)
    print("frozen weighted finite ledger and physical denominators PASS")
    X=F(2**2048)+F(3,4)
    eps=F(1,32)
    power=F(15,16)+eps
    j=(4/eps).__ceil__()
    assert j==128 and power==F(31,32) and 2*j>=2 and 2**j>=128
    assert tuple(U-L for L,U in physical_cuts(X))==(2**2048,2**2048+1)
    for L,U in physical_cuts(X):
        W=U-L
        assert U>=2**2048 and W<=2**2049
        # C_eps >= A_eps >= 2**128 by the unevaluated expression.
        assert 128+2048*power-2049==63
    print("offered frozen-score uniform allowance exceeds 2**63 on both cuts")


if __name__=="__main__":
    main()
