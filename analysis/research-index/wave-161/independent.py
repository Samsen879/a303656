"""Independent exact controls, using Ramanujan sums and integral matrix powers."""
import ast
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def order(a, m):
    r = a % m
    j = 1
    while r != 1:
        r = r*a % m
        j += 1
    return j


def energy(primes):
    m = prod(primes)
    i_period, d_period = order(9,m), lcm(18,order(5,m))
    rows = Counter()
    for d in range(d_period):
        u = (17-pow(5,d,27)) % 27
        weight = (1 if not u else 4) if u % 3 != 0 or u % 9 == 0 else 0
        for i in range(i_period):
            if weight:
                rows[(pow(9,i,m)+pow(5,d,m))%m] += weight
    total = sum(rows.values())
    kernel = [prod(p-1 if x%p == 0 else -1 for p in primes) for x in range(m)]
    numerator = sum(a*b*kernel[(x-y)%m] for x,a in rows.items() for y,b in rows.items())
    answer = Fraction(numerator,m*m*total*total)
    assert 0 < answer <= Fraction(1,m*i_period)
    return (i_period,d_period,total,answer)


assert energy((7,11,19))[-1] == Fraction(99844,1625342709375)
assert energy((7,19,31)) == (45,18,2025,Fraction(5313038,23235684451875))
print("Ramanujan controls", energy((7,11,19)), energy((7,19,31)))

# Recover original norm blocks from their unscaled Gaussian numerators.
t, c = 3**34884, 3**11305
n1, r1 = divmod((13*(t+1))**2+(4*(t-1))**2,104**2+26**2)
n2, r2 = divmod((13*(t-1))**2+(4*(t+1))**2,32**2+8**2)
assert r1 == r2 == 0 and gcd(n1,n2) == 1
n = n1*n2
factors = (353,1093,3557,2956614893)
p = prod(factors)
for f in factors:
    assert all(f%d for d in range(2,isqrt(f)+1))
    assert n%f == 0 and n%(f*f) != 0
assert gcd(n1,p)==2956614893 and gcd(n2,p)==353*1093*3557
x = 185*(t*t-1)//208
assert 208*x == 185*(t*t-1) and x*x+t*t == 289*n and gcd(x,t)==1
b = c*t
r = ((b*b+c*c)//306)**2+((b*b-c*c)//208)**2
v = isqrt(2*b**4+25)
j = isqrt(v*v-185**2*r)
low,high = (v-j+185**2-1)//185**2, (v+j)//185**2
normal = lambda d: 185**2*d*d-2*v*d+r
assert normal(low)<=0<normal(low-1) and normal(high)<=0<normal(high+1)
assert (t*c)**2*n < 256*x*x*low and c*c*p*p*high < 4096*n
assert 100000**2*2*t*t*n < 100**2*x*x*low
assert 1000**2*x*x > 999**2*(x*x+t*t)
allocations = [prod(s) for k in range(5) for s in combinations(factors,k)]
head_fibers = {}
for u in allocations:
    # Invert the placement in each of the two literal head classes.
    for allowed in (37,49):
        head_fibers.setdefault(allowed*pow(u,-1,96)%96,[]).append(u)
ratios = [Fraction(b,a) for us in head_fibers.values() for a,b in combinations(sorted(us),2)]
assert min(ratios)==Fraction(385829,3557) > Fraction(high,low)
print("Xi exact height endpoints; .001 directional error; head fibers", len(head_fibers), "minimum", min(ratios))

# Read only frozen literal inputs. Modular arithmetic below uses matrices,
# in the sqrt(10) basis rather than the shared sqrt(250) code.
src = ast.parse((ROOT/"sources/1763/verify_frozen.py").read_text())
frozen = {}
for node in src.body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
        name = node.targets[0].id
        if name in {"R","M","K","T","rows"}:
            frozen[name] = ast.literal_eval(node.value)
E,S = 2*(frozen["R"]+frozen["M"]*frozen["K"]),2*frozen["M"]*frozen["T"]
assert gcd(E,S)==600836544 and E%9==E%11==0


def matrix_power(base, exponent, q):
    def mat(left,right):
        return tuple(sum(left[2*i+k]*right[2*k+j] for k in range(2)) % q
                     for i in range(2) for j in range(2))
    out = (1,0,0,1)
    for bit in bin(exponent)[2:]:
        out = mat(out,out)
        if bit == "1":
            out = mat(out,base)
    return out


def pell(a,q):
    y,_,z10,_ = matrix_power((39480499,124848300,12484830,39480499),a,q)
    return y, z10*pow(5,-1,q)%q


def g(t):
    return t*t+356*t+49284


def W(z):
    return 100*z**4+36*z*z+5


def packet(m,r,q):
    # Companion-matrix trace gives Y^a+Y^-a.
    def dickson(a):
        A,_,_,D = matrix_power((r, -1, 1, 0),a,q)
        return (A+D)%q
    return (dickson((m+1)//2)-dickson((m-1)//2))*pow(r-2,-1,q)%q


B = S//gcd(E,S)
for prime,d,n,expected in [(587,293,293,(195,583,407)),(823,103,824,(793,388,283))]:
    legendre = pow(10,(prime-1)//2,prime)
    bound = prime-(1 if legendre==1 else -1)
    actual_order = next(k for k in range(1,bound+1) if pell(k,prime)==(1,0))
    assert actual_order==n and bound%n==0
    n0 = n
    while gcd(n0,B)>1:
        n0 //= gcd(n0,B)
    e = next(k for k in range(n) if k%n0==0 and (k-E)%(n//n0)==0)
    z = pell(e,prime)[1]
    good = [r for r in range(prime) if g(r)%prime==0 and packet(d,r,prime)==0
            and pow((r*r-4)%prime,(prime-1)//2,prime)==legendre]
    assert n//gcd(n,e)==d and len(good)==1
    assert (good[0],(2+1000*z*z)%prime,W(z)%prime)==expected
    print("Reduced trace mismatch",prime,e,expected)

prime,m,t0=1439,719,712015
q=prime*prime
a=E+S*t0
z=pell(a,q)[1]
tr=(2+1000*z*z)%q
assert (z,tr,tr%prime,W(z)%q)==(1183763,1789561,884,271*prime)
assert prime%4==3 and pow(10,(prime-1)//2,prime)==1
assert pell(m,prime)==(1,0) and pell(1,prime)!=(1,0)
assert pell(m*a,q)==(1,0) and pell(a,q)!=(1,0)
roots=[r-prime*(g(r)//prime)*pow(2*r+356,-1,prime) for r in range(prime) if g(r)%prime==0]
roots=sorted(x%q for x in roots)
assert [(r,packet(m,r,q)//prime) for r in roots]==[(985914,592),(1084451,868)]
assert all(packet(m,r,q)%prime==0 and pow((r*r-4)%prime,(prime-1)//2,prime)==1
           for r in roots) and packet(m,tr,q)==0
for i,prime,unit in frozen["rows"]:
    z=pell(a,prime*prime)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(prime*prime)==prime*unit
z=pell(a,4259**2)[1]
assert (1000*z**4+360*z*z+73)%4259**2==4259*4017
print("Frozen phase 712015: aggregate valuation 2, actual 1; 48 native rows and e=73")

