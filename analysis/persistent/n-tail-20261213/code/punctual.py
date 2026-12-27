# OPENBLAS_NUM_THREADS=1 python3 -I -B code/punctual.py
"""Check complement masks, factor loss and saturation windows in exact arithmetic."""
from collections import Counter
from fractions import Fraction
from math import gcd
from itertools import product
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from arch_window import bez
from skew import dot,dirs
from jet_weights import piv
from sympy import Poly,symbols
C=Counter()
X,Y=symbols('X Y')
rng=Random(4775)

def masks():
    for d in [3,5,9,15,25,27,35,45,75,81,125,135,243]:
        for ab in dirs(d):
            for u in [(0,1),(1,0),(2,-1),(-2,-3),(3,7),(-5,2)]:
                z=bez(*u)
                r=max(map(abs,u))
                m=d//gcd(d,dot(ab,u))
                w=[m*t for t in u]
                # z*(d/m)+ju belongs to the kernel, chosen with shortest projection.
                j=next(j for j in range(m) if (dot(ab,z)*(d//m)+j*dot(ab,u))%d==0)
                v=[(d//m)*s+j*t for s,t in zip(z,u)]
                k=round(Fraction(dot(v,w),dot(w,w)))
                v=[s-k*t for s,t in zip(v,w)]
                assert dot(v,ab)%d==0
                assert abs(v[0]*w[1]-v[1]*w[0])==d
                assert sum(map(abs,v))*m*r<=2*d+(m*r)**2
                if (m*r)**2<=d:
                    assert sum(map(abs,v))*m*r<=3*d
                    C['short masks']+=1
                C['independent masks']+=1

def factors():
    def generate(d):
        return Poly(sum(rng.randint(-4,4)*X**i*Y**j for i in range(d+1)
                        for j in range(d-i+1)),X,Y)
    def norm(f):return sum(map(abs,f.coeffs()))
    for c in range(1,6):
        for n in range(2,11):
            for g in [generate(c),Poly((X-Y)**c,X,Y),Poly((X-1)**c,X,Y),
                      Poly((Y-1)**c,X,Y),Poly((X*Y+1)**c,X,Y)]:
                f=generate(n);h=f*g
                t=h.total_degree();b=g.total_degree()
                assert norm(f)<=(2*(t+1))**(2*b+3)*norm(h)
                assert h.exquo(g)==f
                C['exact divisions']+=1
    for n in range(1,20):
        f=Poly(sum(X**j for j in range(n+1)),X,Y)
        h=f*Poly(X-1,X,Y)
        assert norm(f)>norm(h) or n==1
        C['cancellations']+=1

def monoms(n):return [(i,j) for i in range(n+1) for j in range(n-i+1)]

def saturation():
    # Plane homogeneous forms written on Z=1, Sylvester basis complements.
    p=1009
    for d in range(2,9):
        M=monoms(d)
        for f in [{(0,0):1},{(1,0):1},{(1,0):1,(0,1):1},
                  {(d-1,1):1},{(0,0):1,(1,0):1,(0,1):2},{}]:
            def image(a,b):
                for i,j in product(range(d),repeat=2):
                    yield [f.get((i-u,j-v),0) for u,v in monoms(a)
                           if u<d and v<d and u+v<=b]
            # Rank of multiplication by f in k[X,Y]/(X^d,Y^d).
            def r(b):
                return len(piv(image(2*d-2,b),p))
            length=d*d-r(2*d-2)
            for t in [3*d-3,3*d-2,3*d-1]:
                B=monoms(t)
                A=[{(d,0):1},{(0,d):1},f]
                cols=([g.get((i-u,j-v),0) for i,j in B]
                      for g in A for u,v in monoms(t-d))
                L=len(B)-len(piv(cols,p))
                assert L==d*d-r(t-d)
                if t>=3*d-2:assert L==length
                if L!=length:C['late drops']+=1
                C['homogeneous lengths']+=1
            degs=[]
            for t in range(2*d+2):
                E=monoms(t)
                rows=list(image(2*d-2,2*d-2))
                for j,(i,k) in enumerate(product(range(d),repeat=2)):
                    rows[j]+= [int((i,k)==m) for m in E]
                degs.append(len(piv(rows,p))-(d*d-length))
            assert degs[-1]==length
            step=[b-a for a,b in zip([0]+degs,degs)]
            for j in range(len(step)-1):
                if step[j]<j+1:assert step[j+1]<=step[j]
                C['Hilbert differences']+=1
if __name__=='__main__':
    masks();factors();saturation();print(dict(C))
