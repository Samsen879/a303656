# OPENBLAS_NUM_THREADS=1 python3 -I -B code/sharp_plateau.py
"""Check partial alternant reductions and matrix-denominator cutoffs."""
from collections import Counter
from math import prod,comb,lcm,factorial
from pathlib import Path
import sys
from random import Random
from itertools import product,permutations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from plateau import (F,unit,zeros,scale,add,power,detpol,mul,Matrix,sign,vol)
from sympy.matrices.normalforms import hermite_normal_form
rng=Random(87521)
C=Counter()

def companion(w,b0,h):
    b=[(z+[0]*h)[:h] for z in b0]
    Z=[[unit(h)]+[zeros(h) for _ in range(w-1)]]
    for r in range(w*h):
        v=Z[-1];T=[zeros(h)]+v[:-1]
        Z.append([add(T[i],mul(b[w-1-i],v[-1])) for i in range(w)])
    return Z

def matrix(w,k,Z):
    return Matrix([[Z[j][t][i-a] if a<=i else 0 for j,a in product(range(k*w),range(k))]
                  for i,t in product(range(k),range(w))])
def matcoeff(A,terms,w,h):
    F0=[[zeros(h) for _ in range(w)] for r in range(w)]
    for j in range(w):
        for deg,q in terms[j].items():
            for i in range(w):F0[j][i]=add(F0[j][i],mul(q,A[deg][i]))
    return detpol(F0,h)

def eigen(k,w,b0,n,i):
    # Test R(y1,...,yw)=product of the same polynomial F(yj),
    # F divisible by x^i after reduction, plus a mixed e_1 - b_1.
    m=k//n;H=m*i*w+1
    if H<=1:return
    Z=companion(w,b0,H)
    b=[(p+[0]*H)[:H] for p in b0]
    var=1
    def addkey(A,v,c):
        if any(c):A[v]=add(A.get(v,zeros(H)),c)
    single={0:[0]*i+[2]+zeros(H-1-i)}
    if n>=2 and i<=n:
        for j,p in enumerate(b):addkey(single,w-1-j,scale(p[:i]+zeros(H-i),-1))
        addkey(single,w,unit(H))
    # F(x,y) has degree < wn, each entry added to the mixed case separately.
    for kind in (0,1):
        base={}
        if kind==0:
            for ind in product(single,repeat=w):
                u=unit(H)
                for q in ind:u=mul(u,single[q])
                addkey(base,ind,u)
        else:
            # F_j(x,Y)=Y^j for j<w-1 and special last pivot, multiply all by x^i
            # in individual layers via the companion relation:
            # R=prod(y_j^w - Σ b_{r,<i} y_j^(w-r)+2x^i) is the first test.
            # Here choose F_0,... in the span with an additional term x^i Y^w.
            X=zeros(H);X[i]=1
            T=power(X,w)
            addkey(base,(0,)*w,T)
            for r in range(w):addkey(base,tuple(int(a==r) for a in range(w)),T)
        A={q:scale(unit(H),sign(q)) for q in permutations(range(w))}
        for _ in range(m):
            D={}
            for v,c in A.items():
                if any(c):
                    for u,t in base.items():addkey(D,tuple(x+y for x,y in zip(v,u)),mul(t,c))
            A={a:v for a,v in D.items() if any(v)}
        # Work with alternating grouped coefficients for efficiency.
        B={v:q for v,q in A.items() if list(v)==sorted(set(v))}
        def reduce(R):
            out=zeros(H)
            for v,q in B.items():
                assert max(v)<w*k
                out=add(out,mul(q,detpol([R[a] for a in v],H)))
            return out
        expected=reduce(Z)
        assert not any(expected[:-1])
        C['nonzero leading']+=expected[-1]!=0
        for cutoff in [m*i,m*(i+1)-1]:
            Q=[[[int(i==j)]+[rng.randrange(-2,3) for _ in range(H-1)] for j in range(w)] for i in range(w)]
            Y=[]
            for z in Z:
                T=[add(*(mul(q,a) for q,a in zip(row,z))) for row in Q]
                Y.append([v[:cutoff+1]+[rng.randrange(-2,3) for _ in range(max(H-1-cutoff,0))] for v in T])
            assert reduce(Y)==expected
            C['cutoffs']+=1
            C['beyond jet']+=H>k
        if kind==0:
            # After reducing only some of the y-variables, group remaining exponents.
            for a in range(1,w):
                d={}
                for v,q in A.items():
                    H0=tuple(v[a:])
                    if H0 not in d:d[H0]=[zeros(H) for _ in range(w**a)]
                    for j,l in enumerate(product(range(w),repeat=a)):
                        c=q
                        for u,t in zip(v,l):c=mul(c,Z[u][t])
                        d[H0][j]=add(d[H0][j],c)
                assert all(not any(z[:a*m*i]) for l in d.values() for z in l)
                C['partial']+=1

def run(k,w,repeated):
    if repeated:
        b=[[-comb(w,j)*F(-2,5)**j if r==j else 0 for r in range(k)] for j in range(1,w+1)]
    else:
        b=[[0]+[F((3*r+j)%7-3,([2,3,5][r%3])) for r in range(1,k)] for j in range(w)]
    Z=companion(w,b,k)
    hh=vol(matrix(w,k,Z))
    for n in range(1,k+1):
        h=vol(matrix(w,n,Z))
        m=k//n
        assert h**(m*m)<=hh*(2*k*w)**(20*m*m*n*w*w)
        C['height']+=1
        C['widened']+=2*w*n>k
        if n in (2,3) and k>=2*n and w<=3:
            eigen(k,w,b,n,n-1)
if __name__=='__main__':
    for w,k in [(2,4),(2,6),(3,4),(3,6),(4,4)]:
        for mode in (0,1):run(k,w,mode)
    print(C)
