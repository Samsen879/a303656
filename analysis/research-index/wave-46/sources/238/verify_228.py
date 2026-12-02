import contextlib
import gzip
import io
import runpy
import sys
from array import array
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from subprocess import check_output
from unittest.mock import patch

REV = "e758a42be8f61cc3ee5091f3ee6e2b04a195aefe"
DIR = "analysis/squarefree_zero_665"
Y, T, D = 35801, 10**7, 3833

def up(a, b):
    return (a+b-1)//b

def inverse(repo):
    def read(name):
        return check_output(["git", "-C", repo, "show", f"{REV}:{DIR}/{name}"])

    def execute(name):
        env = {"__file__": str(Path(name).resolve()), "__name__": "__main__"}
        exec(compile(read(name), name, "exec"), env)
        return env

    refined = "refined17_robust_independent.py"
    with contextlib.redirect_stdout(io.StringIO()):
        g17 = execute(refined)

        def read_gzip(path, mode):
            assert mode == "rt"
            return io.StringIO(gzip.decompress(read(Path(path).name)).decode())

        def get_refined(path):
            assert Path(path).name == refined
            return g17

        with patch.object(gzip, "open", read_gzip), \
             patch.object(runpy, "run_path", get_refined), \
             patch.object(Path, "write_text", return_value=0) as intercepted:
            env = execute("independent_extension35803_check.py")
        assert intercepted.call_count == 1

    proof, result = env["proof"], env["out"]
    assert proof["limit"] == 35803 and result["status"] == "PASS"
    assert result["all_rows_verified"] == 3802
    blocks, factors = [], []
    for move in reversed(proof["moves"]):
        ps = [p for p in sorted(move["rows"]) if p % 4 == 3]
        if "block" not in move:
            for j, p in enumerate(ps):
                q = move["ell"]-j
                assert 2 <= q <= p
                factors.append((p, 1+F(p-q, p*p*(q-1))))
        else:
            c = move["certificate"]
            assert ps == sorted(c["rows"])
            ell, h = c["ell"], c["survivors_lower"]
            beta = prod(F(p*(p-2), (p-1)**2) for p in ps)
            J = prod(F(p-1, p-2) for p in ps)
            lam = sum(F(1,p) for p in ps)
            good = 1-F(c["axes_bound"]+c["nonzero_sum"], ell**2)-F(2,ell)
            var = beta*(1+(J-1)/ell)-1
            assert good > 0 and var >= 0
            factors.append((tuple(ps), 1+var/good+F(ell**2,h)*lam**3/6))
            blocks.append((ell, len(ps), h, c["axes_bound"], c["nonzero_sum"]))

    assert sorted(blocks) == [
        (13,24,5,37,49), (17,28,2,49,67), (19,28,115,37,68), (23,33,133,67,91)]
    assert len(factors) == 1805
    assert [p for p,_ in factors[:5]] == [7,19,31,11,71]
    R = c = 10**40
    for _, v in factors:
        c = up(c*v.numerator, v.denominator)
    assert c == 11347356755922202906345218847573656980115
    assert F(c,R) < F(1134736,10**6)
    K = F(1134736,10**6)/prod(v for _,v in factors[:5])
    assert K == F(15007470831624601,14371504259765625)
    print("inverse at 10^40, K:", c, K)
    return K

def log_bounds(n):
    def series(r):
        x = (r-1)/(r+1)
        lo = 2*sum(x**(2*j+1)/(2*j+1) for j in range(20))
        return lo, lo+2*x**41/(41*(1-x*x))
    k = n.bit_length()-1
    a,b = series(F(2))
    c,d = series(F(n,2**k))
    return k*a+c, k*b+d

