"""Exact independent checks for the local Fourier, norm, and saturated split identities."""
import ast
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

root = Path(__file__).resolve().parent


def local_polynomial(p,k,a):
    """Coefficients of U^j, with U=p^(-s), by integer unit sums."""
    c = defaultdict(Fraction)
    c[k+k%2] = Fraction(1)
    for j in range(0,k,2):
        h = k-j
        # Sum over all residues minus the multiples of p.
        units_sum = (p**h if a%p**h == 0 else 0) - (p**(h-1) if a%p**(h-1)==0 else 0)
        weighted = Fraction(units_sum,p**(h-1)*(p-1))
        c[j] += weighted
        c[j+2] -= weighted
    return {j:v for j,v in c.items() if v}


trials = 0
for p in (7,11,19,23,31):
    for k in range(1,13):
        expected = {k:Fraction(1)} if k%2==0 else {
            k-1:Fraction(-1,p-1),k+1:Fraction(p,p-1)}
        for a in (1,p-1,p+1,p**k-1):
            coeff = local_polynomial(p,k,a)
            assert coeff == expected
            assert sum(v/p**j for j,v in coeff.items())==Fraction((-1)**k,p**k)
            trials += 1

# Fixed slice weight from the actual CRT support and explicit main factors.
weights = []
for d in range(18):
    for r in (71,179):
        v = r-81-5**d
        assert v%8 in (1,5)
        if v%27==0:
            local = Fraction(1,81)
        elif v%3!=0:
            local = Fraction(8,9*18)
        elif v%9==0:
            local = Fraction(8,9*9*2)
        else:
            local = 0
        weights.append(54*local)
assert weights[::2] == weights[1::2] and sum(weights[::2])==30
print("symbolic primitive Ramanujan controls",trials,"fixed 216-density sum",sum(weights[::2]))

# Quadratic arithmetic via symmetric-pair formula, using sqrt(-11)
# coordinates; omega and integral omega-lattice checks remain exact.
def times(x,y,D):
    return x[0]*y[0]+D*x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def omega(a,b):
    return Fraction(2*a+b,2),Fraction(b,2)


def square(z):
    return times(z,z,-11)


def norm(z):
    return z[0]**2+11*z[1]**2


def beta(z):
    return omega(-4*z*z-2,6*z*z+1)


def target(z):
    return 100*z**4+36*z*z+5


assert norm(omega(2,-1))==5
assert plus(square(omega(1,1)),square(omega(2,-1)))==(-1,0)
for z in range(0,26,2):
    assert times(beta(z),square((Fraction(3,2),Fraction(-1,2))),-11)==(50*z*z+9,2)
    assert norm(beta(z))==target(z)

z=1188
u,v=omega(261,-40),omega(-1676,-1685)
assert plus(square(u),square(v)) == beta(z)
real = norm(u)-norm(v)
imag = 2*(u[0]*v[0]+11*u[1]*v[1])
assert (real,imag)==(-14088230,-843217)
assert real**2+imag**2==target(z)
B=40**2+1685**2
assert B>=2*z*z+5 and (11*B-2*z*z-3)**2 <= 400*target(z)

frozen={}
tree=ast.parse((root/"sources/1767/verify_frozen.py").read_text())
for node in tree.body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
        name=node.targets[0].id
        if name in {"R","M","K","T"}:
            frozen[name]=ast.literal_eval(node.value)
a=2*(frozen["R"]+frozen["M"]*(frozen["K"]+712015*frozen["T"]))
p=1439
q=p*p
out=(1,0)
for bit in bin(a)[2:]:
    out=times(out,out,10)
    if bit=="1":
        out=times(out,(39480499,12484830),10)
    out=tuple(x%q for x in out)
z=out[1]*pow(5,-1,q)%q
roots=[]
for r in range(p):
    f=r*r-r+3
    if f%p==0:
        roots.append((r-p*(f//p)*pow(2*r-1,-1,p))%q)
assert [(r,(-4*z*z-2+(6*z*z+1)*r)%q) for r in sorted(roots)]==[
    (737079,308*p),(1333643,294524)]
assert z==1183763 and target(z)%q==271*p
print("relative norm Gaussian coordinates",real,imag,"and actual oriented valuation one")


def jacobi(a,m):
    a %= m
    if a<=1:
        return (1 if a or m==1 else 0)
    if a%2==0:
        return (-1)**((m*m-1)//8)*jacobi(a//2,m)
    return (-1)**((a-1)*(m-1)//4)*jacobi(m,a)


# Literal gate comes from an 832-bit companion. Check it without
# trusting either a stored Cornacchia readout or a primality routine.
C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C%4==1
c=2370
N=C-c*c
for b0 in range(2,20):
    r=pow(b0,(N-1)//4,N)
    if pow(r,2,N)==N-1:
        break
else:
    raise AssertionError("no square root of -1 in control bases")
u,v=N,min(r,N-r)
while v*v>N:
    u,v=v,u%v
b=isqrt(N-v*v)
assert v*v+b*b==N and gcd(2*b*c*(b*b-c*c),C)==1 and jacobi(b*c,C)==-1

# Check the whole p^3 saturation, and every residue modulo 2921.
b,c=1,54
m=23*127
certificates=[w for w in range(m) if pow(w,4,m)==(b*c)**2%m]
assert len(certificates)==4 and 2126 in certificates
signed_splits={gcd(w*w-b*c,m) for w in certificates}
assert signed_splits=={23}
Q=23**3*127
w=next(2126+j*m for j in range(23**2) if pow(2126+j*m,4,Q)==(b*c)**2%Q)
assert jacobi(b*c,Q)==-1 and gcd(w*w-b*c,Q)==23**3
assert all((w**4-340**2)%29 for w in range(29))
print("literal Jacobi gate; four roots modulo 2921; saturated prime-cube control",23**3,127)

