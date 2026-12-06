#!/usr/bin/env python3
"""Independent exact near-resonance fixtures for the pinned stationarity proof."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
import sys

PIN = "7eb92c80ea84ff39939da3ba4593742d7385c513b1ac85fa532e8c2fb26d13c5"
E, A, B, C = 1080, 6481, 1080, 229
D = A*A+B*B


def crt(residue, step, value, modulus):
    return (residue+step*((value-residue)*pow(step,-1,modulus)%modulus),
            step*modulus)


def top(y, rotation):
    x = 3*y-C
    return A*x-rotation*B*y, A*y+rotation*B*x


def parameter_near(target, progression):
    residue, step = progression
    # D*((3*y-C)^2+y^2) <= target iff (10*y-3*C)^2 <= 10*target/D-C^2.
    boundary = (3*C+isqrt(10*target//D-C*C))//10
    y = boundary-(boundary-residue)%step
    norm = lambda t: D*((3*t-C)**2+t*t)
    assert norm(y) <= target < norm(y+step)
    return y


def literal_mark(pivot, small, anchor, phase):
    # Solve the actual determinant line and intersect its two independent
    # residue conditions by CRT on its integer shift.
    z = -6*pow(small,-1,pivot)%pivot
    w, remainder = divmod(6+small*z,pivot)
    assert remainder == 0

    def norm(k):
        return pivot*pivot+small*small+(z+k*pivot)**2+(w+k*small)**2-12

    phase_shifts = [k for k in range(E) if (norm(k)%216,norm(k)%5)==(phase,3)]
    anchor_shifts = [k for k in range(anchor) if norm(k)*(norm(k)+24)%anchor==0]
    assert phase_shifts and anchor_shifts
    k,_ = crt(phase_shifts[0],E,anchor_shifts[-1],anchor)
    bottom, companion = z+k*pivot, w+k*small
    m = norm(k)
    assert pivot*companion-small*bottom==6
    assert m==(pivot-companion)**2+(small+bottom)**2
    assert m+24==(pivot+companion)**2+(small-bottom)**2
    assert (m%216,m%5,m*(m+24)%anchor)==(phase,3,0)


def fixture(scale):
    # Fixed b=1/144 and Brun exponent beta=1/96, both independent of scale.
    X,H,delta = scale**288,scale**192,scale**252
    progression = crt(656,E,1,C)
    progression = crt(*progression,0,D)
    y = parameter_near(X//16000,progression)
    qtop,small = top(y,1)
    a = qtop*qtop+small*small
    yp = parameter_near(a+H//2,progression)
    ptop,other = top(yp,-1)
    ap = ptop*ptop+other*other
    assert X//20000 < a < ap < X//10000
    assert F(49,100)*H < ap-a <= F(1,2)*H
    for Q,u in ((qtop,small),(ptop,other)):
        assert 0 < u < Q and gcd(Q,u)==1
        assert (Q%E,u%E)==(659,656)
    d = gcd(qtop,ptop)
    assert (ptop-qtop)**48 > X**7 and d < 10*scale**48
    anchors = [p for p in range(scale**2,2*scale**2)
               if p%4==1 and (qtop*ptop)%p
               and all(p%divisor for divisor in range(2,isqrt(p)+1))]
    q,qp = anchors[:2]
    assert q != qp and qp < scale**3
    for phase in (73,181):
        literal_mark(qtop,small,q,phase)
        literal_mark(ptop,other,qp,phase)

    r = pow(qp,-1,q)
    rp = (r*qp-1)//q
    k = next(k for k in range(scale**96,scale**96+7)
             if (q*k+r)%(qtop//d) and (qp*k+rp)%(ptop//d))
    h,hp = q*k+r,qp*k+rp
    assert h%q and hp%qp and F(h,q)-F(hp,qp)==F(1,q*qp)
    assert all(F(60,scale**48) < xi < F(200,scale**48)
               for xi in (F(h,q*qtop),F(hp,qp*ptop)))
    assert scale**7 > 288*scale  # Delta/X^(17/20) dominates log log X.
    ends = (F(X,2)+F(2,11), F(X,2)+F(2,11)+delta)
    assert X < 3*ends[0] and ends[1] < X
    ratio_squared = F(a,ap)*F(hp*q,h*qp)**2
    center,centerp = a+F(36,a)-12,ap+F(36,ap)-12
    for i in (0,1):
        for ip in (0,1):
            s = centerp-center+(i-ip)*H
            assert F(H,3) < abs(s) < 2*H
            for Z in ends:
                t = Z-center+i*H
                tp = Z-centerp+ip*H
                assert t>F(X,3) and tp>F(X,3)
                # Exact rational enclosure: the first individual derivative
                # is <1/(4H), and |1-sqrt(v)| <= |1-v| for v>=0.
                assert F(h*h,(2*E*q)**2*a)*H*H/t < F(1,16)
                assert abs(1-ratio_squared*t/tp) < F(16384*H,X)
            # The positive linear denominator makes this linear-fractional
            # ratio monotone, so its deviation is bounded at the ends of J.
    assert F(4096*delta,X) < F(1,10**20)
    return X.bit_length(), (q,qp), d


if __name__ == "__main__":
    if len(sys.argv)>1:
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==PIN
    for scale in (7,11,17,23):
        size,anchors,d = fixture(scale)
        print(f"{size} bits, anchors {anchors}, gcd {d}: both phases, four offsets")
    print("PASS: growing complementary opposite-sign near-resonance")
