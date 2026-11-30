from contextlib import redirect_stdout
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from io import StringIO
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import json

def source(pr, filename="verify.py"):
    with redirect_stdout(StringIO()):
        return run_path(str(Path("sources") / f"pr-{pr}" / filename))

def divisors(n):
    small = [k for k in range(1, isqrt(n)+1) if n % k == 0]
    return sorted(set(small) | {n//k for k in small})

@lru_cache(None)
def local_roots(d, p, steps):
    roots, modulus = [0], 1
    for _ in range(steps):
        extended = [r + modulus*j for r in roots for j in range(p)]
        modulus *= p
        roots = [r for r in extended if (r*r-d) % modulus == 0]
    return roots

def roots(d, h):
    moduli, choices = [], []
    for p in divisors(h)[1:]:
        if any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        steps, left = 0, h
        while left % p == 0:
            steps += 2
            left //= p
        moduli.append(p**steps)
        choices.append(local_roots(d, p, steps))
    m = h*h
    coeffs = [m//q * pow(m//q, -1, q) for q in moduli]
    assert prod(moduli) == m
    return [sum(c*r for c, r in zip(coeffs, rs)) % m for rs in product(*choices)]

def add(a, b, n):
    return a[0]+n*b[0], a[1]+n*b[1]

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def reduce_lattice(transform, m, r):
    a, b = (m, 0), (r, 1)
    while True:
        u, v = transform(a), transform(b)
        if dot(u, u) > dot(v, v):
            a, b = b, a
            continue
        k = round(Fraction(dot(u, v), dot(u, u)))
        if k == 0:
            assert abs(a[0]*b[1]-a[1]*b[0]) == m
            return a, b, u, v
        b = add(b, a, -k)

def lattice(d, delta, cap):
    counts = [0, 0, 0]
    out = set()
    for g in divisors(delta):
        h, lim = delta//g, cap//g
        m = h*h
        width = 0
        while h*(1 << width) <= 2*lim+h:
            width += 1
        # Use extra precision and exact ellipsoid slices, carrying original coordinates.
        scale = 1 << (2*width+18)
        approx = isqrt(d*scale*scale)
        radius = (3*h*scale*(1 << width))**2
        for r in roots(d, h):
            counts[0] += 1
            assert (r*r-d) % m == 0
            for j in range(-width, width):
                counts[1] += 1
                def f(pair):
                    x, y = pair
                    return ((scale*x+approx*y) << (width-j),
                            (scale*x-approx*y) << (width+j))
                a,b,u,v = reduce_lattice(f, m, r)
                uu,uv,vv = dot(u,u),dot(u,v),dot(v,v)
                det = uu*vv-uv*uv
                assert uu*4 >= radius*4//9
                bound = isqrt(radius*uu//det)
                for l in range(-bound,bound+1):
                    radius_k = isqrt(radius*uu-l*l*det)
                    lo = -((radius_k+l*uv)//uu)
                    hi = (radius_k-l*uv)//uu
                    for k in range(lo,hi+1):
                        counts[2] += 1
                        x,y = add((l*b[0],l*b[1]),a,k)
                        if y>0 and abs(x)<=lim and x*x-d*y*y == -m and gcd(x,y)==1:
                            out.add((g*x,g*y))
    return sorted(out), counts

def pell_matrix(a, n, d, modulus):
    # Multiply matrices by reading bits from most significant to least.
    p, r = a
    matrix = p, d*r, r, p
    result = 1, 0, 0, 1
    def times(a,b):
        return tuple(sum(a[i+t]*b[j+2*t] for t in (0,1)) % modulus
                     for i in (0,2) for j in (0,1))
    for bit in bin(n)[2:]:
        result = times(result, result)
        if bit == "1":
            result = times(result, matrix)
    return result

def verify_seeds():
    old = source(1424)
    new = source(1429)
    d, delta, xmax = 661, 11244, 32219169671891525708815
    a, b = (1,450),(25,6)
    A,B,C = dot(a,a),dot(b,b),dot(a,b)
    assert (A,B,C,abs(a[0]*b[1]-a[1]*b[0])) == (202501,d,2725,delta)
    assert isqrt(A)**2 != A and isqrt(B)**2 != B and A % 5 == 1
    rows, counts = lattice(d,delta,xmax)
    assert rows == new["rows"] and len(rows) == 10 and counts[:2] == [9,1134]
    # Counterfactual CF work is a count, not a replay.
    from itertools import pairwise, takewhile
    ymax = isqrt((xmax*xmax+delta*delta)//d)
    blocks = sum(q<qq for (_,q),(_,qq) in takewhile(
        lambda pair: pair[0][1]<=ymax, pairwise(old["cf"](d))))
    assert blocks*(2*(isqrt(delta**4//d)+1)+1) == 432736700
    edge_delta = 1077
    edge_xmax = old["old_bound"](d,edge_delta)
    cf_rows, cf_blocks, cf_tests = old["compressed"](d,edge_delta,edge_xmax)
    assert cf_rows == lattice(d,edge_delta,edge_xmax)[0]
    assert set(divisors(delta)) == {1,2,3,4,6,12,937,1874,2811,3748,5622,11244}
    for d0,h,cap in [(5,12,31),(5,8,540),(13,6,300),(17,1,100),(13,13,500)]:
        expected = [(x,y) for x in range(-cap,cap+1)
                    if (y:=isqrt((x*x+h*h)//d0)) and x*x-d0*y*y == -h*h]
        assert lattice(d0,h,cap)[0] == expected
    unit = old["unit"](d)
    assert unit == new["eps"] and xmax == old["old_bound"](d,delta)
    J = 78013467072450
    assert J > 22 and d*5**3 > 2*C+delta
    cap = 1+(3*J+(3*d).bit_length())//(unit[0].bit_length()-1)
    assert cap == 1902767489573
    P = next(k for k in range(1,26) if pell_matrix(unit,k,d,5) == (1,0,0,1))
    state = [(seed,n) for seed in rows for n in range(P)]
    for j in range(1,23):
        q = 5**j
        assert pell_matrix(unit,P,d,q) == (1,0,0,1)
        def read(seed,n):
            u,v,*_ = pell_matrix(unit,n,d,q)
            return (u*seed[0]+v*seed[1]) % q
        state = [(seed,n) for seed,n in state if n <= cap and read(seed,n) == C % q]
        if j == 21:
            assert state == [((-2130254537721640,82857298498676),1340049190967)]
        if j == 22:
            assert state == []
            assert read((-2130254537721640,82857298498676),1340049190967) == C+2*5**21
        state = [(seed,n+k*P) for seed,n in state for k in range(5)]
        P *= 5
    print("1429 independent ellipse grids boxes checks", *counts)
    print("1429 seed SHA256", sha256(json.dumps(rows,separators=(",",":")).encode()).hexdigest())
    print("1424 CF cross-check at delta=1077", len(cf_rows),cf_blocks,cf_tests)
    print("1429 native layered modulus through 5^22: empty")

def verify_trace():
    previous = source(213,"verify_nine.py")
    current = source(1433)
    R,M = previous["R"],previous["M"]
    assert (R,M) == (current["R"],current["M"])
    beta = 39480499,2496966
    period = 75688829
    assert period == 41*103*17923
    def coord(n,m):
        matrix = pell_matrix(beta,n,250,m)
        return matrix[0],matrix[2]
    assert coord(2*R,4)[1] == 0 and coord(2*M,4) == (1,0)
    for j,p,c in [(1,83,57),(2,17923,14280),(3,11,1),(4,19,1)]:
        assert p % 4 == 3 and divisors(p) == [1,p] and 0 < c < p
        q = p*p
        assert coord(4*M*period,q) == (1,0)
        real,_ = coord(4*(R+18*M),q)
        z2 = (real-1)*pow(500,-1,q) % q
        assert ((10*j-4)*z2+j*j+j-1) % q == p*c
    residues = {}
    for q in (25,23,31):
        assert coord(2*M,q) == (1,0)
        _,z = coord(2*R,q)
        residues[q] = (92*z*z+58) % q
    assert [d for d in range(1,40,2)
            if all((s-d*d)%q in {x*x%q for x in range(q)}
                   for q,s in residues.items())] == [39]
    assert [min(x for x in range(q) if (x*x+39**2-s)%q == 0)
            for q,s in residues.items()] == [0,3,5]
    q = 4259**2
    assert coord(2*M,q) == (1,0)
    _,z = coord(2*R,q)
    assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
    assert 92*80**2+58 > 761**2
    assert 80**2-10*80-27 > 0
    assert (3*81-200)*80**4 > 72*80**2+10
    assert 9*80**2>82 and 10*80 > 41*11
    parity = {(u%2,v%2,c%2) for u,v,c in product(range(8),repeat=3)
              if (u+v)%2 and (u*u-v*v-c*c)%8 == 5}
    assert parity == {(1,0,0)}
    print("1433 reconstructed #213 R,M; joint class 18 mod",period)
    print("1433 parity, four inert gates, e73 and least local odd d=39")

verify_seeds()
verify_trace()
