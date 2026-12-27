#!/usr/bin/env python3
"""fibrekit — reference definitions for the A303656 wave-4 covering problem (N).

Standard library only (numpy is used if present, for FFT fibre counts).
Every wave-4 computation should either import this module or reproduce its
results on the tests in test_fibrekit.py. Definitions follow the ACP packet
(PR #50 head 4548059, analysis/acp_wave2_2026_11_16/source/acp_packet/REPORT.md §1.1):

  inert prime     p > 3, p = 3 (mod 4)          (so v_2(p-1) = 1)
  h3(p), h5(p)    ord_p 9, ord_p 25              (odd, divide (p-1)/2)
  H_p             max(h3, h5)
  parity class c  (c1, c2) in {0,1}^2;  alpha = c1 + 2a, beta = c2 + 2b
  fibre           F_p^c(z) = {(a,b) in Z/h3 x Z/h5 : 3^c1 9^a + 5^c2 25^b = z mod p}
  weight          w_p^c = max_z |F_p^c(z)| / (h3 h5)  <=  1/H_p
"""
from __future__ import annotations

import math
from functools import lru_cache
from typing import Dict, Iterable, List, Sequence, Tuple

try:  # optional acceleration
    import numpy as _np
except Exception:  # pragma: no cover
    _np = None

CLASSES: Tuple[Tuple[int, int], ...] = ((0, 0), (0, 1), (1, 0), (1, 1))

# ---------------------------------------------------------------- arithmetic

_MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3e24 (bases up to 37)."""
    if n < 2:
        return False
    for q in _MR_BASES:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes_upto(n: int) -> List[int]:
    if n < 2:
        return []
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if sieve[i]]


def _pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    for c in range(1, 200):
        x = y = 2
        d = 1
        f = lambda v: (v * v + c) % n
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise ValueError(f"rho failed on {n}")


def factorize(n: int) -> Dict[int, int]:
    """Prime factorisation (trial division to 10^4, then Pollard rho)."""
    out: Dict[int, int] = {}
    for q in (2, 3, 5):
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
    q = 7
    while q * q <= n and q < 10_000:
        while n % q == 0:
            out[q] = out.get(q, 0) + 1
            n //= q
        q += 2
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = _pollard_rho(m)
        stack += [d, m // d]
    return out


def order(b: int, p: int) -> int:
    """Multiplicative order of b modulo the prime p (b not divisible by p)."""
    m = p - 1
    o = m
    for q in factorize(m):
        while o % q == 0 and pow(b, o // q, p) == 1:
            o //= q
    return o


def oddpart(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def is_inert(p: int) -> bool:
    return p > 3 and p % 4 == 3 and is_prime(p)


def inert_primes(lo: int, hi: int) -> List[int]:
    return [p for p in primes_upto(hi) if p >= max(lo, 7) and p % 4 == 3]


@lru_cache(maxsize=None)
def periods(p: int) -> Tuple[int, int]:
    """(h3, h5) = (ord_p 9, ord_p 25) for an inert prime p."""
    return order(9, p), order(25, p)


def support(p: int) -> Tuple[int, ...]:
    h3, h5 = periods(p)
    return tuple(sorted(set(factorize(h3)) | set(factorize(h5))))


def top_prime(p: int) -> int:
    """Largest prime factor of h3(p) h5(p) (the BBMST-style round index)."""
    return max(support(p))


def top_prime_power(p: int) -> int:
    """Largest prime power exactly dividing h3(p) or h5(p)."""
    h3, h5 = periods(p)
    best = 1
    for h in (h3, h5):
        for q, e in factorize(h).items():
            best = max(best, q ** e)
    return best


# ------------------------------------------------------------------- fibres

def _coset(base: int, g: int, h: int, p: int) -> List[int]:
    out, x = [], base % p
    for _ in range(h):
        out.append(x)
        x = x * g % p
    return out


def fibre_counts(p: int, c: Tuple[int, int]) -> List[int]:
    """counts[z] = |F_p^c(z)| for z in F_p (exact)."""
    h3, h5 = periods(p)
    A = _coset(pow(3, c[0], p), 9, h3, p)
    B = _coset(pow(5, c[1], p), 25, h5, p)
    if _np is not None and h3 * h5 > 4 * p:
        va = _np.zeros(p)
        vb = _np.zeros(p)
        va[A] = 1
        vb[B] = 1
        conv = _np.fft.irfft(_np.fft.rfft(va) * _np.fft.rfft(vb), p)
        return [int(round(v)) for v in conv]
    counts = [0] * p
    for x in A:
        for y in B:
            counts[(x + y) % p] += 1
    return counts


def weight(p: int, c: Tuple[int, int]) -> float:
    h3, h5 = periods(p)
    return max(fibre_counts(p, c)) / (h3 * h5)


def fibre(p: int, c: Tuple[int, int], z: int) -> List[Tuple[int, int]]:
    """The points (a mod h3, b mod h5) of F_p^c(z)."""
    h3, h5 = periods(p)
    pos5 = {}
    y = pow(5, c[1], p)
    for b in range(h5):
        pos5[y] = b
        y = y * 25 % p
    out, x = [], pow(3, c[0], p)
    for a in range(h3):
        b = pos5.get((z - x) % p)
        if b is not None:
            out.append((a, b))
        x = x * 9 % p
    return out


def uncovered(c: Tuple[int, int], targets: Dict[int, int], limit: int = 5_000_000) -> int:
    """Exact number of uncovered points of Z/N3 x Z/N5 (refuses huge tori)."""
    N3 = N5 = 1
    for p in targets:
        h3, h5 = periods(p)
        N3 = N3 * h3 // math.gcd(N3, h3)
        N5 = N5 * h5 // math.gcd(N5, h5)
    if N3 * N5 > limit:
        raise ValueError(f"torus {N3}x{N5} too large for the reference checker")
    pts = {p: set(fibre(p, c, z)) for p, z in targets.items()}
    per = {p: periods(p) for p in targets}
    bad = 0
    for a in range(N3):
        for b in range(N5):
            if not any((a % per[p][0], b % per[p][1]) in pts[p] for p in targets):
                bad += 1
    return bad


def slice_count(p: int, c: Tuple[int, int], z: int, ell: int,
                a0: int, b0: int) -> Tuple[int, int, int]:
    """Trace of F_p^c(z) on the ell-primary slice through (a0, b0).

    Let e = v_ell(h3), f = v_ell(h5). Fix the ell'-parts of (a, b) to those of
    (a0, b0) and let the ell-parts vary: a = a0 + (h3/ell^e) s, b = b0 + (h5/ell^f) t.
    Returns (N, e, f) where N = #{(s mod ell^e, t mod ell^f) on the fibre};
    N/ell^(e+f) is the relative trace tau_p on that slice (wave-4 lane A).
    """
    h3, h5 = periods(p)
    e = f = 0
    while h3 % ell ** (e + 1) == 0:
        e += 1
    while h5 % ell ** (f + 1) == 0:
        f += 1
    pts = set(fibre(p, c, z))
    sa, sb = h3 // ell ** e, h5 // ell ** f
    n = sum(1 for s in range(ell ** e) for t in range(ell ** f)
            if ((a0 + sa * s) % h3, (b0 + sb * t) % h5) in pts)
    return n, e, f


def reciprocal_sum(primes: Iterable[int]) -> float:
    return math.fsum(1.0 / p for p in primes)


if __name__ == "__main__":  # tiny demo
    for p in (7, 11, 19, 31, 43):
        print(p, periods(p), support(p), [round(weight(p, c), 4) for c in CLASSES])
