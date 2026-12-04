"""Exact native replay for the log-free joint progression lemma."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

R, S = 13, 17
V_BOUND, X, H = 2**30, 2**3840, 2**2560
Z = F(X,3) + F(7,10)
BASE = 216


def crt(residues):
    x,m = 0,1
    for p,a in residues:
        x += m*((a-x)*pow(m,-1,p)%p)
        m *= p
    return x,m


def native_residue(p,first_norm):
    for a,b in product(range(p),repeat=2):
        if (a*a+b*b-(24 if first_norm else -24))%p == 0:
            c,d = (-b,a) if first_norm else (b,-a)
            return (a*pow(4,-1,p)%p,b*pow(6,-1,p)%p,
                    c*pow(4,-1,p)%p,d*pow(6,-1,p)%p)
    raise AssertionError("no local norm-pair solution")


def lift(residue,n):
    a0,b0,c0,d0 = residue
    c = c0 or n
    a = a0
    while gcd(a,c) != 1:
        a += n
    d = pow(a,-1,c)
    b = (a*d-1)//c
    t = (d*(b0-b)-b*(d0-d))%n
    result = a,b+t*a,c,d+t*c
    assert tuple(u%n for u in result) == residue
    a,b,c,d = result
    assert a*d-b*c == 1
    return 4*a,6*b,4*c,6*d


def norm(matrix):
    a,b,c,d = matrix
    assert (a-d)%2 == (b+c)%2 == 0
    return ((a-d)//2)**2 + ((b+c)//2)**2


def move_to_window(seed,n):
    a,b,c,d = seed
    dx,dy = n*c//2,n*d//2
    lead = dx*dx+dy*dy
    linear = dx*(a-d)+dy*(b+c)
    target = (Z+F(H,3)).__ceil__()
    t = (isqrt(linear*linear+4*lead*(target-norm(seed)))-linear)//(2*lead)
    while True:
        result = a+n*t*c,b+n*t*d,c,d
        m = norm(result)
        assert m <= Z+F(2*H,3)
        if m >= target:
            return result
        t += 1


def indices(left,right,left_closed,right_closed,residue,modulus):
    a,b = (left-residue)/modulus,(right-residue)/modulus
    lo = a.__ceil__() if left_closed else a.__floor__()+1
    hi = b.__floor__() if right_closed else b.__ceil__()-1
    return lo,hi


def count_roots(a,b,power):
    return sum((a*t+b)%power == 0 for t in range(power))


ell = 1+V_BOUND.bit_length()
assert 5 <= 2*(ell-1) < 5*13
assert R**8 <= V_BOUND < R**16
assert S**4 <= V_BOUND < S**8
assert V_BOUND**128 == X and H**3 == X**2
assert F(X,3) <= Z <= X
assert (X+H)*(X+H+24) < 9*X*X and F(H,9*X)>F(H,100*X)

for phase,g0 in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    for first,second in ((R,S),(S,R)):
        res0 = native_residue(first,True)
        res1 = native_residue(second,False)
        data = [crt(((BASE,x),(first,y),(second,z)))
                for x,y,z in zip(g0,res0,res1)]
        n = data[0][1]
        seed = lift(tuple(x for x,_ in data),n)
        a,b,c,d = move_to_window(seed,n)
        m = norm((a,b,c,d))
        U,V = first**2,second**2
        assert a*d-b*c == 24 and m%216 == phase and m%U == (m+24)%V == 0
        assert (a-d)%first == (b+c)%first == (a+d)%second == (b-c)%second == 0
        residue,M = crt(((BASE,phase),(U,0),(V,-24)))
        assert m%M == residue
        l1 = BASE*V,residue//U
        l2 = BASE*U,(residue+24)//V
        a1,b1 = l1
        a2,b2 = l2
        assert gcd(a1,b1) == gcd(a2,b2) == 1
        assert a1*b2-a2*b1 == BASE*24
        discr = (a1*b2+a2*b1)**2-4*a1*a2*b1*b2
        assert discr == (BASE*24)**2
        for p in (2,3,5,7,11,R,S,19,29):
            for e in (1,2):
                u = p**e
                assert count_roots(*l1,u) == int(a1%p != 0)
                assert count_roots(*l2,u) == int(a2%p != 0)
            hits = sum((a1*t+b1)*(a2*t+b2)%p == 0 for t in range(p))
            assert hits == (0 if p in (2,3) else 1 if p in (R,S) else 2)

        # Compare the quotient lattice with the original m-lattice on exact
        # real intervals, including a genuine congruence atom at each edge.
        for left,right in ((F(m)-F(3,10),F(m+M)+F(7,10)),
                           (F(m),F(m+M))):
            for lc,rc in product((False,True),repeat=2):
                lo,hi = indices(left,right,lc,rc,residue,M)
                quotient = [residue+M*k for k in range(lo,hi+1)]
                phase_lo,phase_hi = indices(left,right,lc,rc,phase,BASE)
                original = [phase+BASE*j for j in range(phase_lo,phase_hi+1)
                            if (phase+BASE*j)%U == (phase+BASE*j+24)%V == 0]
                assert quotient == original
                for t in range(lo,hi+1):
                    physical = residue+M*t
                    assert (a1*t+b1)*U == physical and (a2*t+b2)*V == physical+24
        # Exact fractional physical ends themselves give this same quotient lattice.
        lo,hi = indices(Z,Z+H,False,True,residue,M)
        assert lo <= (m-residue)//M <= hi
        assert residue+M*(lo-1) <= Z < residue+M*lo
        assert residue+M*hi <= Z+H < residue+M*(hi+1)
        print(f"phase={phase} U={U} V={V} both S=2, resultant={a1*b2-a2*b1}, endpoints exact")

for p in (5,13,17,29,37,41):
    t = F(1,p)
    forced = 1/(1-t)
    generic = (1-2*t)/(1-t)**4
    assert forced <= generic
assert F(1,1)-2*F(29,64) == F(3,32)
assert F(2,3)-F(1,4)-F(3,4)*F(29,64) == F(59,768)
print("Exact CRT, root powers, Euler factor comparison, and theorem margins verified.")

