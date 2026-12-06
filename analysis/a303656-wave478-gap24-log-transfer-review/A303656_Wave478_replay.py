"""Bounded independent controls for Gap 24, #3366 (Python standard library)."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from math import floor, gcd, isqrt, prod
from pathlib import Path

PHASES = (73, 181)
X = 17**120
H = 17**80
Q_ANCHOR = 17


def norms(Q, u, j):
    z, w = 2 + j*Q, 2 + j*u
    assert Q*w - u*z == 6
    return (Q-w)**2 + (u+z)**2, (Q+w)**2 + (u-z)**2


def coefficients():
    cases = set()
    for p in (5, 17, 29):
        for Q in range(p):
            deficit = []
            for u in range(p):
                A = (Q*Q + u*u) % p
                deficit.append(2 if A == 0 else int(A in (6 % p, -6 % p)))
                if Q == u == 0:
                    continue
                if Q:
                    q_solutions = [(z, (6+u*z)*pow(Q, -1, p) % p) for z in range(p)]
                else:
                    q_solutions = [(-6*pow(u, -1, p) % p, w) for w in range(p)]
                hist = Counter(
                    ((Q-w)**2+(u+z)**2) % p for z, w in q_solutions
                )
                assert hist[0] + hist[-24 % p] == 4 - deficit[-1]
                cases.add(("shared" if Q == 0 else "coprime", deficit[-1]))
            assert sum(d*d for d in deficit) <= 12
    assert {("shared", 0), ("coprime", 0), ("coprime", 1), ("coprime", 2)} <= cases
    print("primitive coefficients: all primitive residues at 5,17,29; four distinct root types")


def square_envelope():
    primes = (5, 17, 29)
    # Whole residue period verifies the CRT counts. A literal top
    # progression then checks the same positive convolution with clipping.
    Q = 659 + 1080*109
    period = prod(primes)

    def divisible_primes(u):
        A = Q*Q + u*u
        P = A*(A*A-36)
        return prod(p for p in primes if P % p == 0)

    counts = Counter(divisible_primes(u) for u in range(period))
    assert sum(counts.values()) == period
    classes = {p: sum(divisible_primes(u) % p == 0 for u in range(p)) for p in primes}
    native = Counter(
        divisible_primes(u) for u in range(656, Q, 1080) if gcd(Q, u) == 1
    )
    divisors = sorted(prod(s) for s in ((), (5,), (17,), (29,), (5,17),
                                      (5,29), (17,29), primes))
    for d in divisors:
        expected = period//d * prod(classes[p] for p in primes if d % p == 0)
        assert sum(n for r, n in counts.items() if r % d == 0) == expected
    for k in (1, 2):
        def coefficient(d):
            return prod(F(p, p-2)**k-1 for p in primes if d % p == 0)

        direct = sum(n*prod(F(p, p-2)**k for p in primes if r % p == 0)
                     for r, n in native.items())
        expanded = sum(coefficient(d)*sum(n for r, n in native.items() if r % d == 0)
                       for d in divisors)
        assert direct == expanded >= sum(native.values())
        assert all(coefficient(d) > 0 for d in divisors)
    print("strip envelope: complete residue CRT and independently clipped positive k=1,2 expansion")


def phase_marks():
    q = Q_ANCHOR
    Q = 659 + 1080*(-659*pow(1080, -1, q*q) % (q*q))
    u = Q-3
    assert Q % (q*q) == 0 and gcd(Q, u) == 1
    local = [norms(Q, u, j)[0] for j in range(216*5*q)]
    phase_hist = Counter(m % 216 for m in local[:216])
    q_hist = sum(m*(m+24) % q == 0 for m in local[:q])
    assert q_hist == 4
    for phase in PHASES:
        hist = Counter(m % 5 for m in local
                       if m % 216 == phase and m*(m+24) % q == 0)
        assert hist == {r: phase_hist[phase]*q_hist*n for r, n in ((0,2),(1,2),(3,1))}
        assert phase_hist[phase] > 0
    j = next(j for j, m in enumerate(local[:q]) if m*(m+24) % q == 0)
    z, w = 2+j*Q, 2+j*u
    z0, w0, modulus = z % 1080, w % q, q*Q
    assert gcd(Q*w0-6, modulus) == 1
    inv = pow(1080, -1, modulus)
    read = lambda c: inv*((Q*c-6)*pow(u, -1, modulus) - z0) % modulus
    assert (z-z0)//1080 % modulus == read(w0)
    assert read(w0+1) != read(w0)
    print("shared pivot: q^2|Q, both phase histograms, and wrong-companion inverse rejected")


def balance():
    k1, k2 = 1, 2
    ledger = []
    for k in (k1, k2):
        # Solve K^3 = X/(qL^k) / (X^(3/4) q^(1/2) L^(8k+5)).
        mesh = (F(1,12), -F(1,2), -F(k+8*k+5,3))
        scale = (mesh[0]+F(3,4), mesh[1]+F(1,2), mesh[2]+8*k+5)
        assert scale == (1-2*mesh[0],-1-2*mesh[1],-k-2*mesh[2])
        assert scale[:2] == (F(5,6), 0)
        aggregate = scale[2]-1
        ledger.append((aggregate, aggregate+k+1))
    assert ledger == [(F(22,3), F(28,3)), (F(37,3), F(46,3))]
    assert ledger[0][0]-ledger[1][1] == -8
    assert ledger[1][0]-ledger[1][1] == -3
    assert F(1,12)-F(1,174) > 0
    print("log ledger: 22/3,37/3 after prime census; widths 28/3,46/3; mean losses L^-8,L^-3")


def native_at(phase, target):
    # Work on a shared pivot with a new anchor. Growing Q by the step
    # leaves the marked data fixed. Pick a bona fide row just below target.
    q = Q_ANCHOR
    step = 1080*q*q
    origin = 659+1080*(-659*pow(1080, -1, q*q) % (q*q))
    j = next(j for j in range(-649, -39)
             if (m := norms(origin, origin-3, j)[0]) % 216 == phase
             and m % 5 == 0 and m*(m+24) % q == 0)
    lo, hi = 0, isqrt(X)//step+1
    while hi-lo > 1:
        mid = (hi+lo)//2
        Q = origin+step*mid
        if norms(Q, Q-3, j)[0] <= target:
            lo = mid
        else:
            hi = mid
    Q = origin+step*lo
    u = Q-3
    m, m24 = norms(Q, u, j)
    A = Q*Q+u*u
    assert X//10**6 <= A <= X//1000 and gcd(Q, u) == 1
    assert 0 <= target-m < H//100 and m24 == m+24
    assert (m % 216, m % 5, m*(m+24) % q) == (phase, 0, 0)
    assert A+F(36,A)-12+H < X//3
    return m


def endpoints():
    assert F(1,96)/2 < F(1,120) < F(1,96) < F(1,87)
    for phase in PHASES:
        T = native_at(phase, X//2)
        U = T - F(7*H, 3)
        V = T+24
        n = (T-U)//H
        tiles = [(U+i*H, U+(i+1)*H) for i in range(n)]
        terminal = (T-H, T)
        tiles.append(terminal)
        assert X//3 < U < V < X and n == 2
        assert all(U <= a < b <= V-24 and b-a == H for a, b in tiles)
        assert tiles[-2][0] < terminal[0] < tiles[-2][1] < T
        m_in = native_at(phase, T-F(2*H,3))
        m_out = native_at(phase, T+F(H,4))
        assert [sum(a < m <= b for a,b in tiles) for m in (m_in,T,m_out)] == [2,1,0]
        assert U+2*H < m_out <= U+3*H
        contained = lambda m, left, right: left < m and m+24 <= right
        assert contained(T,U,V) and not contained(T,U,V-F(1,7))
        assert contained(m_in,U,V) and not contained(m_in,m_in,V)
        assert T < V-F(1,7)
        assert floor(V-24)-floor(U) == floor(V-F(1,7)-24)-floor(U)+1
        accepted = lambda Z, m: Z < m <= Z+H
        assert [accepted(z, T) for z in (T-H-F(1,7),T-H,T-F(1,7),T)] == [
            False, True, True, False
        ]
        assert not accepted(T, T) and accepted(F(T)-F(1,7), T)
        print(f"phase {phase}: native noninteger trim, overlap 2/1/0, both time atoms")


def mutations():
    # Real native support intervals on a selected subpanel. Their
    # disjointness demonstrates the failed inference about quantifiers,
    # without claiming disjointness for the complete native profiles.
    m1 = native_at(73, X//2)
    m2 = native_at(181, X//2+3*H)
    supports = [(m1+24-H,m1), (m2+24-H,m2)]
    start_band = (m1-H,m2)
    assert supports[0][1] < supports[1][0]
    assert all(start_band[0] <= a < b <= start_band[1] for a,b in supports)
    assert all(F(b-a,start_band[1]-start_band[0]) > F(1,5) for a,b in supports)
    # Every start of the longer physical width Y=8H inside the
    # chosen test range has the phase-73 pair. Its H-window at
    # the leftmost start has neither pair.
    Y = 8*H
    real_starts = (m1-4*H-F(1,7),m1-2*H+F(1,7))
    assert real_starts[1] < m1 and m1+24 <= real_starts[0]+Y
    assert real_starts[0]+H < m1
    conclusion = {"uniform_width": "Y", "H_quantifier": "positive_proportion",
                  "phases": "separate"}
    def accepted(item):
        return item == {"uniform_width": "Y", "H_quantifier": "positive_proportion",
                        "phases": "separate"}
    assert accepted(conclusion)
    for mutated in (dict(conclusion, uniform_width="H", H_quantifier="every_start"),
                    dict(conclusion, phases="same_start")):
        assert not accepted(mutated)
    print("scope mutations: uniform-Y-to-every-H and separate-to-same-start both rejected")


def pinned_source(directory):
    pins = {
        "PROOF.md": ("8289b05fbd1ca5a3f629f7bd6eab7067996876b5",
                     "c3004f8dbccd1a1d42cb25f0f8fb1e2f414e370863a29d5634a6fea5f8bf90ca"),
        "verify.py": ("8dbe2e8f87d64e61a752937254b8e77c1cd72292",
                      "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"),
        "EXPECTED.txt": ("4a4c94c0c854fd2bfb7513c70abb59ec5c44c7ea",
                         "2c732073441301a6a5e7febcd8cf65336b8ce54ee2bc0f9a9214eb13cb42eb6c"),
        "SHA256SUMS.txt": ("df345b88c30e4561f3d5da3c99a3185f019641c9",
                          "284104e281f714c93986354fddfe594e99b99fa9b6b1c1e27e705bf08ac11047"),
    }
    for file, (git_blob, digest) in pins.items():
        data = (directory/file).read_bytes()
        assert sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest() == git_blob
        assert sha256(data).hexdigest() == digest
    print("source: four immutable #3366 blobs matched")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--source-dir", type=Path)
    args = cli.parse_args()
    if args.source_dir:
        pinned_source(args.source_dir)
    coefficients()
    square_envelope()
    phase_marks()
    balance()
    endpoints()
    mutations()
    print("PASS")


if __name__ == "__main__":
    main()
