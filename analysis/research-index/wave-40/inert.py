"""Independent finite cross-checks for #1114 and #1117."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def prime_table(limit):
    flags = [False, False] + [True]*(limit-1)
    for d in range(2, isqrt(limit)+1):
        if flags[d]:
            flags[d*d::d] = [False]*len(flags[d*d::d])
    return [p for p in range(3, limit+1, 4) if flags[p]]


def truncate(z, primes, limit):
    bad = set()
    for p in primes:
        if p > z:
            break
        q = p
        while q <= limit:
            bad.update(m for m in range(q, limit+1, q) if m % (q*p))
            q *= p*p
    return [int(m not in bad and (m//(m & -m))%4 == 1)
            if m else 0 for m in range(limit+1)]


def energy(values, Q):
    groups = defaultdict(lambda: [0,0,0])
    for n, value in values:
        g = groups[n % Q]
        g[0] += 1
        g[1] += value
        g[2] += value*value
    return sum(Fraction(count*norm-s*s,count) for count,s,norm in groups.values())/len(values)


def exact_examples():
    X, z = 4096, 32
    U = 2*X
    primes = prime_table(U)
    sq = [a*a for a in range(isqrt(U)+1)]
    norms = {a+b for a in sq for b in sq if 0 < a+b <= U}
    corr = [0]*(U+1)
    large = [p for p in primes if z < p <= U//(z+1)]
    for p, q in combinations(large, 2):
        h = p*q
        if h > U:
            continue
        for a in range(1,U//h+1):
            corr[a*h] += a in norms
    T = truncate(z, primes, U)
    hi = truncate(isqrt(X), primes, U)
    assert max(corr) == 1 and sum(corr) == 60
    assert corr[5554-8] == corr[5078-4] == 1
    assert T[2*43**2] == 1 and corr[2*43**2] == 0 and 2*43**2 in norms
    assert all(hi[m] == T[m]-corr[m] == (m in norms) for m in range(2,U+1,2))
    assert all(T[m]-corr[m] == (m in norms) for m in range(1,U+1))
    a, b = [], []
    labels = [(c,d,3**c+5**d) for c,d in product(range(X.bit_length()), repeat=2)
              if 2*(3**c+5**d) <= X]
    for r in (10,14):
        Ns = [n for n in range(X,U+1) if n%24 == r]
        H = [h for c,d,h in labels if c%2 == 1 and d%2 == (r==10)]
        true = [sum(n-h in norms for h in H) for n in Ns]
        fake = [sum(corr[n-h] for h in H) for n in Ns]
        low = [sum(T[n-h] for h in H) for n in Ns]
        assert true == [t-e for t,e in zip(low,fake)]
        for Q in (48,336,1008,100000):
            assert energy(list(zip(Ns, true)),Q) == energy([(n,t-e) for n,t,e in zip(Ns,low,fake)],Q)
        a.append((r,len(H),sum(true),sum(fake),sum(low)))
        all_e = [sum(corr[n-h] for _,_,h in labels) for n in Ns]
        all_t = [sum(T[n-h] for _,_,h in labels) for n in Ns]
        moments = tuple(sum(e**k for e in all_e) for k in (1,2,3))
        assert moments[1]**2 <= moments[0]*moments[2]
        b.append((r,len(labels),len(Ns),*moments,sum(t**3 for t in all_t)))
    for pr, rows in [(1114,a),(1117,b)]:
        assert "".join(" ".join(map(str,r))+"\n" for r in rows) == (ROOT / f"sources/{pr}/replay.txt").read_text()
        print("inert", pr, rows)


def sieve_local_factors():
    for p in prime_table(1000):
        for j in (1,2,3):
            residues = {(h+p*k) % (p*p) for h in range(j) for k in range(1,p)}
            if p <= 31:
                slow = {n for n in range(p*p) if any((n-h)%p == 0 and (n-h)%(p*p) for h in range(j))}
                assert residues == slow
            assert len(residues) == j*(p-1)
            g = Fraction(len(residues),p*p-len(residues))
            if j == 1:
                assert g < Fraction(1,p)
                assert p*g == 1-Fraction(1,p*p-p+1)
            else:
                assert g >= Fraction(j,p)
        collided = {(h+p*k) % (p*p) for h in (0,p) for k in range(1,p)}
        assert collided == set(range(0,p*p,p))
    print("inert local factors: singleton requires convergent Euler correction; pair/triple direct lower bounds pass")


if __name__ == "__main__":
    exact_examples()
    sieve_local_factors()
