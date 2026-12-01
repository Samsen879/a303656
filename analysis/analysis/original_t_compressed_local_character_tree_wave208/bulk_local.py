from fractions import Fraction
from math import isqrt

def chi(v, p):
    a = pow(v % p, (p-1)//2, p)
    return -1 if a == p-1 else a

def sign_count(p, exceptions, factors, rows, complete_sum=None):
    # Monic distinct irreducibles in ascending coefficient order.
    # Each row asks chi(product of factors in mask) == sign.
    # exceptions contains every F_p root of the supplied factors.
    E = set(exceptions)
    basis = {}
    for mask, sign in rows:
        while mask and mask.bit_length() in basis:
            a, b = basis[mask.bit_length()]
            mask, sign = mask ^ a, sign*b
        if mask:
            basis[mask.bit_length()] = mask, sign
        elif sign == -1:
            return 0, 0

    words = [(0, 1)]
    for mask, sign in basis.values():
        words += [(w ^ mask, s*sign) for w, s in words]

    center, error = 0, 0
    for mask, sign in words:
        used = [f for i, f in enumerate(factors) if mask >> i & 1]
        degree = sum(len(f)-1 for f in used)
        if degree == 0:
            total = p
        elif degree == 1:
            total = 0
        elif degree == 2:
            # Due to the factorization count for y^2 = q(x).
            total = -1
        elif complete_sum is None:
            total = 0
            error += isqrt((degree-1)**2*p)
        else:
            total = complete_sum(p, used)

        correction = 0
        for x in E:
            value = 1
            for f in used:
                v = 0
                for a in reversed(f):
                    v = (v*x+a) % p
                value = value*v % p
            correction += chi(value,p)
        center += sign*(total-correction)

    n = len(words)
    return (max(0, (center-error+n-1)//n),
            min(p-len(E), (center+error)//n))

p = 173
a, b = -79*pow(134,-1,p)%p, -62*pow(31,-1,p)%p
assert (a,b) == (73,171)
assert 158*134*31%p == 143 and chi(143,p) == -1
factors = [[-a,1],[-b,1]]
assert sign_count(p, {a,b}, factors, [(3,-1),(0,1)]) == (86,86)
assert chi((0-a)*(0-b),p) == -1
assert chi((1-a)*(1-b),p) == 1
assert (pow(136,7,p*p), pow(309,7,p*p)) == (20902,4121)
mass = (86+Fraction(1,p+1))/p
assert mass == Fraction(14965,30102)

# A dependent row with the opposite sign rejects the whole bulk.
assert sign_count(p, {a,b}, factors, [(3,-1),(3,1)]) == (0,0)

# Algorithm control only. A three-factor row at a large prime needs
# neither a residue scan nor an exact elliptic point count to prove support.
p = 1_000_000_007
lo, hi = sign_count(p, {0,1,2}, [[0,1],[-1,1],[-2,1]], [(7,1)])
assert 0 < lo <= hi < p-3
assert 2052**2 == 4_210_704
print("native 86; relative mass", mass, "; large-prime interval", (lo,hi))