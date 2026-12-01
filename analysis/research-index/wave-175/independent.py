"""Independent exact constant, Gram, Pell and polynomial controls."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path
import ast

ROOT = Path(__file__).resolve().parent

def gram_and_constants():
    ps = (7,19,31)
    m = prod(ps)
    def powers(base,start,step):
        period = lcm(*(next(j for j in range(1,p)
                            if pow(base,step*j,p)==1) for p in ps))
        return [pow(base,start+step*j,m) for j in range(period)]
    groups = [Counter((x+y)%m for x,y in product(powers(3,8,8),powers(5,d,216)))
              for d in (8,80)]
    def profile(counts,n,prim):
        return F(sum(k for z,k in counts.items()
                     if (z-1)%7 and all((n-z)%p for p in prim)),sum(counts.values())) * prod(F(p,p-1) for p in prim)
    def inner(prim):
        modulus = prod(prim)
        return sum(profile(groups[0],n,prim)*profile(groups[1],n,prim)
                   for n in range(modulus))/modulus
    assert [inner(t) for t in ((19,),(31,),(19,31))] == [
        F(1957,4374),F(3007,6750),F(8827343,19683000)]
    # Check the exact finite Euler identity before sending prime cutoff to infinity.
    for excluded in ((),(7,),(7,31)):
        for collision in ((),(7,19),(31,43)):
            inert=(3,7,11,19,23,31,43)
            split=(5,13,17,29,37,41)
            sieve={p for p in inert if p != 3 and p not in excluded}
            nu=lambda p: (2-(p in collision)) if p in sieve else 0
            lhs=prod((1-F(nu(p),p))/(1-F(1,p)) for p in (2,*inert,*split))
            chi=prod(1/(1-F(1,p)) for p in split)*prod(1/(1+F(1,p)) for p in inert)
            rhs=4*chi*prod(1-F(1,p*p) for p in inert if p!=3)
            rhs*=prod(1/(1-F(1,p))**2 for p in excluded)
            rhs*=prod((1-F(nu(p),p))/(1-F(1,p))**2 for p in sieve)
            assert lhs==rhs
    # Alternating arctangent enclosures and Machin's identity.
    def atan_bounds(q):
        low=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(16))
        return low,low+F(1,33*q**33)
    a,b=atan_bounds(5)
    c,d=atan_bounds(239)
    lower,upper=16*a-4*d,16*b-4*c
    zero=F(22689,10**8)
    assert F(5705,10000) < lower/2-1/(1-zero) < upper/2-1/(1-zero) < F(5706,10000)
    print("direct independent CRT inner product",inner((19,31)),"Euler controls",9)
    print("certified saving lies strictly between 0.5705 and 0.5706")

def h91_controls():
    # Straight Laurent convolution in T. Coefficients are scaled by 10**4.
    def mul(a,b):
        out=Counter()
        for i,j in product(a,b):
            out[i+j]+=a[i]*b[j]
        return out
    z={1:1,-1:-1}
    zz=mul(z,z)
    W=mul(zz,zz)
    for k,v in zz.items():
        W[k]+=360*v
    W[0]+=50000
    assert dict(W)=={4:1,2:356,0:49286,-2:356,-4:1}
    # Squareclass obstruction for the product of the two trace discriminants.
    a,b=176**2+11*40**2,180**2+11*40**2
    assert (a,b)==(48576,50000)
    assert all(isqrt(t)**2!=t for t in (a,b,a*b))
    for p in (3,23):
        assert a*b%p==0 and a*b%(p*p)!=0
    # Read only the frozen integer constants and check with matrix multiplication.
    src=ast.parse((ROOT/"sources/1828/verify.py").read_text())
    vals={n.targets[0].id:ast.literal_eval(n.value) for n in src.body
          if isinstance(n,ast.Assign) and len(n.targets)==1
          and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {"E","S","BASE","eps"}}
    def powmat(n,base,d,m):
        def mat(x,y):
            z=tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))
                    for i,j in product(range(2),repeat=2))
            return tuple(v%m for v in z) if m else z
        A=(1,0,0,1)
        u,v=base
        B=(u,d*v,v,u)
        for digit in bin(n)[2:]:
            A=mat(A,A)
            if digit=="1":
                A=mat(A,B)
        return A
    reads=[]
    for p in (5,53,11):
        reads.append(powmat(vals["E"],vals["BASE"],250,p)[2])
        assert powmat(vals["S"],vals["BASE"],250,p)==(1,0,0,1)
    assert reads==[3,40,0] and 2 not in {j*j%11 for j in range(11)}
    U,_,V,_=powmat(52,vals["eps"],497336,None)
    assert (U%530,V%530)==(1,0)
    assert all(powmat(n,vals["eps"],497336,530)[::2]!=(1,0) for n in (26,4))
    Y,Z=625742*U+497336*888*V,625742*V+888*U
    assert Z.bit_length()==6541 and Y*Y-497336*Z*Z==-618268220
    print("independent Pell and trace controls",reads,Z.bit_length(),a,b)

gram_and_constants()
h91_controls()
