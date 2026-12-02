import os
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from pathlib import Path
from math import comb, factorial
import sys

ROOT = Path(__file__).resolve().parent
P = 11
ALPHA = (1, 47, 9, 0)
TAIL = (14, 15, 28, 29, 30, 31)
DOUBLE = {(0, 0): (8, 6, 1, 10, 4), (5, 7): (5, 3, 4, 10, 0),
          (9, 8): (2, 6, 2, 1, 3)}
SIMPLE = {(3, 5): (4, 1, 5, 2, 3, 6, 5, 7),
          (3, 8): (9, 4, 4, 3, 6, 3, 6, 10)}


def pins():
    for row in loads((ROOT / "source-map.json").read_text())["sources"]:
        b = (ROOT / row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode() + b).hexdigest() == row["git_blob"]
    manifest = ROOT / "manifest.json"
    if manifest.exists():
        for row in loads(manifest.read_text())["files"]:
            b = (ROOT / row["path"]).read_bytes()
            assert (len(b), sha256(b).hexdigest()) == (row["bytes"], row["sha256"])


def corners():
    os.chdir(ROOT / "inputs")
    # Load only the two pinned raw evaluators and centres. Skip Newton reconstruction.
    prelude = Path("p16.py").read_text().split("\ndef out(", 1)[0]
    ns = {}
    old_argv = sys.argv[:]
    try:
        exec(compile(prelude, "<pinned raw evaluators>", "exec"), ns)
    finally:
        sys.argv = old_argv
        os.chdir(ROOT)
    A, X, raw, original, F = (ns[name] for name in ("A", "X", "raw", "original", "F"))
    old = loads((ROOT / "inputs/p16-corner-ledger.json").read_text())
    prior = loads((ROOT / "inputs/corner-branches.json").read_text())
    assert tuple(tuple(row["v_center"]) for row in old["balls"]) == A
    M = P**19

    def value(v, lev):
        rows, x = raw(ALPHA, v, lev)
        modulus = P**lev
        ff = tuple(original(x, modulus))
        assert ff == F(x, modulus) and tuple(ff[i] for i in TAIL) == rows
        return x, ff

    prefix = []
    for center in A:
        _, x = raw(ALPHA, center, 19)
        prefix.append(tuple(x[i] % P**6 for i in old["free_coordinate_slots"]))
    assert len(set(prefix)) == 11
    assert prefix == [tuple(r["physical_free_prefix_p6"]) for r in old["balls"]]

    def solve(s, lev, a, b, h, depth=None):
        z = [0, a, -a-2*b+P*h, b, 0]
        def location():
            return tuple(i+P**4*j for i, j in zip(A[s], z))
        modulus = P**lev
        for j in range(lev-9 if depth is None else depth):
            f, _ = raw(ALPHA, location(), lev)
            r, t = f[0], (f[1]-6*P*f[0]) % modulus
            assert not (r % P**(9+j) or t % P**min(lev, 11+j))
            r = -(r//P**(9+j))
            if j < lev-11:
                t = -(t//P**(11+j))
                d, e = 6*(8*r-10*t) % P, 6*(5*t-6*r) % P
            else:
                d, e = 9*r % P, 0
            z[0] += P**j*d
            z[4] += P**j*e
        v = location()
        x, ff = value(v, lev)
        if depth is None:
            assert all(ff[i] == 0 for i in range(33) if i not in (28, 29, 30, 31))
        return v, x, ff

    old_roots = {}
    mu = (0,0,3,7,1,5,10,6,8,1,0)
    const = (0,5,9,7,7,5,3,10,9,9,4)
    for s, center in enumerate(A):
        for y in range(P):
            _, _, ff = solve(s, 17, 0, 0, 6*y)
            want = (y*y+6*mu[s]*y+const[s]) % P
            assert ff[28] == want*P**16 and sum(bool(c) for c in ff) == bool(want)
            if not want:
                old_roots.setdefault(str(s), []).append(y)
    assert old_roots == prior["p17_old_y"]
    assert {int(s) for s in old_roots} == {0, 3, 5, 9}
    assert len(prior["p18_branches"]) == 5
    for r in prior["sharp_controls"]:
        if r["level"] == 18:
            x, ff = value(tuple(r["good_v"]), 18)
            assert x == tuple(r["good_x"]) and not any(ff)
    assert prior["p18_total"] == 5*P**41
    assert P**(12+12+11-2+8) == P**41

    samples = [(0,0,0), (1,2,3), (10,4,2)] + [(i, i*i+3, 2*i+1) for i in range(P)]
    ledger = []
    for row in prior["p18_branches"]:
        s, y = row["s"], row["y"]
        old_c, old_a, old_b, old_k = row["gate"]
        v29_fail, v28_fail = [], []
        doubles = (s, y) in DOUBLE
        expected29 = 5 if doubles else SIMPLE[s, y][-1]
        for aa, bb, dd in samples:
            if doubles:
                ell, c, cb, cd, ck = DOUBLE[s, y]
                b, d, k = aa, bb, dd
                a = 4*b-ell+P*d
                q28 = 5*(b+6*k)**2+c+cb*b+cd*d+ck*k
            else:
                k0, ka, kb, c, ca, cb, cd, _ = SIMPLE[s, y]
                a, b, d = aa, bb, dd
                k = k0+ka*a+kb*b+P*d
                q28 = 5*(a+7*b)**2+c+ca*a+cb*b+cd*d
            assert (old_c+old_a*a+old_b*b+old_k*k) % P == 0
            h = 6*(y-a-8*b)+P*k
            _, _, ff = solve(s, 19, a, b, h)
            assert ff[28:32] == (q28 % P*P**18, expected29*P**18, 0, 0)
            low = 2 if doubles else 3
            table = {j: solve(s, 19, a, b, h, j)[2] for j in {low-1,low,3,4,5}}
            assert table[low][29] == ff[29]
            assert table[3 if doubles else 4][28:32] == ff[28:32] == table[5][28:32]
            if table[low-1][29] != ff[29]:
                v29_fail.append([a,b,h,table[low-1][29]])
            if table[3][28] != ff[28]:
                v28_fail.append([a,b,h,table[3][28]])
        assert v29_fail
        if not doubles:
            assert v28_fail

        d = (-c*pow(cd, -1, P)) % P
        if doubles:
            a, b, k = -ell+P*d, 0, 0
        else:
            a, b, k = 0, 0, k0+P*d
        v, x, ff = solve(s, 19, a, b, 6*(y-a-8*b)+P*k)
        assert [(i, t) for i, t in enumerate(ff) if t] == [(29,expected29*P**18)]
        assert not any(original(x, P**18))
        radial = None
        if doubles:
            # Changing the normal coordinates inside the ball cannot change this term.
            f = sum((-1)**(6-j)*comb(6,j)*value(
                    tuple(a+j*(b-a) for a,b in zip(X,v)), 19)[1][29] for j in range(7))
            radial, rem = divmod(f*pow(factorial(6), -1, M)%M, P**18)
            assert not rem and radial == {0:5,5:3,9:9}[s]
        ledger.append({"s":s,"y":y,"row29_over_p18":expected29,
                       "precision_row29":low,
                       "rejected_precision_row29_sample":v29_fail[0],
                       "rejected_precision_row28_sample":v28_fail[0] if v28_fail else None,
                       "positive_p18_negative_p19_v":v,
                       "x_sha256":sha256(repr(x).encode()).hexdigest(),
                       "degree6_row29_over_p18":radial,
                       "without_degree6_row29_over_p18":None if radial is None else (5-radial)%P})
    print("PASS 11 coordinate prefixes, 121 p17 evaluations, 5 p18 roots, 70 p19 exact raw samples and 5 isolated residuals")
    return ledger


def native():
    def interval(a, b):
        z = Fraction(a-b,a+b)
        lo = sum(2*z**(2*j+1)/(2*j+1) for j in range(64))
        return lo, lo+2*z**129/(129*(1-z*z))
    def plus(*xs):
        return tuple(sum(t) for t in zip(*xs))
    l2 = interval(2,1)
    l3 = plus(l2, interval(3,2))
    l5 = plus(l2,l2,interval(5,4))
    C,U,W = 20186395111860173428050,696150,156026934144900
    K = C-U*(127*103*131*151+1)//2
    N, a, b = C//2, U//2, (U+W)//2
    logs = [(0,0), (N,0), ((K+U)//2,0), (K//2,0), (0,N), (0,a), (0,b)]
    assert N*l5[0]-N*l3[1]-b*l5[1] > 19015*l2[1]
    assert (N-b)*l5[0] > 8*l2[1]
    assert (C-K)//2-2*a >= 4
    assert N > (K+U)//2 > K//2 and (K//2)*l3[0] > b*l5[1]
    exp = []
    for i,j in combinations_with_replacement(range(7),2):
        t,q = plus(logs[i],logs[j])
        exp.append((t*l3[0]+q*l5[0], t*l3[1]+q*l5[1]))
    exp.sort()
    assert min(b[0]-a[1] for a,b in zip(exp,exp[1:])) > 19014*l2[1]
    assert 56**2*(16*84**2*2**37962) < 2**38000
    # The three block coefficients are a+b, -a, -b. Check their distinct null planes.
    assert [tuple(i for i,c in enumerate((a+b,-a,-b)) if c==0)
            for a,b in ((1,-1),(0,1),(1,0))] == [(0,),(1,),(2,)]
    assert (1<<16) > 400 and 400 < 16*16**2
    print("PASS independent directed native height and 28-monomial separation; three pencil null planes")


if __name__ == "__main__":
    save = "--ledger" in sys.argv
    pins()
    rows = corners()
    native()
    if save:
        (ROOT/"corner-audit.json").write_text(dumps(rows, indent=2)+"\n")
    elif (ROOT/"corner-audit.json").exists():
        assert loads(dumps(rows)) == loads((ROOT/"corner-audit.json").read_text())

