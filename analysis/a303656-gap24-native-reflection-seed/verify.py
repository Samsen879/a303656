from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-log-scale-transfer-audit" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native = run_path(str(fixture))
X, H = native["X"], native["H"]
JUMP = 81
N = 1 + JUMP**2
DYAD = tuple(native["DYAD"])
assert DYAD == (41, 53, 61, 73)


@dataclass(frozen=True)
class Hit:
    row: tuple
    norm: int
    anchor: int
    weight: F


def top_line(z0, w0):
    rhs, rem = divmod(6-659*w0+656*z0, 1080)
    assert rem == 0 and gcd(z0, w0) == 1
    a = rhs*pow(w0, -1, z0) % z0
    d, rem = divmod(w0*a-rhs, z0)
    assert rem == 0
    Q, u = 659+1080*a, 656+1080*d
    D = z0*z0+w0*w0
    step = 1080*D
    c = Q*z0+u*w0
    shift = -(c//step)
    return Q+1080*z0*shift, u+1080*w0*shift


def line_rows(z0, w0, Q0, u0, index):
    Q, u = Q0+1080*z0*index, u0+1080*w0*index
    return tuple((Q, u, z0+sign*JUMP*Q, w0+sign*JUMP*u) for sign in (1, -1))


def origin(size, slope):
    step = 1080*prod(DYAD)
    w0 = 2+step*((size//3-2)//step+1)
    while gcd(slope*w0+137-2*slope, w0) != 1:
        w0 += step
    z0 = slope*w0+137-2*slope
    assert size <= z0 <= 2*size and F(size, 4) <= w0 <= F(size, 2)
    assert (z0 % 1080, w0 % 1080) == (137, 2)
    return z0, w0


def paired_hits(z0, w0, anchors, target):
    Q0, u0 = top_line(z0, w0)
    D = z0*z0+w0*w0
    for offset in (0, 24):
        constant = 36*N + D*(D-12+offset)
        discriminant = (2*JUMP*D)**2 - 4*N*constant
        assert discriminant == -4*(D+(-6 if offset == 0 else 6)*N)**2

    def rows(index):
        return line_rows(z0, w0, Q0, u0, index)

    first_norm = native["first_norm"]
    congruence, period = 0, 1
    for side, q in enumerate(anchors):
        assert 1080*N*D*(D-6*N)*(D+6*N) % q != 0
        roots = []
        for offset in (0, 24):
            admissible = [t for t in range(q) if (first_norm(rows(t)[side])+offset) % q == 0]
            assert len(admissible) == 2
            roots.append(admissible)
        assert set(roots[0]).isdisjoint(roots[1])
        congruence = native["crt"](congruence, period, roots[0][0], q)
        period *= q

    def physical_center(index):
        Q,u,_,_ = rows(congruence+period*index)[0]
        return N*(Q*Q+u*u)+D-12

    index = native["previous_index"](physical_center, target)
    center = physical_center(index)
    original_rows = rows(congruence+period*index)
    Q, u, _, _ = original_rows[0]
    A, c = Q*Q+u*u, Q*z0+u*w0
    assert 0 <= target-center < F(H, 1000)
    assert 0 < u < Q and (Q % 1080,u % 1080)==(659,656)
    assert gcd(Q,u) == 1 and X//10**6 < A < X//1000
    assert D*A == c*c+36
    assert 0 < 2*JUMP*c < F(H, 1000)

    hits = []
    for row, sign, phase, q in zip(original_rows, (1,-1), (73,181), anchors):
        Q, u, z, w = row
        m = first_norm(row)
        assert Q*w-u*z == 6 and m == center+sign*2*JUMP*c
        assert m % 216 == phase and m % 5 == 0 and m % q == 0
        assert (Q+w)**2+(u-z)**2 == m+24
        wt = native["optional_weight"](Q, u, q)
        assert wt > 0
        hits.append(Hit(row, m, q, wt))
    return hits


def exact_hit(hit, start):
    Q, u, _, _ = hit.row
    A = Q*Q+u*u
    a0 = A+F(36, A)-12
    on = a0+H <= start and start < hit.norm <= start+H
    disk_count = native["disk_count"]
    assert on == (a0+H <= start and
                  disk_count(hit.row, 0, start+H)-disk_count(hit.row, 0, start) == 1)
    return on


def main():
    Z = F(X, 2) + F(1, 17)
    assert F(X, 3) < Z < X
    scale = H//(10**10 * isqrt(X) * max(DYAD)**2)
    early_origin, late_origin = origin(scale, 3), origin(scale, 4)
    early = paired_hits(*early_origin, DYAD[:2], Z+F(9*H, 40))
    late = paired_hits(*late_origin, DYAD[2:], Z+F(27*H, 40))
    assert early_origin != late_origin

    for h in (*early, *late):
        assert exact_hit(h, Z) and Z < h.norm < h.norm+24 <= Z+H
        m = h.norm
        assert [exact_hit(h, z) for z in (
            m-H-F(1, 7), m-H, m-F(1, 7), m
        )] == [False, True, True, False]
    assert 337 > 3**5 and 600*5 > 3**7  # Thus log log X > 7.
    for a,b in zip(early, late):
        assert a.row[:2] != b.row[:2] and a.anchor != b.anchor
        assert F(H, 3) < b.norm-a.norm < F(H, 2)
        assert a.weight*b.weight > 0
    assert prod(h.weight for h in (*early, *late)) > 0

    # The naive choice (2,2) really lies on a native determinant line,
    # but two opposite translates there cannot have the required phases.
    Q, u = 659,656
    off = [native["first_norm"]((Q, u, 2+s*JUMP*Q, 2+s*JUMP*u)) for s in (1,-1)]
    assert 2*(Q-u) == 6 and (off[0]-off[1]) % 8 == 0
    assert (181-73) % 8 != 0
    print("both native phases and residue 0: signed determinant translates and split roots")
    print("shared real start: actual four middle-band addresses, weights, mates and exact atoms")
    print("negative control: origin (2,2) does not give the phase pair")
    print("PASS")


if __name__ == "__main__":
    main()
