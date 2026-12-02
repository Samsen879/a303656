"""Independent exact controls for the Wave 174 arguments."""
from collections import Counter
from itertools import product
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO

ROOT = Path(__file__).resolve().parent

def load(pr):
    with redirect_stdout(StringIO()):
        return run_path(str(ROOT / f"sources/{pr}/verify.py"))

def color_controls():
    cases = 0
    for p in (5, 13, 17, 29):
        i = next(t for t in range(p) if t*t % p == p-1)
        for a in (0, 1, 2):
            for h in range(p):
                if a == h == 0:
                    continue
                if a:
                    points = [(b, (h-b*y)*pow(a,-1,p)%p, y)
                              for b in range(p) for y in range(p)]
                else:
                    points = [(b, x, h*pow(b,-1,p)%p)
                              for b in range(1,p) for x in range(p)]
                for l, r in product((i,-i), repeat=2):
                    count = sum((x+a-l*(y+b)) % p == 0 or (x-a-r*(y-b)) % p == 0
                                for b,x,y in points)
                    expected = (2*(p-1) if h else 3*p-2) if a else 2*(p-1)
                    assert count == expected
                    cases += 1
    print("all four split orientations", cases)

def repeat_controls():
    s = load(1823)
    assert not set(s["S"]) & set(s["T"])
    pairs = list(product(range(6),range(6)))
    for r in (71,179):
        ns = range(s["lo"]+1+(r-s["lo"]-1)%216,s["hi"]+1,216)
        full, low = Counter(), Counter()
        for n in ns:
            u,v = ([s["kappa_omega"](n-a) for a in s[family]] for family in ("S","T"))
            edges = [(i,j) for i,j in pairs if u[i] is not None and v[j] is not None]
            small = [(i,j) for i,j in edges if 2 <= u[i]+v[j] <= 5]
            for edge_set, totals in ((edges,full),(small,low)):
                for (i,j),(k,l) in product(edge_set,repeat=2):
                    totals[2+(i!=k)+(j!=l)] += 1
            U,V = sum(x is not None for x in u), sum(x is not None for x in v)
            assert len(edges) == U*V
        expected = {71:(10475,7883),179:(9662,7410)}
        assert (sum(full.values()),sum(low.values())) == expected[r]
        assert all(low[j] <= full[j] for j in (2,3,4))
        print("repeat buckets",r,[full[j] for j in (2,3,4)],[low[j] for j in (2,3,4)])

def square(n):
    return n >= 0 and isqrt(n)**2 == n

def norm_controls():
    def W(z):
        return 100*z**4+36*z*z+5
    positive = 0
    for z in range(49):
        value = W(z)
        gaussian = any(square(value-y*y) for y in range(isqrt(value//2)+1))
        real = any(square(value+11*s*s) for s in range(isqrt(9*value//22)+1))
        assert gaussian == real
        positive += real
        if value % 11 == 0:
            assert value % 121 and pow(value//11 % 11,5,11) == 1
            assert not real
    assert W(1) % 3 == 0 and W(1) % 9 != 0
    assert W(4) % 9 == 0 and W(4) % 27 != 0
    value = W(4)//9
    k = (50*4**2+9)*53*pow(20,-1,value) % value
    opt = min((u*u+11*v*v,u,v) for v in range(-40,41)
              for u in ((k*v)%value,(k*v)%value-value) if u or v)
    _,u,v = opt
    assert opt[0] < 11*41**2
    assert u*u-11*v*v == -2*value
    assert u%2 == v%2 == 1
    r,s = (11*v-3*u)//2,(u-3*v)//2
    assert r*r-11*s*s == value and gcd(r,s) == 1
    print("integer norm equivalence by enumeration",49,positive,"literal -2N",value)

def pell_controls():
    s = load(1824)
    E,S = s["E"],s["S"]
    a,b = s["BASE"]

    def mat_power(n,m):
        def times(x,y):
            return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))%m
                         for i,j in product(range(2),repeat=2))
        A,B=(1,0,0,1),(a,250*b,b,a)
        for bit in bin(n)[2:]:
            A=times(A,A)
            if bit=='1':
                A=times(A,B)
        return A[0],A[2]

    for p, z, expected in ((5,3,2),(53,40,35)):
        assert mat_power(S,p) == (1,0)
        assert mat_power(E,p)[1] == z
        assert (1+14*z*z)%p == expected
        assert expected not in {x*x%p for x in range(p)}
    t=1765720549910198828847096254504906274492
    observed = []
    for p,depth in ((5483,3),(65267,3),(1439,2)):
        m=p**depth
        _,z=mat_power(E+S*t,m)
        observed.append((100*z**4+36*z*z+5)%m)
    assert observed == [53873413888,139443940495415,389969]
    assert tuple((v%p**e, v%p**(e+1) != 0) for v,p,e in zip(observed,(5483,65267,1439),(2,2,1))) == ((0,True),)*3
    # alpha > 6, beta < 10, and beta^2-alpha^2 > 59.
    assert 30**2 > 25*35 and 34**2 > 25*35 and 100*35 > 59**2
    assert 6*59 > 350 and 5*350**2 > 600*10**3
    assert (25-66)**2-875 > 1 and (100-66)**2-875 > 1
    print("all-phase Pell gates and independent three-prime valuations",observed)

if __name__ == "__main__":
    color_controls()
    repeat_controls()
    norm_controls()
    pell_controls()
