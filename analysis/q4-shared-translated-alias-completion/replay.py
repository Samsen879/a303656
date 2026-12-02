#!/usr/bin/env python3
"""Exact fixed-d=65 controls. Python standard library only."""
from fractions import Fraction as F
from itertools import count
from math import gcd, isqrt

G = 216 * 65
L = 4 * G
J = G * ((10**60 + G - 1) // G)
LEVELS = (-10**34, 0, 10**34)


def root(value, degree):
    low, high = 0, 1 << ((value.bit_length() + degree - 1) // degree)
    while high - low > 1:
        mid = (low + high) // 2
        if mid**degree <= value:
            low = mid
        else:
            high = mid
    return low


def magnitude2(z):
    return z[0]**2 + z[1]**2


def product(z, w):
    return z[0]*w[0] - z[1]*w[1], z[0]*w[1] + z[1]*w[0]


def add_scaled(z, w, scale):
    return z[0] + scale*w[0], z[1] + scale*w[1]


def distance_to_integer(x):
    return abs(x - (x + F(1, 2)).__floor__())


def gate(a, B, C, phase):
    assert gcd(a, B) == 1 and (4 + B*C) % a == 0
    E = (4 + B*C) // a
    assert C % 4 == E % 4 == 0
    height = 9*(a*a + B*B) + (C*C + E*E)//4 - 12
    return height % 216 == phase and height*(height+24) % 65 == 0


def dual(a, B, C, A):
    flip = a
    while (common := gcd(flip, 2*A*L)) > 1:
        flip //= common
    keep = a*L // flip
    if flip == 1:
        return B % (a*L), C % (a*L)
    inverse = pow(keep, -1, flip)

    def restore(old, new):
        return (old + keep*((new-old)*inverse % flip)) % (a*L)

    Bs = restore(B, -4*pow(A*B, -1, flip))
    Cs = restore(C, -4*pow(Bs, -1, flip))
    return Bs, Cs


def check_local(a, b, c, e, phase, A, g):
    assert gcd(a, L) == g and (c//4) % 2 == 1
    # Physical and reflected seed, with the entire same-phase orbit.
    for B, C in ((b, c), (-b, -c)):
        for j in range(32):
            assert gate(a, B+j*a*L//32, C+j*a*L//8, phase)
        assert not gate(a, B+a*L//32, C, phase)
        assert gate(a, B+a*L//32, C, 254-phase)
    assert not gate(a, b, c+4*a, phase)
    Bs, Cs = dual(a, b, c, A)
    Es = (4+Bs*Cs)//a
    assert (Bs-b) % a and gate(a, Bs, Cs, phase)
    assert all((x-y) % L == 0 for x,y in ((Bs,b), (Cs,c), (Es,e)))
    assert (Cs+A*Bs-c-A*b) % (a*L) == 0
    assert dual(a, Bs, Cs, A) == (b % (a*L), c % (a*L))

    # Non-L class h' = gL/5 (mod gL). The only nonconstant local
    # component of the shared additive character is at 5.
    bins = [0]*5
    for B in range(5):
        for C in range(5):
            E = (4+B*C)*pow(a, -1, 5) % 5
            m = 9*(a*a+B*B) + (C*C+E*E)*pow(4, -1, 5)-12
            if m*(m+24) % 5 == 0:
                bins[(C+A*B) % 5] += 1
    assert sum(bins) == 15 and len(set(bins)) > 1
    # The actual physical fiber has a nonempty proper set of roots at 5.
    roots = []
    for k in range(5):
        C, E = c+4*k*a, e+4*k*b
        m = 9*(a*a+b*b)+(C*C+E*E)//4-12
        if m*(m+24) % 5 == 0:
            roots.append(k)
    assert 0 in roots and len(roots) < 5


def replay(phase, residue, g, n, m, U, p, P, N):
    lam_min = J**20 // (10**8*p*U[0])
    r0 = -(n*U[0]+m*U[1])*pow(N, -1, P) % P
    base = r0+P*((residue-r0) % G)
    lam0 = lam_min+(base-lam_min) % (P*G)

    def rows(j):
        W = add_scaled((n,m), U, lam0+j*P*G)
        q = P*magnitude2(W)
        result = []
        for sign in (1,-1):
            a,b = product((p,sign), W)
            num = product((p,sign), add_scaled(U,W,-sign*p*N))
            assert all(x % P == 0 for x in num)
            c,e = (4*x//P for x in num)
            height = 9*q + (c*c+e*e)//4 - 12
            assert a*e-b*c == 4 and a*a+b*b == q and gate(a,b,c,phase)
            assert (3*a-e//2)**2 + (3*b+c//2)**2 == height
            assert (3*a+e//2)**2 + (3*b-c//2)**2 == height+24
            result.append((a,b,c,e,height))
        return q,result

    data = {j:rows(j) for j in LEVELS}
    q0,bases = data[0]
    m0,m1 = (r[-1] for r in bases)
    x = root(24*q0,3)
    X,H = x**3,x**2
    assert 0 < m1-m0 < H and 13**2000 <= X < 17**2000
    T = root(X**19,20)
    qL,qC,qR = q0-3*T//10**5,q0-2*T//10**5,q0-T//10**5
    scale = 1 << (4*X.bit_length())
    guard = L*root(X,6)

    def depths(q,Y):
        depth = F(Y)-9*q+12-F(4,q)
        assert depth > 0
        assert 2**20*X**19 < (100*depth)**20 < 6**20*X**19
        rad = 4*depth/q
        t = isqrt(rad.numerator*scale**2//rad.denominator)
        return depth,F(t,scale),F(t+1,scale)

    def slopes(a,b,Y):
        q = a*a+b*b
        depth,lo,hi = depths(q,Y)
        numerator = 4*a*b*((9-F(4,q*q))/q+depth/(q*q))
        gamma = F(4,q)-F(8*b*b,q*q)
        return numerator/hi,numerator/lo,gamma

    a = bases[0][0]
    slope = slopes(a,isqrt(qC-a*a),m0)[0].__floor__()
    D0 = slope+(5-slope)%10
    alpha = 2*sum(F(b,a) for a,b,*_ in bases)
    D = max((D0,D0+30),key=lambda v:distance_to_integer(v*alpha))
    assert D % 10 == 5 and distance_to_integer(D*alpha) > F(1,8)

    M = g*L
    frequency_specs = ((L,0),(L,L//8),(M,M//5))
    frequencies = []
    for modulus,resid in frequency_specs:
        h = next(modulus*k+resid for k in count(3*L*root(X,5)//(4*modulus))
                 if all(gcd(a,(modulus*k+resid)*D)**20 < X
                        for _,rs in data.values() for a,*_ in rs))
        assert h % 4 == 0 and L**5*X < (2*h)**5 < (2*L)**5*X
        frequencies.append(h)
    assert frequencies[0] % L == 0
    assert frequencies[1] % L == L//8 and frequencies[1] % 32 != 0
    assert frequencies[2] % L != 0 and frequencies[2] % 32 == 0

    delta = F(8*p*N,P)
    for j,(q,rs) in data.items():
        assert X < 32*q <= 2*X and qR < q
        assert F((rs[1][0]*rs[1][2]+rs[1][1]*rs[1][3])
                 -(rs[0][0]*rs[0][2]+rs[0][1]*rs[0][3]),q) == delta
        for i,(a,b,c,e,height) in enumerate(rs):
            check_local(a,b,c,e,phase,(-1 if i==0 else 1)*D,g)
            for Z,atoms in ((m0-H,(1,0)),(m1-H,(0,1)),(m0,(-1,0)),
                            (m1,(0,-1)),(F(m0)-F(1,3),(0,0))):
                assert X <= 3*Z and Z+H <= X
                assert tuple(int(m==Z+H)-int(m==Z) for *_,m in rs) == (
                    atoms if j==0 else (0,0))
                _,lo0,hi0 = depths(q,Z)
                _,lo1,hi1 = depths(q,Z+H)
                err = max(abs(lo0+lo1-delta),abs(hi0+hi1-delta))
                assert (100*err)**5*X < 1
                for Y in (Z,Z+H):
                    bL,bR = isqrt(qL-a*a),isqrt(qR-a*a)
                    assert X < 32*(a*a+bL*bL) < 32*(a*a+bR*bR) < 32*q
                    _,high,gl = slopes(a,bL,Y)
                    low,_,gr = slopes(a,bR,Y)
                    for h in frequencies:
                        assert h*(D-high-abs(gl)) > guard
                        assert h*(low-D-abs(gr)) > guard
    for a,b,c,e,height in bases:
        # The 2-adic phase forces each original physical lift index even.
        assert all(k%2==0 for k in range(8) if gate(a,b,c+4*k*a,phase))
    # Fixed residue mod g leaves a complete L-cycle. The transform is
    # nonzero at h=0 (mod L) and has exact uniform multiplicities otherwise.
    for h in frequencies:
        bins = [0]*L
        for j in range(L):
            bins[h*j % L] += 1
        assert (sum(bool(n) for n in bins)==1) == (h%L==0)
    print(f"phase {phase}: 32-orbits, dual, three h classes, hard q and literal ends passed")


def main():
    n,m = 1,0
    for _ in range(107):
        n,m = 2*n+3*m,n+2*m
    U = 3*n+3*m,n+3*m
    assert n*U[1]-m*U[0] == 1
    N = magnitude2(U)
    p = J*N
    P = p*p+1
    for phase,res,g in ((73,57,2),(181,3,4)):
        replay(phase,res,g,n,m,U,p,P,N)
    assert F(1,5)+F(3,4)-1 == -F(1,20)
    assert F(1,5)+F(1,2)-1 == -F(3,10)


if __name__ == "__main__":
    main()

