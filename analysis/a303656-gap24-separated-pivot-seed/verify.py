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
DYAD = native["DYAD"]
assert DYAD == [41, 53, 61, 73]


@dataclass(frozen=True)
class OriginLine:
    p: int
    v: int
    pivot_zero: int
    other_zero: int

    @classmethod
    def from_origin(cls, p, v):
        rhs, rem = divmod(3-659*v+656*p, 1080)
        assert rem == 0 and gcd(p, v) == 1
        x = rhs*pow(v, -1, p) % p
        y, rem = divmod(v*x-rhs, p)
        assert rem == 0
        Q, u = 659+1080*x, 656+1080*y
        c = Q*p+u*v
        c_step = 1080*(p*p+v*v)
        shift = -(c//c_step)
        Q, u = Q+1080*p*shift, u+1080*v*shift
        assert 0 <= Q*p+u*v < 1080*(p*p+v*v)
        return cls(p, v, Q, u)

    def row(self, j, index):
        Q = self.pivot_zero+1080*self.p*index
        u = self.other_zero+1080*self.v*index
        return Q,u,2*self.p+j*Q,2*self.v+j*u

    def norm(self, j, index):
        return native["first_norm"](self.row(j, index))

    def anchor_roots(self, j, q):
        first, mate = (
            [t for t in range(q) if (self.norm(j, t)+offset) % q == 0]
            for offset in (0, 24)
        )
        assert set(first).isdisjoint(mate)
        return first, mate


def actual_hit(line, j, anchor, phase, residue, Z):
    N = 1+j*j
    a = line.p**2+line.v**2
    roots = line.anchor_roots(j, anchor)
    assert tuple(map(len, roots)) == (2, 2)
    assert 1080*N*a*(2*a-3*N)*(2*a+3*N) % anchor
    root = roots[0][0]
    step_index = native["previous_index"](lambda t: line.norm(j, root+anchor*t), Z+F(H, 2))
    index = root+anchor*step_index
    Q,u,z,w = row = line.row(j,index)
    c, A = Q*line.p+u*line.v, Q*Q+u*u
    m = line.norm(j,index)
    assert a*A == c*c+9 and Q*line.v-u*line.p == 3 and Q*w-u*z == 6
    assert gcd(Q,u) == 1 and 0 < u < Q and X//10**6 < A < X//1000
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,residue)
    assert Q == F(line.p*c+3*line.v, a) and u == F(line.v*c-3*line.p, a)
    assert m == N*A+4*a-12+4*j*c
    center_form = F(N,a)*(c+F(2*j*a,N))**2 + F(9*N,a)+F(4*a,N)-12
    assert center_form == m
    assert Z+F(2*H, 5) < m <= Z+F(3*H, 5)
    assert m % anchor == 0 and (Q+w)**2+(u-z)**2 == m+24 <= Z+H

    a0 = A+F(36,A)-12
    assert a0+H < m-H-1
    disk = native["disk_count"]
    def active(start):
        hit = a0+H <= start and start < m <= start+H
        assert hit == (a0+H <= start and disk(row, 0, start+H)-disk(row, 0, start) == 1)
        return hit

    assert active(Z)
    assert [active(z0) for z0 in (m-H-F(1,7),m-H,m-F(1,7),m)] == [False,True,True,False]
    weight = native["optional_weight"](Q,u,anchor)
    assert weight > 0
    return Q, u, weight


def main():
    scale = H//(10**10 * isqrt(X) * max(DYAD))
    period = 1080*prod(DYAD)
    v1 = 1+period*((7*scale//25-1)//period+1)
    p1 = 4*v1-3
    k2 = period*(37*scale//(100*period))
    p2,v2 = 3*k2+1,2*k2+1
    assert scale <= p1 <= F(5*scale,4) and F(scale,4) <= v1 <= F(scale,3)
    assert scale <= p2 <= F(5*scale,4) and F(2*scale,3) <= v2 <= F(3*scale,4)
    first = OriginLine.from_origin(p1,v1)
    second = OriginLine.from_origin(p2,v2)
    Z = F(X,2)+F(7,19)
    Q1,u1,w1 = actual_hit(first,46,53,73,0,Z)
    Q2,u2,w2 = actual_hit(second,216,73,181,0,Z)
    _,_,adverse = actual_hit(second,100,61,181,3,Z)
    root_x = isqrt(X)
    assert 120*Q1 > root_x > 190*Q2
    assert 3*u1 < Q1 and 2*u2 > Q2
    assert w1*w2 > 0 and w1*(w2-3*adverse) < w1*w2

    # Native zero discriminant of one mate polynomial and two simple roots of the other.
    assert tuple(map(len, first.anchor_roots(46,41))) == (2,1)

    # A native isotropic origin modulo 41 makes both polynomials affine, not constant.
    q = 41
    omega = next(r for r in range(q) if (r*r+1)%q == 0)
    p = native["crt"](1,1080,omega,q)
    ramified = OriginLine.from_origin(p,1)
    assert (p*p+1)%q == 0
    assert tuple(map(len, ramified.anchor_roots(46,q))) == (1,1)
    residues = [ramified.norm(46,index)%q for index in range(3)]
    assert (residues[2]-2*residues[1]+residues[0])%q == 0
    assert residues[1] != residues[0]

    print("separated native pivots and directions: both positive phase marks on one rational cut")
    print("physical endpoints and mates: exact atoms, separate adverse residue-3 weight")
    print("anchor controls: two simple roots, single double root, and isotropic affine branches")
    print("PASS")


if __name__ == "__main__":
    main()
