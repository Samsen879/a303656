"""Check Jacobi and the constructed all-split control by alternate routines."""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys
from sympy import Poly, Symbol, jacobi_symbol

sys.path.insert(0,str(Path("sources/2040").resolve()))
with redirect_stdout(StringIO()):
    src=run_path("sources/2040/replay.py")
t,G,J,C,D,P,s=(src[k] for k in ("t","G","J","C","D","A","s"))
X=Symbol("X")
derivative=t**19*(27*t**7-20)
Delta=derivative*J[0]
assert C==(G[0]+t**27-t**20)//(441*39929)
assert gcd(C,Delta*J[-1]*2*441*39929)==1
assert isqrt(J[-1])**2==J[-1]
assert tuple(int(jacobi_symbol(a,C)) for a in (derivative,J[0],Delta))==(1,-1,-1)
reject=Poly(X**7+X+C*C,X)
assert Poly(reject,X,modulus=2).is_irreducible
assert reject.eval(0)%C==0 and reject.diff().eval(0)==1
assert 28*t**6*2**682<C
print("actual cofactor Jacobi",1,-1,-1,"bits",C.bit_length())

poly=Poly(sum(c*X**i for i,c in enumerate(P)),X)
assert D.bit_length()==4132 and isqrt(D)**2==D and D%(C*C)==0
assert poly.eval(t)==s*s and poly.eval(0)%4==2
assert all(c%2==0 and c%C==0 for c in P[1:-1])
assert P[-1]==D and P[0]%C==1 and gcd(P[0],D)==1
r=src["delta"]
intervals=[(t+(-4*j-1)*r/32,t+(-4*j+1)*r/32) for j in range(1,8)]
assert all(poly.count_roots(a,b)==1 for a,b in intervals)
assert Poly(sum(c*X**i for i,c in enumerate(J)),X).count_roots()==0
assert sum(J[1:])*r<J[0] and t-r>1
sqrt_valuations = (7, D.bit_length())
print("all-split control real root count and denominator",*sqrt_valuations)

# A weighted integer gcd can be proper even when it meets every prime of C.
toy=5**2*13**3
assert 1<gcd(toy,65)<toy and all(gcd(toy,p)>1 and 65%p==0 for p in (5,13))
# All finite Taylor orders on a three-prime nonsquarefree cofactor.
primes=(3,5,7)
exps=(2,3,4)
n=prod(p**e for p,e in zip(primes,exps))
for pattern in product(range(8), repeat=3):
    jet=[prod(p for p,j in zip(primes,pattern) if i<j) for i in range(8)]
    rest=n
    for i,c in enumerate(jet):
        # Taking a sufficiently high test power is an independent saturation.
        z=gcd(rest,c**max(exps))
        assert rest//z==prod(p**e for p,e,j in zip(primes,exps,pattern) if i==j)
        rest=z
    assert rest==1
print("512 multiplicity partitions, including all full prime powers")