def tail():
    def atan(n,k):
        return sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k))
    assert F(8)/(16*atan(5,10)-4*atan(239,9))**2 < F(81057,100000)
    assert log_bounds(9)[1] < F(11,5)
    assert log_bounds(D)[1] < 9
    assert log_bounds(4)[1] < F(7,5) and log_bounds(T)[0] > 16
    x = sum(F(1,n) for n in range(1,101))-log_bounds(100)[0]-F(1,202)
    assert 0 < x < 1
    term = partial = F(1)
    for n in range(1,25):
        term *= x/n
        partial += term
    assert partial+term*(x/25)/(1-x/26) < F(891,500)

    spf = array("I",range(T+1))
    for p in range(2,isqrt(T)+1):
        if spf[p] == p:
            for n in range(p*p,T+1,p):
                if spf[n] == n:
                    spf[n] = p

    def order(b,p):
        n = k = p-1
        while k > 1:
            q = spf[k]
            while n%q == 0 and pow(b,n//q,p) == 1:
                n //= q
            while k%q == 0:
                k //= q
        return n

    R = r = xi = inv = 10**24
    pi3, inert, split, finite = 1, 0, 0, 0  # pi3 includes 3
    first, last, peak, wins = None, None, (0,0), [0,0,0]
    for p in range(5,T+1,2):
        if spf[p] != p:
            continue
        if p%4 == 1:
            r = up(r*p,p+1)
            if p <= Y:
                xi = up(xi*(p*p-1),p*p)
            else:
                split += 1
            continue
        pi3 += 1
        if p > Y:
            a, raw = order(9,p), order(5,p)
            b = raw//gcd(raw,18)
            assert a%2 == b%2 == 1
            wins[(a>b)-(a<b)+1] += 1
            term = up(inv*p,(p-1)**2*max(a,b))
            finite += term
            peak = max(peak,(term,p))
            inert += 1
            first = p if first is None else first
            last = p
        inv = up(inv*p,p-1)

    assert (pi3,inert,split,first,last) == (332398,330484,330292,35803,9999991)
    assert wins == [26348,171664,132472]
    assert peak == (101659971178437573,36343)
    assert finite == 10980334048499900119
    assert F(r,R) < F(339970117,10**9)
    assert F(xi,R) < F(946808,10**6)
    small = (F(11,5)*(F(81057,100000)*D+F(9,4)+F(219,250))
             + F(9,64)*(F(5,4)+F(9,2)))/T
    pos, neg = F(230,73*D), F(16*pi3,T*D)
    W = small+pos-neg
    assert W == F(15305854750480927,11192360000000000000)
    g = F(339970117,10**9)*F(946808,10**6)*F(891,500)*F(513,512)/3
    total = F(finite,R)+g*F(T,T-1)**2*W
    assert total < F(273,10**6)
    ceiling = up(10**18*total.numerator,total.denominator)
    assert ceiling == 272962975397210
    print("finite at 10^24; small,+large,-endpoint:", finite,small,pos,neg)
    print("W, complete tail at 10^18:", W,ceiling)
    return F(273,10**6)

def seed(K, C):
    import numpy as np

    P = (7,19,31,11,71)
    M = prod(P)

    def order(b,p):
        return next(j for j in range(1,p) if pow(b,j,p) == 1)

    A = lcm(*(order(9,p) for p in P))
    B = lcm(*(order(5**18,p) for p in P))
    assert (A,B,M,prod(p-1 for p in P)) == (315,5,3220063,2268000)
    phases = [(c,d) for c in range(2) for d in range(18)]
    kappa = (1,2,2,0,1,2,0,0)
    sets = [tuple(i for i,(c,d) in enumerate(phases)
                  if kappa[(r-3**c-5**d)%8]
                  and ((r-5**d)%3 or (r-5**d)%27 in (9,18))) for r in range(216)]
    assert len(set(sets)) == 114
    assert Counter(map(len,sets)) == {11:72,13:36,18:36,20:36,27:36}
    counts = []
    for c,d in phases:
        h = np.zeros(P,dtype=np.uint16)
        idx = tuple(((np.array([pow(3,c+2*u,p) for u in range(A)])[:,None]
                      + [pow(5,d+18*v,p) for v in range(B)])%p).ravel()
                    for p in P)
        np.add.at(h,idx,1)
        for axis in range(5):
            h = h.sum(axis=axis,keepdims=True,dtype=np.uint16)-h
        assert h.min()>0 and h.sum(dtype=np.uint64)==A*B*2268000
        counts.append(h.ravel())

    scale = C*K*F(A*B*2268000,M*M)
    bounds = {}
    for J in set(sets):
        best = counts[J[0]].copy()
        for i in J[1:]:
            np.maximum(best,counts[i],out=best)
        x = scale*sum((F(int(n),k) for k,n in enumerate(np.bincount(best)) if n),F())
        bounds[J] = x/(1+x)
    values = [bounds[J] for J in sets]
    average, maximum = sum(values)/216, max(values)
    assert average < F(228,10**6) and maximum < F(231,10**6)
    worst = [r for r,x in enumerate(values) if x == maximum]
    assert worst == list(range(11,216,12))
    tops = [up(10**18*x.numerator,x.denominator) for x in (average,maximum)]
    assert tops == [227803047565269,230534015944024]
    print("global, worst at 10^18:", *tops)
    print("worst cells:", *worst)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 verify_228.py /path/to/a303656")
    seed(inverse(sys.argv[1]), tail())
