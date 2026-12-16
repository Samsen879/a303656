# OPENBLAS_NUM_THREADS=1 python3 -I -B code/fold_gap.py
"""Tate coefficients, isolated output orders and p-adic collision losses."""
from collections import Counter,defaultdict
from math import comb,factorial,gcd,lcm
from fractions import Fraction as F
from sympy import Matrix
C=Counter()
def vp(x,p):
    if not x:return 10**6
    if isinstance(x,F):return vp(x.numerator,p)-vp(x.denominator,p)
    t=0
    while x%p==0:
        x//=p
        t+=1
    return t
def gauss(p,e,N):
    return min(e*j-vp(factorial(j),p) for j in range(N,2*N+1))

def classes(z,p,e):
    m=defaultdict(list)
    for i,a in enumerate(z):
        assert a%p
        m[a%p**e].append(i)
    return list(m.values())

def solve(z,ps,M,L,aa,K,B):
    n=len(z)
    parts=[(p,e,classes(z,p,e)) for p,e in ps]
    mat=Matrix([[a**t*t**j if i in cl else 0 for i,a in enumerate(z) for j in aa]
                for p,e,g in parts for cl in g for t in range(M)])
    V=mat.nullspace()
    if not V:return
    C['systems']+=1
    def binomtest(b):
        # Power to binomial via forward differences.
        return [sum((-1)**(k-j)*comb(k,j)*sum(v*j**a for a,v in enumerate(b)) for j in range(k+1))
                for k in range(L+1)]
    def poly(b,t):return sum(v*t**i for i,v in enumerate(b))
    for col in V[-3:]:
        num=lcm(*(int(x.q) for x in col))
        v=[int(t) for t in col*num]
        P=[[v[i*len(aa)+aa.index(j)] if j in aa else 0 for j in range(L+1)] for i in range(n)]
        binb=list(map(binomtest,P))
        assert all(poly(b,t)==sum(c*comb(t,l) for l,c in enumerate(d))
                   for b,d in zip(P,binb) for t in (0,1,M,M+4))
        for p,e,groups in parts:
            gamma=gauss(p,e,M)-e*L
            for cl in groups:
                s=len(cl)
                pivot=z[cl[0]]
                for shift in [0,2]:
                    # Compute ordinary coefficients from a truncated p-adic logarithm.
                    # A tail of 80 terms has valuation >=40 here.
                    prec=gamma+5
                    assert 0<prec<=28
                    m=p**(prec+12)
                    def logmod(a):
                        u=a*pow(pivot,-1,m)%m-1
                        y=0
                        for i in range(1,81):
                            w=p**vp(i,p)
                            y+=(-1)**(i-1)*(pow(u,i,m*w)//w)*pow(i//w,-1,m)
                        return y%m
                    S=[0]*(M+8)
                    for i in cl:
                        a=z[i]
                        delta=logmod(a)
                        if i!=cl[0]:
                            assert vp(delta,p)==vp(a-pivot,p)
                        for j in range(L+1):
                            b=sum(P[i][h]*comb(h,j)*shift**(h-j) for h in range(j,L+1))*a**shift
                            for r in range(len(S)-j):
                                f=factorial(r)
                                w=p**vp(f,p)
                                S[j+r]+=b*(pow(delta,r,m*w)//w)*pow(f//w,-1,m)
                    assert all(vp(c,p)>=gamma for c in S)
                    C['coefficients']+=len(S)
                for i in cl:
                    if not P[i][K]:continue
                    assert all(not P[i][j] for i in cl for j in range(max(0,K-B+1),K))
                    assert all(not P[i][j] for i in cl for j in range(K+1,min(K+s,L+1)))
                    loss=sum(vp(z[i]-z[j],p) for j in cl if j!=i)
                    val=vp(P[i][K],p)+vp(factorial(L),p)
                    thr=min(gamma+vp(factorial(L),p),gauss(p,e,B+s-1))-loss
                    assert val>=thr
                    C['nonzero isolated']+=1
                    C['positive gap']+=int(thr>0)
                    C['sharp']+=int(thr>0 and val==thr)
                    C['extra collision']+=int(loss>e*(s-1))
                    C['internal']+=int(bool(K<L))
        # A long coefficient operator supported at 0 and 10^5 with no overlap.
        for p,e,groups in parts:
            mm=gauss(p,e,M)-e*L+vp(factorial(L),p)
            for cl in groups:
                for i in cl:
                    # Exact solution which annihilates the other frequencies by constant shifts.
                    if not P[i][K]:continue
                    c=[1]
                    for j,a in enumerate(z):
                        if j!=i:
                            for _ in range(L+1):
                                c=[u-a*v for u,v in zip([0]+c,c+[0])]
                    def act(i):
                        return [factorial(L)*sum(w*z[i]**r*sum(P[i][h]*comb(h,j)*r**(h-j)
                                  for h in range(j,L+1)) for r,w in enumerate(c)) for j in range(L+1)]
                    Q=act(i)
                    assert any(Q) and all(vp(t,p)>=mm for t in Q)
                    for j in cl:
                        if i!=j:assert not any(act(j))
                    # Multiplication by an arbitrary sparse polynomial preserves the estimate.
                    large={u+j:b*t for u,b in [(0,-2),(10**5,1)] for j,t in enumerate(Q)}
                    assert all(vp(t,p)>=mm for t in large.values())
                    C['isolation']+=1

def main():
    for z,ps in [([1,729,729**2,729**3],[(7,1)]),
                 ([1,8,15,50],[(7,1)]),([1,50,99,148],[(7,2)]),
                 ([1,102,203,304],[(101,1)]),([9**(15*i) for i in range(4)],[(7,1),(11,1)]),
                 ([1,12,23,133],[(11,1)]),
                 ([9**i for i in range(0,24,3)],[(7,1),(11,1)])]:
        for M,L,B,internal in [(7,2,2,0),(6,3,2,0),(10,5,3,0),(11,6,2,0),(15,10,2,1)]:
            K=L if not internal else L-4
            aa=list(range(K-B+1))+[K]+list(range(K+4,L+1))
            solve(z,ps,M,L,aa,K,B)
    print(C)
if __name__=='__main__':main()
