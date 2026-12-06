"""Standard-library verifier for the packaged #2646 degree-one increment."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
import json
from math import factorial, floor, isqrt, prod
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parent
Z = 2**26
SCALE = 10**18
L3, L5 = 180000000, 123000000
ORDER_CAP = F(11, 90*Z)
HEAD_MOMENT = F(250, 49)*F(31, 100)/F(320000, 31734567)**2
GAUSSIAN_MASS = F(2350, 119)


def verify_sources():
    index = json.loads((ROOT/"SOURCES.json").read_text(encoding="utf-8"))
    for source in index["files"]:
        actual = sha256((ROOT/source["file"]).read_bytes()).hexdigest()
        assert actual == source["sha256"], source["file"]
    assert index["frozen_main"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d"
    print("input byte hashes", len(index["files"]))


def prime(p):
    return p > 1 and all(p%d for d in range(2, isqrt(p)+1))


def log_bracket(a, n=20):
    t = F(a-1, a+1)
    lower = 2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
    return lower, lower+2*t**(2*n+1)/((2*n+1)*(1-t*t))


def period(base, modulus):
    while modulus % base == 0:
        modulus //= base
    residue, length = base % modulus, 1
    while residue != 1 % modulus:
        residue = residue*base % modulus
        length += 1
    return length


def directed_order_allocation():
    l2, u2 = log_bracket(2)
    _, u3 = log_bracket(3)
    assert l2 > F(693147,10**6) > F(9,13)
    assert u3 < F(1099,1000) < F(11,10)
    assert sum(F(161,100)**i/factorial(i) for i in range(20)) > 5
    assert 2*u2 < F(7,5)
    assert F(99,100)*l2*290000000-F(7,5) > max(
        L3*F(1099,1000), L5*F(161,100))
    assert 2*u3/(26*l2) < F(11,90)

    low_primes = [p for p in range(7,35802,4) if prime(p)]
    assert len(low_primes) == 1913 and prod(F(p,p-1) for p in low_primes) < F(5,2)
    assert F(270760259111,10**12)+F(19,1000) < F(3,10)
    assert F(5,2)/(1-F(3,10)) == F(25,7)
    assert F(47,16)*F(40,27)*F(6,5)*F(18,17)*F(25,7) == GAUSSIAN_MASS

    cutoff = 4096
    divisors = [1]
    powers = [(2,6),(3,3),(5,1),(17,1)]
    powers += [(p,1) for p in range(7,cutoff+1,4) if prime(p)]
    for p, e in powers:
        divisors += [d*p**i for d in tuple(divisors)
                     for i in range(1,e+1) if d*p**i <= cutoff]
    assert len(set(divisors)) == len(divisors) == 1883
    rows = [(d, 4 if d%4 == 0 else d%2,
             2*period(3,d), 18*period(5,d)) for d in divisors]
    assert F(9198,1000) < sum(F(w,d) for d,w,_,_ in rows) < F(92,10)

    def sqrt_up(q):
        return F(isqrt(q.numerator*SCALE**2//q.denominator)+1, SCALE)

    def axis_energy(m, length, axis):
        rebate = sum(SCALE*w*max(0,4*length-r[axis]*m)//(4*length*d)
                     for d,w,*r in rows)
        return (GAUSSIAN_MASS-F(rebate,SCALE))/length

    tail = sqrt_up(2*GAUSSIAN_MASS)*(F(3,L3)+F(1,L5))
    left, result, m = F(1,50), F(0), 1
    while left:
        mass = min(left, ORDER_CAP*m)
        cyclic = sqrt_up(axis_energy(m,L3,0)+axis_energy(m,L5,1))
        result += mass*sqrt_up(HEAD_MOMENT/m)*(cyclic+tail)
        left -= mass
        m += 2
    ticks = -((-result.numerator*SCALE)//result.denominator)
    assert (ticks, m-2) == (15559390726488, 6627)
    assert ticks-6911483782151 == 8647906944337
    print("degree-one ticks", ticks, "last order", m-2, "low divisors", len(rows))
    print("degree-one envelope exceeds residual allowance by", 8647906944337, "ticks")


def frozen_prime_control():
    p, r, cycles = 81944351, 24461, 7451
    assert prime(p) and p % 4 == 3 and Z < p < 2**28 < 2**29
    assert r == 61*401 and all(map(prime,(61,401))) and r <= 27225
    assert pow(3,r,p) == 1 and all(pow(3,r//q,p) != 1 for q in (61,401))
    assert pow(3,r,4*p) != 1 and pow(3,2*r,4*p) == 1
    L = r*cycles
    assert L == 182258911 and L%r == 0 and cycles%2 == 1
    l2,u2 = log_bracket(2)
    l3,u3 = log_bracket(3)
    lower = F(100,99)*(2+(L-1)*l3/u2)
    upper = F(100,99)*(2+(L-1)*u3/l2)
    assert 290000000 < lower <= upper < 293000000
    assert lower//1 == upper//1 == 291791454
    for i in (0,1):
        finite = F((cycles+1)//2-i,L)
        assert finite-F(1,2*r) == F((-1)**i,2*L)
    assert pow(5,1,4) == 1 and p % 5 != 0
    assert F(4,(4*p)**2) > 0
    print("frozen prime", p, "mixed denominator", 4*p, "base-3 length", L,
          "log2 floor", lower//1)


def finite_marked_pairing():
    # Use only the four mark definitions in the pinned #2761 input.
    path = ROOT/"inputs/2761/verify.py"
    src = path.read_text(encoding="utf-8")
    assert sha256(path.read_bytes()).hexdigest() == (
        "a35960ee3139a8e71b1669f4574eb4214f44e7eb772e95a0130f0332221deb3c")
    env = dict(F=F, Counter=Counter, product=product, cache=cache)
    exec(src[src.index("def mean("):src.index("\nX=F(457")], env)
    env["n8"], env["n27"], env["n64"] = map(env["norm"],(8,27,64))
    exec(src[src.index("phase_mark="):src.index("\ndef check(n):")],env)
    marks = env["marks"]
    n49 = env["norm"](49)
    assert all(env["mean"](n49[r::7]) == F(8,7)-(r==0) for r in range(7))

    X, p, modulus = F(2600000001,4), 7, 64*27*5*17*7
    lengths = [next(i for i in range(30) if (4*j**i)**100 > X**99)
               for j in (3,5)]
    assert lengths == [18,12] and floor(2*X)-floor(X) == 650000000
    for i,j in product(range(18),range(12)):
        shift = 3**i+5**j
        assert floor(2*X-shift)-floor(X-shift) == 650000000
    assert all(pow(j,e+144,modulus) == pow(j,e,modulus) for j,e in ((3,3),(5,1)))

    def labels(c,d,u,v):
        return Counter((pow(3,i,modulus)+pow(5,j,modulus))%modulus
                       for i,j in product(range(c,c+u),range(d,d+v)))

    eventual = labels(3,1,144,144)
    literal, cyclic = labels(0,0,*lengths), labels(3,1,*lengths)

    def marginal(law):
        return tuple(sum(F(v,law.total()) for s,v in law.items() if s%p == t)
                     for t in range(p))

    assert marginal(literal) == marginal(eventual) == marginal(cyclic)
    bins = Counter((pow(9,u,p)+1)%p for u in range(3))
    beta = [F(bins[t],3)-F(1,p) for t in range(p)]
    assert sum(beta) == 0

    def paired(law, n):
        low = marks(n)
        weighted = [F(0)]*p
        for sign, shifts in ((1,law),(-1,eventual)):
            total = shifts.total()
            for s, count in shifts.items():
                weighted[s%p] += sign*F(count,total)*low(s)
        shift_side = -sum(w*b for w,b in zip(weighted,beta))
        projected = [sum(weighted)/p-w for w in weighted]
        target_side = sum(x*(p*b) for x,b in zip(projected,beta))/p
        assert shift_side == target_side
        return shift_side

    for n, expected_lit, expected_cyc in (
        (12,F(-198851,122897250),F(586,32531625)),
        (116,F(70828801,10112688000),F(-6596137,3539440800)),
    ):
        assert X < n+216*(floor((X-n)/216)+1) <= 2*X
        assert (paired(literal,n),paired(cyclic,n)) == (expected_lit,expected_cyc)
        print("finite marked mod7", n, expected_lit, expected_cyc)


def main():
    verify_sources()
    run_path(str(ROOT/"inputs/2529-audit/independent.py"))["bernstein"]()
    directed_order_allocation()
    frozen_prime_control()
    finite_marked_pairing()
    print("PASS: degree-one arithmetic and controls; no combined signed payment or cap")


if __name__ == "__main__":
    main()
