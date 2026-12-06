from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-log-scale-transfer-audit" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native = run_path(str(fixture))
X, H = native["X"], native["H"]


def det(Q, u, p, v):
    return Q*v-u*p


def primitive_origins(row, radius_sq):
    Q,u,z,w = row
    A = Q*Q+u*u
    assert z%2 == w%2 == 0 and det(Q,u,z//2,w//2) == 3
    c0 = Q*(z//2) + u*(w//2)
    span_sq = A*radius_sq-9
    if span_sq < 0:
        return []
    span = isqrt(span_sq.__floor__())
    lo, hi = -((span-c0)//A), (span+c0)//A
    return [
        n for n in range(lo,hi+1)
        if gcd(z//2-n*Q, w//2-n*u) == 1
    ]


def radius_sq_at(row, n):
    Q,u,z,w = row
    p,v = z//2-n*Q, w//2-n*u
    A = Q*Q+u*u
    c = Q*p+u*v
    assert det(Q,u,p,v) == 3 and A*(p*p+v*v) == c*c+9
    assert gcd(p,v) in (1,3)
    return p*p+v*v, gcd(p,v)


def least_origin(row):
    Q,u,z,w = row
    A = Q*Q+u*u
    c0 = Q*(z//2)+u*(w//2)
    n = (2*c0+A)//(2*A)
    radius_sq, factor = radius_sq_at(row,n)
    if factor == 1:
        return n, radius_sq
    assert c0 != n*A
    step = 1 if c0 > n*A else -1
    primitive_sq, gcd_step = radius_sq_at(row,n+step)
    other_sq, gcd_other = radius_sq_at(row,n-step)
    assert gcd_step == gcd_other == 1 and primitive_sq < other_sq
    return n+step, primitive_sq


def atom_check(row, q, phase, weight):
    Q,u,z,w = row
    A = Q*Q+u*u
    m = native["first_norm"](row)
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,0)
    assert gcd(Q,u)==1 and X//10**6 < A < X//1000
    assert det(Q,u,z,w)==6 and (Q+w)**2+(u-z)**2 == m+24
    assert m*(m+24)%q == 0 and weight > 0
    a0 = A+F(36,A)-12
    disk_count = native["disk_count"]
    starts = [m-H-F(1,7),m-H,m-F(1,7),m]
    assert all(X//3 < start < X and a0+H < start for start in starts)
    assert [disk_count(row,0,start+H)-disk_count(row,0,start) for start in starts] == [0,1,1,0]


def large_origin_hit(phase, q, target):
    # det((17939,1736),(31,3))=1, so the nearest unrestricted origin is 3*(31,3).
    j = {73:98,181:160}[phase]
    def row(t):
        Q, u = 17939+1080*31*t, 1736+1080*3*t
        return Q,u,186+j*Q,18+j*u
    norm = native["first_norm"]
    root = next(t for t in range(q) if norm(row(t))*(norm(row(t))+24)%q == 0)
    index = native["previous_index"](lambda t: norm(row(root+q*t)),target)
    native_row = row(root+q*index)
    assert 0 <= target-norm(native_row) < H//1000
    weight = native["optional_weight"](*native_row[:2],q)
    return native_row,weight,j


def multiplicity_controls(row):
    Q,u,z,w = row
    A = Q*Q+u*u
    n, minimum = least_origin(row)
    assert primitive_origins(row,F(minimum)-F(1,7)) == []
    assert primitive_origins(row,F(minimum)) == [n]
    assert (z-2*n*Q)**2 <= 4*minimum

    shift = 540
    translated = Q,u,z+2*shift*Q,w+2*shift*u
    m = native["first_norm"]
    assert m(translated)%1080 == m(row)%1080
    assert least_origin(translated) == (n+shift,minimum)
    for radius_sq in (F(0),F(minimum),F(A,3),F(2*A),F(9*A)):
        actual = primitive_origins(row,radius_sq)
        expected = [j for j in range(n-8,n+9)
                    if radius_sq_at(row,j)[0] <= radius_sq
                    and radius_sq_at(row,j)[1] == 1]
        assert actual == expected
        assert primitive_origins(translated,radius_sq) == [j+shift for j in actual]
    return n, minimum


def annulus_controls():
    primes = (5,13)
    def exceptional(Q,u):
        A = Q*Q+u*u
        return A*(A-6)*(A+6)

    roots = {p: sum(exceptional(a,b)%p==0 for a in range(p) for b in range(p))
             for p in primes}
    assert all(roots[p] <= 6*p for p in primes)
    d = prod(primes)
    assert sum(exceptional(a,b)%d==0 for a in range(d) for b in range(d)) == prod(roots.values())

    values = [exceptional(a,b) for a in range(20) for b in range(20)
              if 35 < a*a+b*b <= 84]
    for k in (1,2,3):
        c = {p:F(p,p-2)**k-1 for p in primes}
        direct = sum(prod((1+c[p]) for p in primes if value%p==0) for value in values)
        expanded = sum(prod(c[p] for p in primes if g%p==0)
                       *sum(value%g==0 for value in values) for g in (1,5,13,65))
        assert direct == expanded > len(values)


def main():
    for phase,q in ((73,41),(181,73)):
        small,m,weight = native["choose"](phase,0,q,X//2)
        assert native["first_norm"](small) == m
        atom_check(small,q,phase,weight)
        _,minimum = multiplicity_controls(small)
        assert minimum == 2

        large,weight,j = large_origin_hit(phase,q,X//2)
        atom_check(large,q,phase,weight)
        n,minimum = multiplicity_controls(large)
        Q,u,z,w = large
        A = Q*Q+u*u
        unrestricted, factor = radius_sq_at(large,j//2)
        assert unrestricted == 9*(31**2+3**2) and factor == 3
        assert F(A,4) < minimum < A+F(9,A)
        assert n != j//2 and primitive_origins(large,F(unrestricted)) == []
        # The affine strip encloses the unrestricted origin, even at this
        # exact cap, but the primitive-radius predicate correctly excludes it.
        assert abs(z-j*Q) == 186
        assert (z-j*Q)**2 < 4*unrestricted

    annulus_controls()
    print("both original phases: exact native weights, mate norms and physical endpoint atoms")
    print("origin multiplicity: one forbidden residue, exact radius atoms, macroscopic primitive repair")
    print("positive annulus envelope: exact squarefree expansion and CRT residue census")
    print("PASS")


if __name__ == "__main__":
    main()
