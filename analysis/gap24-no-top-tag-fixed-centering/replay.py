"""Exact fixed-prime centering and native progression controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt

r = 13
y = F(r+1,2*r-1)
g0 = 2*y/(r*(r-1))
g1 = -y*(r-2)/(r*(r-1))
g2 = y*(r-2)/r


def representations(n):
    if n <= 0:
        return []
    result = []
    for x in range(-isqrt(n),isqrt(n)+1):
        n1 = n-x*x
        z = isqrt(n1)
        if z*z == n1:
            result.append((x,z))
            if z:
                result.append((x,-z))
    return result


def incidence(M,p):
    a,b,c,d = M
    i = next(i for i in range(p) if (i*i+1)%p == 0)
    return sum((c+s*f*b+i*(s*d-f*a))%p == 0
               for s,f in product((-1,1),repeat=2))


def weight2(n):
    return len(representations(n))//4


def crt(phase,m0,n0):
    return phase+216*((m0-phase)*pow(216,-1,n0)%n0)


def find_control(phase,side,exponent):
    modulus = r**(exponent+1)
    residue = (r**exponent-side*24)%modulus
    start = crt(phase,residue,modulus)
    for index in range(100):
        m = start + index*216*modulus
        if m > 0:
            u,v = representations(m),representations(m+24)
            if u and v:
                return m,u,v
    raise AssertionError("no control")


def arithmetic(m):
    a0,b0 = weight2(m),weight2(m+24)
    out = g0*a0*b0
    for power,coef in ((r,-2*y/(r-1)),(r*r,y)):
        if m%power == 0:
            out += coef*weight2(m//power)*b0
        if (m+24)%power == 0:
            out += coef*a0*weight2((m+24)//power)
    return out


for phase in (73,181):
    for side,e in product((0,1),(0,1,2,3)):
        m,vectors0,vectors1 = find_control(phase,side,e)
        weights,other = [],[]
        counts = [0,0,0]
        for (x,z),(u,v) in product(vectors0,vectors1):
            M = x+u,z+v,z-v,u-x
            a,b,c,d = M
            assert a*d-b*c == 24 and m%216 == phase
            state = incidence(M,r)
            counts[state] += 1
            weights.append((g0,g1,g2)[state])
            other.append(1+F(incidence(M,5),7)+F(incidence(M,17),9))
        assert sum(weights) == 16*arithmetic(m)
        # A genuine product of norms keeps the r choices independent of any
        # function of other local incidence states.
        assert sum(a*b for a,b in zip(weights,other))*len(weights) == sum(weights)*sum(other)
        if e:
            assert counts[0] == 0 and counts[1]*(e+1) == 2*len(weights)
    print(f"phase={phase}: exact signed norm identity, both sides, valuations 0..3")

t = F(1,r)
signed_p_mass = g0*(1-2*t)+g1*4*t+g2*2*t*t/(1-t)
absolute_p_mass = g0*(1-2*t)-g1*4*t+g2*2*t*t/(1-t)
assert signed_p_mass == 0
assert absolute_p_mass == -8*t*g1 > 0
print(f"r={r}: exact local signed mass {signed_p_mass}, absolute mass {absolute_p_mass}")

# Actual q-tag and r-unit progressions through original fractional-start
# windows. q is a split prime of box 2 at v=262144.
q,v = 17,2**18
X,H = v**128,2**1536
Z = F(X,3)+F(7,10)
assert v < q**8 and q**4 <= v
assert H**3 == X**2 and (X+H)*(X+H+24) < 9*X*X
assert F(H,9*X)>F(H,100*X)


def shear(seed,t):
    a,b,c,d = seed
    return a+216*t*c,b+216*t*d,c,d


def norm(M):
    a,b,c,d = M
    return ((a-d)//2)**2+((b+c)//2)**2


for phase,seed in ((73,(-12,-12,-4,-6)),(181,(-12,-24,4,6))):
    assert norm(seed)%216 == phase
    u = next(k for k in range(r) if norm(shear(seed,k))%r == 1)
    j = next(k for k in range(q) if norm(shear(seed,k))%q == 0)
    start = u+r*((j-u)*pow(r,-1,q)%q)
    a,b,c,d = seed
    dx,dy = 108*c,108*d
    a2 = dx*dx+dy*dy
    a1 = dx*(a-d)+dy*(b+c)
    target = (Z+F(H,3)).__ceil__()
    k = (isqrt(a1*a1+4*a2*(target-norm(seed)))-a1)//(2*a2)
    k += (start-k)%(r*q)
    while norm(shear(seed,k)) < target:
        k += r*q
    M = shear(seed,k)
    a,b,c,d = M
    m = norm(M)
    assert a*d-b*c == 24 and m%216 == phase and m%r == 1 and m%q == 0
    assert incidence(M,r) == 0 and incidence(M,q) > 0
    assert Z+F(H,3) <= m <= Z+F(2*H,3)
    M0 = 216*r
    residue = crt(phase,1,r)
    residue += M0*((-residue)*pow(M0,-1,q)%q)
    assert m%(M0*q) == residue
    a1,b1,a2,b2 = M0,residue//q,M0*q,residue+24
    assert gcd(a1,b1) == gcd(a2,b2) == 1
    assert a1*b2-a2*b1 == 24*M0
    for p in (2,3,r):
        assert all((a1*k+b1)*(a2*k+b2)%p for k in range(p))
    low = ((Z-residue)/(M0*q)).__floor__()+1
    high = ((Z+H-residue)/(M0*q)).__floor__()
    assert low <= (m-residue)//(M0*q) <= high
    assert residue+M0*q*(low-1) <= Z < residue+M0*q*low
    assert residue+M0*q*high <= Z+H < residue+M0*q*(high+1)
    print(f"phase={phase}: native r-unit/q-tag branch, fixed resultant {24*M0}, endpoints exact")

