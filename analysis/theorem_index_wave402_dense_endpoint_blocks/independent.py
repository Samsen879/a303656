#!/usr/bin/env python3
"""Independent exact finite controls for the #3026/#3029 endpoint packets."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

X, H, P = 2**960, 2**640, 32
PRIMES = tuple(
    p for p in range(P, 2*P+1) if p%4 == 1
    and all(p%k for k in range(2, isqrt(p)+1))
)
PAIRS = tuple(combinations(PRIMES, 2))
PHASES = (73, 181)


def ceil(x):
    return -((-x)//1)


def native_row():
    modulus = prod(PRIMES)
    s_sum = 0
    for index, p in enumerate(PRIMES):
        local = next(i for i in range(1, p) if i*i%p == p-1)
        if index % 2:
            local = -local
        c = modulus//p
        s_sum += local*c*pow(c, -1, p)
    r = (s_sum-19)*pow(432, -1, modulus) % modulus
    m = (5*isqrt(X)//9-11)//216
    m = r + modulus*((m-r)//modulus)
    s, t = 11+216*m, 8+216*m
    assert gcd(s, t) == 1 and 2*(s-t) == 6
    return s, t


s, t = native_row()
A = s*s+t*t
dot = 2*(s+t)
x = Q(dot, A)
a0 = A + Q(36, A) - 12
m0 = A-4
assert (m0 % 216, m0 % prod(PRIMES)) == (181, 0)
assert 9*A == (3*s)**2+(3*t)**2  # keep A as the literal unscaled value
assert X//2 < A < 2*X//3
assert Q(m0) == a0+A*x*x


def m(j):
    return A*j*j+2*dot*j+m0


@cache
def phase_shifts(phase):
    return [j for j in range(108) if m(j)%216 == phase]


@cache
def marks(phase, D):
    leading, linear, constant = A%D, 2*dot%D, m0%D
    out = []
    for a in phase_shifts(phase):
        for j in range(a, 108*D, 108):
            val = ((leading*j+linear)*j+constant)%D
            if val*(val+24)%D == 0:
                out.append(j)
    return tuple(out)


def nearest(residue, period, center):
    return residue + period*(ceil((center-residue)/period-Q(1, 2)))


def window(total):
    gap = Q(H,A)/total
    F0, F1 = (total-gap)/2, (total+gap)/2
    Z = a0+A*F0*F0
    assert 0 < F0 < F1 and Q(X,3) <= Z <= X
    assert a0+A*F1*F1 == Z+H
    return Z, F0, F1


def gate_count(p):
    return sum(m(j)*(m(j)+24)%p == 0 for j in range(p))


ROOTS = {p: gate_count(p) for p in PRIMES}
assert all(1 <= v <= 4 for v in ROOTS.values())


def lies_in_nearest_cell(j, period, center):
    return center-Q(period,2) <= j < center+Q(period,2)


def packet(endpoint, radius):
    totals = Counter()
    far_ratio = 0
    for phase in PHASES:
        assert phase_shifts(phase)
        for sign in (-1, 1):
            center = -x+sign*radius
            pooled = defaultdict(Q)
            for p,q in PAIRS:
                D = p*q
                original = marks(phase, D)
                for ell in (1,p,q,D):
                    d = D//ell
                    period = 108*d
                    fibres = Counter(r%period for r in original)
                    root_product = prod(ROOTS[r] for r in (p,q) if ell%r == 0)
                    assert fibres == {r:root_product for r in marks(phase, d)}
                    for r, count in fibres.items():
                        j = nearest(r, period, center)
                        assert lies_in_nearest_cell(j, period, center)
                        v = m(j)
                        delta = abs(j-center)
                        c, b = 2+s*j, 2+t*j
                        assert (s-b)**2+(t+c)**2 == v
                        assert (s+b)**2+(t-c)**2 == v+24
                        assert v>0 and v%216==phase and v*(v+24)%d==0
                        assert abs(v-endpoint) <= A*(2*radius*delta+delta*delta)
                        if delta<=1:
                            totals["near"] += count
                        else:
                            totals["far"] += count
                            far_ratio = max(far_ratio, abs(v-endpoint)//X)
                        pooled[j] += Q(count,ell)
            for j, value in pooled.items():
                v = m(j)
                live = {p for p in PRIMES if v*(v+24)%p==0}
                two = sum(lies_in_nearest_cell(j, 108*p*q, center) for p,q in combinations(live,2))
                one = sum(Q(ROOTS[q],q) for p in live for q in PRIMES if q!=p
                          and lies_in_nearest_cell(j,108*p,center))
                zero = sum(Q(ROOTS[p]*ROOTS[q],p*q) for p,q in PAIRS) if (
                    lies_in_nearest_cell(j,108,center)) else 0
                assert value == two+one+zero
                S = sum(Q(1,p) for p in PRIMES)
                assert value <= len(live)*(len(live)-1)//2+4*len(live)*S+8*S*S
            shared = sum((1+Q(ROOTS[p],p))*(1+Q(ROOTS[q],q)) for p,q in PAIRS)
            if phase == 181:
                assert pooled[0] == shared
    return totals["near"], totals["far"], far_ratio


def bands(turn, bulk):
    Z, turning0, turning1 = turn
    assert Z-H < a0 < Z and Q(A,H) >= Q(2**155,2)**2
    start, bulk0, bulk1 = bulk
    assert a0 <= start-H
    # Exact power scale N^4=2^1285, B lies between 2^637 and 2^638.
    # At logarithmic B=H/loglog X, B <= H/4 also retains the control N=2^320.
    for radius in (bulk0,bulk1):
        R = A*radius**2
        assert (16*A*R)**2 > (16*2**1285) * (2**638)**4
        assert 16*A*R > (2*2**320)**2 * (H//4)**2
    for p,q in PAIRS:
        D=p*q
        xi_t=2**155+Q(1,D)
        xi_b=2**322+Q(1,D)
        assert 2**155 <= xi_t < 2**156 and 0 < xi_t*turning1 < Q(1,4)
        assert 2**1285 <= xi_b**4 < 16*2**1285
        assert (xi_b*(bulk1-bulk0)).denominator!=1
        assert (xi_b*(bulk1+bulk0)-Q(1,2)).denominator!=1
        assert (108*D*xi_b).denominator==1
        assert (108*p*xi_b).denominator!=1 and (108*q*xi_b).denominator!=1


def optional_and_atoms():
    D=prod(PAIRS[1])
    f=13
    for phase in PHASES:
        j0=marks(phase,D)[0]
        direct = [j for j in (j0+108*D*u for u in range(f)) if m(j)*(m(j)+24)%f==0]
        assert len(direct)==gate_count(f)
        assert Q(1,108*D)-Q(f+1,2*f-1)*sum(Q(1,108*D*f) for _ in direct) == (
            Q(1,108*D)*(1-Q(f+1,2*f-1)*Q(gate_count(f),f)))
        residues=[]
        for a in phase_shifts(phase):
            for j in range(a,108*D,108):
                M=185*j*j+76*j+181
                if M*(M+24)%D==0:
                    residues.append(j)
        assert residues
        t0=isqrt(X//370)
        j=t0-(t0-residues[0])%(108*D)
        M=185*j*j+76*j+181
        assert M%216==phase and M*(M+24)%D==0
        assert Q(X,3)<M-H<M<M+H<X
        radius_square=(Q(M)-(185+Q(36,185)-12))/185
        assert radius_square==(Q(38,185)+j)**2
        assert int(M<=M)-int(M<=M-H)==1 and int(M<=M+H)-int(M<=M)==0
        assert not M<=M-Q(1,3)


def far_survivor(start,radius):
    p,q=PAIRS[-1]
    D=p*q
    S=s+t
    r=next(j for j in marks(181,D) if j%108==0 and (j+S)%D==0)
    j=nearest(r,108*D,-x+radius)
    assert (j*j+1)%D==0 and j*j>=D-1 and m(j)%D==0
    assert m(j)%216==181 and m(j)-start>100*X
    return D,j,(m(j)-start)//X


def main():
    turn=window(Q(3,2**160))
    bulk=window(Q(1))
    bands(turn,bulk)
    optional_and_atoms()
    for name,(Z,F0,F1) in (("turn",turn),("bulk",bulk)):
        for k,rad in enumerate((F0,F1)):
            print(name,"endpoint",k,"near and far lift counts and max floor displacement/X",
                  packet(Z+k*H,rad))
    print("different split block",PRIMES,"root counts",ROOTS)
    print("exact far survivor",far_survivor(bulk[0],bulk[1]))
    print("PASS both phases, endpoint cells, reduced characters, signed optional and literal atom controls")


if __name__=="__main__":
    main()
