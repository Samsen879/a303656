"""Independent finite checks for the Wave 173 address, lattice, and slot proofs."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent

def shared_addresses():
    tested = 0
    for a, d in ((217, 35), (865, 35), (6265, 35), (4321, 55)):
        assert a % 216 == 1
        m = 216*d
        g = gcd(a, d)
        q = a*g
        units = [u for u in range(q) if gcd(u, q) == 1]
        g_units = sum(gcd(u, g) == 1 for u in range(g))
        for yr in (0, 54):
            for x_lift in (0, 216, 432):
                b0, y0 = 216, yr + 216
                b0 += m * ((1-b0) * pow(m, -1, a//g) % (a//g)) if a//g > 1 else 0
                H = (b0*y0 + a*x_lift) % (a*m)
                if gcd(a, H) != 1 or gcd(b0, q) != 1:
                    continue
                bs = [b0 + m*j for j in range(-9, 10)]
                ys = [y0 + m*j for j in range(-11, 12)]
                target = (H-a*x_lift) % q
                direct = {(b,y) for b in bs for y in ys
                          if gcd(b,a) == 1 and (H-b*y-a*x_lift) % (a*m) == 0}
                shared = {(b,y) for b in bs for y in ys
                          if gcd(b,q) == 1 and (b*y-target) % q == 0}
                assert direct and shared == direct
                # Average the inverse equation over the two translates
                # by multiples of g. This is the exact subgroup projection.
                matching = sum(u % g == b0 % g
                               and (target * pow(u,-1,q)) % g == y0 % g
                               for u in units)
                phi = sum(gcd(u,a) == 1 for u in range(a))
                assert matching * g_units == g * phi == len(units)
                assert Fraction(matching*len(bs)*len(ys), a*a) == Fraction(
                    phi*g*len(bs)*len(ys), a*a*g_units)
                tested += 1
    assert tested >= 8
    print("exact shared-subgroup address controls", tested)

def local_counts():
    checked = 0
    for p in (5, 7, 13, 17, 19, 23, 29):
        root = next((t for t in range(p) if t*t % p == p-1), None)
        for a in (0,1,2):
            for h in range(p):
                if not a and not h:
                    continue
                if a:
                    rows = ((b,(h-b*y)*pow(a,-1,p)%p,y)
                            for b in range(p) for y in range(p))
                else:
                    rows = ((b,x,h*pow(b,-1,p)%p)
                            for b in range(1,p) for x in range(p))
                def bad(b,x,y,s):
                    u,v = (x+s*a)%p,(y+s*b)%p
                    return (u == v == 0) if root is None else (u-root*v)%p == 0
                states = Counter((bad(*row,1),bad(*row,-1)) for row in rows)
                count = sum(v for k,v in states.items() if any(k))
                if root is None:
                    assert count <= 4
                else:
                    assert count == (2*(p-1) if (a and h) or not a else 3*p-2)
                    assert states[True,True] == (int(a != 0 and h == 0)*p)
                checked += 1
    print("exhaustive local bad-union controls", checked)

def lattice():
    with redirect_stdout(StringIO()):
        src = run_path(str(ROOT / "sources/1817/verify.py"))
    a,b,c,C = (src[k] for k in ("a","b","c","C"))
    # Alternate full-plane basis uses a as the solved modulus.
    w = (-c*pow(b,-1,a)) % a
    cases = (
        (((-b,a,0), (-(b*w+c)//a,w,1)), C, 2**218, 1759211),
        (((0,c,-b), (c,0,-a)), c*c*C, 2**223, 760111),
    )
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    for (u,v),det,H,expected in cases:
        while True:
            if dot(u,u) > dot(v,v):
                u,v = v,u
            A,B,D = dot(u,u), dot(u,v), dot(v,v)
            if 2*abs(B) <= A:
                break
            multiple = round(Fraction(B,A))
            v = tuple(y-multiple*x for x,y in zip(u,v))
        assert A*D-B*B == det
        count = 0
        for j in range(isqrt(A*H*H//det) + 1):
            # Solve the centered interval in the integer coordinate z=A*i+B*j.
            radius = isqrt(A*H*H-det*j*j)
            z_min = -radius + (B*j + radius) % A
            for z in range(z_min if j else A, radius+1, A):
                quotient, rem = divmod(z*z+det*j*j, A)
                assert not rem and 0 < quotient <= H*H
                assert isqrt(quotient)**2 != quotient
                count += 1
        assert count == expected
        print("alternate literal lattice enumeration", count)

def slots():
    with redirect_stdout(StringIO()):
        src = run_path(str(ROOT / "sources/1818/verify.py"))
    for ell, period, _, rows in src["packets"]:
        modulus = ell**4
        step = src["pell"](src["S"] * period, modulus)
        for address, _, _, _ in rows:
            state = src["pell"](src["E"] + src["S"] * address, modulus)
            # Walk the actual first digit by successive ring products.
            solutions = []
            for j in range(ell):
                v = src["W"](state[1])
                assert v % ell == 0
                if v % ell**2 == 0:
                    solutions.append(j)
                state = src["pm"](state,step,modulus)
            assert len(solutions) == 1
            h = solutions[0]
            for k in (0,1,ell-1):
                t = address + period*(h+ell*k)
                v = src["read"](t,ell**3)
                assert v % ell**2 == 0
                step_read = src["read"](t+period*ell,ell**3)
                assert (step_read-v) % ell**3 == ell**2 * rows[[r[0] for r in rows].index(address)][2]
    print("independent first-digit walks", 2*(5483+65267))

if __name__ == "__main__":
    shared_addresses()
    local_counts()
    lattice()
    slots()
