from fractions import Fraction as F
from math import gcd, isqrt
from hashlib import sha256
from pathlib import Path
import sys

if len(sys.argv) > 1:
    root = Path(sys.argv[1])
    sources = {
        "wave392-input/PROOF.md":
            "77264227c9329a4e74d894a15e4d10297cccd49471730bacaa29b321fa80d1ab",
        "wave394-input/PROOF.md":
            "1a758f165e1f303b96a1fc613026b8a3480cfb136b2e85a2a891c8251b783bfa",
        "wave391-input/PROOF.md":
            "87c41f9f5ef0e8611a46dc84d09ff1f529984b7da45557e25a4872fe48d7c7a8",
        "a303656-codex-audit/updates/wave-273/sources/2276/O4_round4_proof.md":
            "826870b57d485686f15f59ce73e39c9add15a55005a757398e21a9fe44a26775",
    }
    for rel, digest in sources.items():
        assert sha256((root / rel).read_bytes()).hexdigest() == digest
    print("four local pinned inputs match their exact SHA-256 values")

def cutoff(T, D):
    p, q = T.numerator, T.denominator
    return min(isqrt(p*p//(q*q*D)), isqrt(isqrt(p*p*D//(q*q))))

bases = [b for b in range(1, 109) if 108 % b == 0]
assert len(bases) == 12
for T in (F(17, 16), F(4), F(35, 2), F(24)):
    p, q = T.numerator, T.denominator
    assert cutoff(T, 1) == isqrt(p//q)
    for D in range(1, int(T*T)+3):
        K = cutoff(T, D)
        assert K*K*D*q*q <= p*p and K**4*q*q <= p*p*D
        assert (K+1)**2*D*q*q > p*p or (K+1)**4*q*q > p*p*D
        assert (K > 0) == (D <= T*T)
        for b in bases:
            actual = [k for k in range(1, int(T)+2)
                      if gcd(k, b*D) == 1 and k*k*D*q*q <= p*p
                      and k**4*q*q <= p*p*D]
            assert actual == [k for k in range(1, K+1) if gcd(k, b*D) == 1]
            assert all(F(k, b*D) <= T for k in actual)
print("exact curved floors, D=1, both boundaries, and all twelve b PASS")

d1, u1, d2, u2 = F(1, 8), F(1, 80), F(1, 40), F(1, 25)
assert (d1+2*u1, 4*u1-d1) == (F(3, 20), -F(3, 40))
assert (d2+2*u2, 4*u2-d2) == (F(21, 200), F(27, 200))
assert max(d1+2*u1, 4*u1-d1, d2+2*u2, 4*u2-d2) < F(1, 6)
assert d1 > F(1, 12) > F(1, 20) and u2 > F(1, 30) and u2 > d2
assert F(2, 30)+F(1, 12) == 3*F(1, 20) == F(3, 20) < F(1, 6)
assert F(4, 30) < F(1, 6)

beta = F(1, 90)
for scale, count, j in ((F(1, 96), 12, 0), (F(1, 120), 3, 0),
                         (F(11, 1000), 12, 0), (F(13, 2625), 7, 1),
                         (F(1, 108), 6, 0)):
    assert beta/2**(j+1) < scale < beta/2**j
    assert count <= 12+2*j
assert 12*F(1, 96) == d1 and 3*F(1, 120) == d2
assert 12*F(11, 1000)+7*F(13, 2625) == F(1, 6)
assert 6*F(1, 108) == F(1, 18)
assert max(d1, d2, F(1, 6), F(1, 18)) < 29*beta
assert gcd(7, 108) == 1 and 7 % 4 == 3
print("both heterogeneous pairs, rectangle containments and Brun bin choices PASS")

assert (F(7, 12)+F(1, 12), 30-32) == (F(2, 3), -2)
assert (F(1, 3)+F(1, 12), 4-32) == (F(5, 12), -28)
assert (F(7, 12)+F(1, 12), 29-64//2) == (F(2, 3), -3)
assert 29-62//2 == -2 and -62 > -64
assert (F(7, 12)+F(3, 2)*F(1, 18), 29-F(3, 2)*21) == (F(2, 3), -F(5, 2))
assert -3*21 > -64
print("strict logarithmic saving and both prior log-edge noncontainments PASS")

