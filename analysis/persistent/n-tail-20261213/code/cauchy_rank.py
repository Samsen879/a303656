# OPENBLAS_NUM_THREADS=1 python3 -I -B code/cauchy_rank.py
"""Confluent Hankel ranks, jet normalization, derivative system and positive kernel."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial,comb
from random import Random
from sympy import Matrix
import mpmath as mp
C=Counter()
rng=Random(153301)
p=1000003
def rank(A):
    B=[a[:] for a in A]
    m=len(B)
    n=len(B[0])
    r=0
    for j in range(n):
        k=next((i for i in range(r,m) if B[i][j]),None)
        if k is None:continue
        B[r],B[k]=B[k],B[r]
        l=pow(B[r][j],-1,p)
        for i in range(r+1,m):
            if not B[i][j]:continue
            t=B[i][j]*l%p
            B[i]=[(u-t*v)%p for u,v in zip(B[i],B[r])]
        r+=1
    return r
def test(Z,L,mode):
    n=len(Z)
    d=L-2*n
    q=L+d+1
    assert d>=0
    e=2*L-1
    A=[[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if mode==0:A[i][j]=0
            if mode==1:A[i][j]=(i-j)**2+11
            if mode==2:A[i][j]=rng.randrange(p)
            if mode==3:A[i][j]=rng.randrange(3)*(-1)**i
    G=[[[0]*n for _ in range(n)] for k in range(2*L+1)]
    for i,j in product(range(n),repeat=2):
        t=Z[i]+Z[j]
        assert t%p
        G[0][i][j]=pow(t,-1,p)
        a=A[i][j]
        for k in range(1,2*L+1):
            g=pow(t,k-1,p)*pow(factorial(k-1),-1,p)%p
            G[k][i][j]=g*a%p
            # Differential equation at the coefficient of x^k.
            assert ((k-1)*G[k][i][j]-t*G[k-1][i][j]+g)%p==0
            a=(a-pow(k,-1,p))%p
            C['ode']+=1
    K=[[G[u+v][i][j] for v in range(L+1) for j in range(n)]
                      for u in range(L+1) for i in range(n)]
    r=rank(K)
    assert r>=n*(d+1)-q
    B=[[G[h-v][i][j] for v in range(d+1) for j in range(n)]
          for h in range(d+1,q) for i in range(n)]
    assert rank(B)<=r
    C['full']+=int(r==len(K))
    C['rank']+=1
    C['asym']+=int(mode>1)
    # Test the derivative transformation including its inhomogeneous term.
    P=[[rng.randrange(p) for _ in Z] for _ in range(d+1)]
    def conv(P):
        return [[sum(G[h-v][i][j]*P[v][j] for j in range(n) for v in range(min(h+1,len(P))))%p
                 for i in range(n)] for h in range(q)]
    N=conv(P)
    P1=[[(h*P[h][i] if h<len(P) else 0)+(Z[i]*P[h-1][i] if h else 0) for i in range(n)]
        for h in range(len(P)+1)]
    YP=conv(P1)
    w=[sum(P[v][i]*pow(Z[i],h-v,p)*pow(factorial(h-v),-1,p)
               for i in range(n) for v in range(min(h+1,len(P))))%p for h in range(q)]
    for h in range(q):
        for i in range(n):
            lhs=(h-1)*N[h][i]-(Z[i]*N[h-1][i] if h else 0)
            if h<len(P): lhs+=sum(G[0][i][j]*P[h][j] for j in range(n))
            lhs+=sum(w[h-1-v]*pow(Z[i],v,p)*pow(factorial(v),-1,p) for v in range(h))
            assert (lhs-YP[h][i])%p==0
            C['pair shifts']+=1

def harmonic(k):
    return sum((F(1,i) for i in range(1,k+1)),F(0))

def direct(a,b,L):
    e=2*L-1
    t=a+b
    for u,v in product(range(L+1),repeat=2):
        # Rational correction by multiplying Taylor series of (t+x+y)^e and log(1+(x+y)/t).
        n=u+v
        raw=sum((F((-1)**(k-1)*comb(e,n-k)*comb(n,u)*a**u*b**v,k)
                 *F(t)**(e-n) for k in range(1,n+1)),F(0))
        s=2*L-n
        g=F(1,t) if not s else F(t**(s-1),factorial(s-1))*(harmonic(e)-harmonic(s-1))
        assert raw==g*F(factorial(e)*a**u*b**v,factorial(u)*factorial(v))
        C['jet normalization']+=1

def sign(Z,L,M):
    T=Matrix([[a**t*comb(t,h) for a in Z for h in range(L+1)] for t in range(M)])
    V=T.nullspace()
    mp.mp.dps=70
    e=2*L-1
    for col in V[:2]:
        c=[mp.mpf(int(v.p))/int(v.q) for v in col]
        def fun(t):
            return sum(mp.exp(-z*t)*sum(c[i*(L+1)+h]*(-z*t)**h/factorial(h) for h in range(L+1))
                       for i,z in enumerate(Z))
        R=mp.mpf(0)
        H=lambda r:sum((mp.mpf(1)/k for k in range(1,r+1)),mp.mpf(0))
        for i,a in enumerate(Z):
            for j,b in enumerate(Z):
                t=a+b
                for u,v in product(range(L+1),repeat=2):
                    s=2*L-u-v
                    g=1/mp.mpf(t) if not s else (mp.log(t)+H(e)-H(s-1))*t**(s-1)/factorial(s-1)
                    R+=g*c[i*(L+1)+u]*c[j*(L+1)+v]*a**u*b**v/(factorial(u)*factorial(v))
        S=mp.quad(lambda t:fun(t)**2/t**(e+1),[mp.mpf("1e-8"),mp.mpf("0.01"),mp.mpf(1),mp.inf])
        assert R>0 and abs(S-R)<mp.mpf("1e-23")*(1+R)
        C['positive integral']+=1

def main():
    for n in [2,3,4,5]:
        for m in [2,4]:
            for mode in range(4):
                test([9**(i//2)*25**(i%2) for i in range(n)],m*n,mode)
    for n in (3,4,5):
        for mode in (0,2):test(list(range(1,n+1)),10*n,mode)
    for a,b in [(1,1),(1,729),(9,25)]:
        for L in range(1,7):direct(a,b,L)
    for L in (1,2):sign([1,3,6],L,2*L+1)
    print(C)
if __name__=='__main__':main()
