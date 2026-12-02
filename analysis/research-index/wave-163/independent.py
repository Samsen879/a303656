"""Independent finite controls for Wave 163."""
import ast
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent

# Enumerate Gaussian coordinates, independently of factorization.
sums = {x*x+y*y for x in range(570) for y in range(x,570,1) if x*x+y*y < 325000}
for r,want in ((71,172),(179,167)):
    hit = sum(r+216*j-82 in sums and r+216*j-754 in sums for j in range(1000,1500))
    assert hit == want


def ram(p,k,h):
    return (p**k if h%p**k==0 else 0)-(p**(k-1) if h%p**(k-1)==0 else 0)


def local(p,h):
    return 1+sum(Fraction(ram(p,k,h),p**(2*k)) for k in (1,2))


assert local(7,672)*local(11,672)==Fraction(46080,41503)
for p in (7,11,19,23):
    for v in range(6):
        h=p**v
        exact=1+sum(Fraction(ram(p,k,h),p**(2*k)) for k in range(1,v+2))
        assert exact==(1+Fraction(1,p))*(1-Fraction(1,p**(v+1)))
    for h in range(p*p):
        omega={j for j in range(p*p) if j%p==0 and j!=0}
        joined=omega|{(j+h)%(p*p) for j in omega}
        assert len(joined)==(2*(p-1) if h%p else p-1 if h==0 else p)
print("actual pair counts, independent Ramanujan kernel and all sieve root overlaps")


def literals(pr,names):
    path=ROOT/f"sources/{pr}/verify.py"
    return {nd.targets[0].id:ast.literal_eval(nd.value) for nd in ast.parse(path.read_text()).body
            if isinstance(nd,ast.Assign) and isinstance(nd.targets[0],ast.Name)
            and nd.targets[0].id in names}


def mul_pell(a,b,q=None):
    x,y=a
    z,w=b
    pair=(x*z+10*y*w,x*w+y*z)
    return tuple(v%q for v in pair) if q else pair


def pell(n,q=None):
    out=(1,0)
    for bit in bin(n)[2:]:
        out=mul_pell(out,out,q)
        if bit=="1":
            out=mul_pell(out,(39480499,12484830),q)
    return out


def W(z):
    return 100*z**4+36*z*z+5


frozen=literals(1775,{"R","M","K","T","frozen_rows"})
E=2*(frozen["R"]+frozen["M"]*frozen["K"])
S=2*frozen["M"]*frozen["T"]
z8=pell(8)[1]//5
m=W(z8)
n=(m+1)//5
assert m.bit_length()==827 and 5*n==m+1 and pell(n,m)==(1,0)
assert gcd(S,n)==78 and E%78==30 and E%64==S%64==(8+4*n)%64==0
assert pell(8,m)==pell(8+4*n,m)
C=(4*pell(30*(n//78),m)[0]**2-2)%m

# Evaluate the independent 2x2 Dickson companion matrix over (Z/m)[T]/g.
def add(u,v):
    return tuple((a+b)%m for a,b in zip(u,v))


def mul(u,v):
    a,b=u
    c,d=v
    return (a*c-49284*b*d)%m,(a*d+b*c-356*b*d)%m


def mm(A,B):
    return tuple(add(mul(A[2*i],B[j]),mul(A[2*i+1],B[j+2]))
                 for i in range(2) for j in range(2))


one,zero=(1,0),(0,0)
matrix=(one,zero,zero,one)
companion=((0,1),(-1,0),one,zero)
for bit in bin(n//78)[2:]:
    matrix=mm(matrix,matrix)
    if bit=="1":
        matrix=mm(matrix,companion)
a,b=add(add(matrix[0],matrix[3]),(-C,0))
res=(a*a-356*a*b+49284*b*b)%m
assert gcd(res,m)==1
assert sha256(str(res).encode()).hexdigest()=="50d485993590a07fde59f0a21acd4ed2fcac7837be0a22c1e3e847984c1c22fd"
e=E+205*S
for j,p,c in frozen["frozen_rows"]:
    z=pell(e,p*p)[1]*pow(5,-1,p*p)%(p*p)
    assert ((10*j-4)*z*z+j*j+j-1)%(p*p)==p*c
for p,expected in ((1439,276),(4259,4017)):
    z=pell(e,p*p)[1]*pow(5,-1,p*p)%(p*p)
    value=W(z) if p==1439 else 1000*z**4+360*z*z+73
    assert value%(p*p)==expected*p

# Verify the source LLL output by an independent Euclidean embedding.
source=run_path(str(ROOT/"sources/1775/verify.py"))
basis=source["rows"]
assert 0<max(map(abs,source["ks"]))<=2
d=0
for perm in permutations(range(4)):
    inversions=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
    d+=(-1)**inversions*prod(basis[i][perm[i]] for i in range(4))
assert abs(d)==m
for a,b,c,d in basis:
    A,C=a+b*source["r"],c+d*source["r"]
    x,y=source["x"],source["y"]
    assert (A*x+C*y)%m==(C*x-A*y)%m==0
emb=lambda v: (2*v[0]+v[1],3*v[1],v[1],v[1],2*v[2]+v[3],3*v[3],v[3],v[3])
dot=lambda u,v: sum(a*b for a,b in zip(u,v))
orth,norms=[],[]
for row in basis:
    v=emb(row)
    mu=[Fraction(dot(v,w),N) for w,N in zip(orth,norms)]
    assert all(abs(u)<=Fraction(1,2) for u in mu)
    w=tuple(x-sum(u*d[j] for u,d in zip(mu,orth)) for j,x in enumerate(v))
    N=dot(w,w)
    if norms:
        assert N >= (Fraction(3,4)-mu[-1]**2)*norms[-1]
    orth.append(w)
    norms.append(N)
a,b,c,d=source["v"]
assert (a*a+c*c-3*(b*b+d*d),2*(a*b+c*d)+b*b+d*d)==(-4*z8*z8-2,6*z8*z8+1)
print("independent Dickson companion resultant, 48 rows, e=73, lattice membership and LLL conditions")

# Full 2-adic residue test on both x^2 +/- k q^2 when delta=1.
sq16={x*x%16 for x in range(16)}
assert not any((x*x+28*q*q)%16 in sq16 and (x*x-28*q*q)%16 in sq16
               for x in range(16) for q in range(1,16,2))
# Actual weak root with failure of the extra (2 delta / p) condition.
assert 1**4%3==1 and 2 not in {x*x%3 for x in range(3)}
for p,k,x0,delta in ((7,240,17,1),(23,240,17,1),(3,239,169,2),(5,239,169,2),(7,239,169,2),(17,239,169,2)):
    # Prescribe Y=p^2 and lift X one digit at a time to precision 6.
    assert (x0**4-k*k)%p==0 and 2*delta%p in {x*x%p for x in range(p)}
    x=x0%p
    mod=p
    for _ in range(5):
        x=next(x+mod*j for j in range(p) if ((x+mod*j)**4-k*k-p**4)%(mod*p)==0)
        mod*=p
    a,b=(x*x+k)%mod,(x*x-k)%mod
    values=(a*pow(delta,-1,mod)%mod,b*pow(delta,-1,mod)%mod)
    for v in values:
        j=0
        while v%p==0:
            j+=1
            v//=p
        assert j%2==0 and pow(v,(p-1)//2,p)==1
print("complete mod-16 odd q veto, one local negative gate, six Hensel positive gates")

