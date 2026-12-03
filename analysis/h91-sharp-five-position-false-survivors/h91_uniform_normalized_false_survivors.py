#!/usr/bin/env python3
"""Uniform supply of six-row false survivors on a literal original H91 clock.

Let t=a+B*u, a=1175107921, B=36516630239, u>=0. This is the parent
of the earlier clipped three-point cell. Put P=10079,q=1439.
The P-depth is exactly two off u=3543 mod P, the q-depth is
exactly one off u=596 mod q. This holds for every nonnegative u:
the steps gamma^(SB) have exact coefficient depths two and one,
and a nonzero first W slope at each. The 161263 read is a unit on
the entire progression. Call u certified if it avoids those two
digits and passes the four remaining original rows at the specified
finite odd caps. Such a t passes all six but has no bounded norm
solution. Indeed U=11R+2A and D can be divided by P in the original
positive norm equation, since 11 is nonsquare mod P. This preserves
P*(U/P)=2A+22 mod 88 and 2A<P*(U/P)<=1000Z^2+128. The resulting
right side 100W/P^2 has odd q-depth, impossible for the nonsplit
form x^2-11y^2 at q. The old positive and negative gates are intact.

Short-window theorem: the L-root projections in u are 308,596 mod
761 and the three old 197-reader projections are 11,80,119,135,192
mod 197. Their minimum cyclic gaps are 288 and 16. Hence in five
consecutive u each of these two groups, and each forbidden lift
digit, can remove at most one point. Every such block has a point
with exact P-depth two, q-depth one, and all other five six-row
depths zero. Thus every interval of 5*B integers t>=0 contains a
certified t. An exact four-consecutive-u gap below proves the five
bound sharp for this specified certified class, for any positive
finite odd caps. No conclusion about norm existence at the gaps.

Long-window theorem: pull back the four archived pass factors by
the affine clock, preserving their finite periods. The three 197
hit indicators are mutually exclusive, so their union is their
sum. Multiply those two pass blocks by the two digit exclusions.
Their full-period mass in u is
  rho=(1-mu_L)*(1-mu_A-mu_B-mu_C)*(1-1/P)*(1-1/q).
The conditional endpoint envelope at 197 applies to this exact
signed CRT expansion. For length n it gives
  count >= ceil(n*rho + min_r (lo[r+n]-hi[r])/M),
with r indices modulo 197 and M the modulus in u. No full-period
average is substituted for a clipped window count. The short bound
floor(n/5) can also be used. All density statements are proportions
of this finite exact test, not estimates for the original norm set.
"""
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
from runpy import run_path


a,B,P,q = 1175107921,36516630239,10079,1439
ROWS = ((1523,761,(92,341)),(3547,197,(88,166)),(13003,197,(90,164)),
        (66587,13*197,(1725,)))


def pin(name, expected):
    path = Path(__file__).with_name(name+'.py')
    assert sha256(path.read_bytes()).hexdigest() == expected
    return run_path(str(path),run_name=name)


def phase(r,m):
    return (r-a)*pow(B,-1,m)%m


def affine_guard(src,p,e):
    assert src['prime'](p) and pow(11,(p-1)//2,p) == p-1
    m = p**(e+1)
    x,z = src['pell'](src['S']*B,m)
    assert x == 1 and z%p**e == 0 and z//p**e
    c,d = src['read'](a,p,e+1),src['read'](a+B,p,e+1)
    assert c%p**e == d%p**e == 0 and c
    slope = (d-c)//p**e%p
    assert slope
    return (-c//p**e)*pow(slope,-1,p)%p,slope


def cyclic_gap(labels,m):
    r = sorted(labels)
    return min(b-a for a,b in zip(r,r[1:]+[r[0]+m]))


def gap_controls(src,bad_p,bad_q):
    L = tuple(phase(r,761) for r in (92,341))
    shared = [phase(r,d)%197 for _,d,roots in ROWS[1:] for r in roots]
    assert sorted(L) == [308,596] and sorted(shared) == [11,80,119,135,192]
    assert cyclic_gap(L,761) == 288 and cyclic_gap(shared,197) == 16
    crt = (0,1)
    for r,m in ((bad_p,P),(bad_q-1,q),(phase(92,761*1523)-2,761*1523),
                (phase(88,197*3547)-3,197*3547)):
        crt = src['join'](crt,(r%m,m))
    assert crt == (9305238331747107675,11746005879080656637)
    expected = ((2,1,0,0,0,0,0),(3,1,0,0,0,0,0),(2,2,0,0,0,0,0),
                (2,1,1,0,0,0,0),(2,1,0,1,0,0,0),(2,1,0,0,0,0,0))
    for j,depths in zip(range(-1,5),expected):
        u = crt[0]+j
        real = tuple(src['v_unit'](a+B*u,p)[0] for p in (P,q,1523,3547,13003,66587,161263))
        assert real == depths
        print('native gap control u and depths:',u,real)
    return crt[0]


def table(src,old,win,cap,bad_p,bad_q):
    # Each individual pass factor has constant 1; the 197 group
    # keeps one such constant and all three signed shell differences.
    unit = {(0,0,1):1}
    rows = []
    for p,d,roots in ROWS:
        terms = old['row'](src,p,d,roots,(cap+1)//2)[1:]
        assert all(gcd(m,B*P*q) == 1 for _,_,m in terms)
        rows.append({(0,phase(r,m),m):c for c,r,m in terms})
    left = win['add'](unit,rows[0])
    right = win['add'](unit,*rows[1:])
    both = win['combine'](src,left,right)
    with_p = win['combine'](src,both,{**unit,(0,bad_p,P):-1})
    return win['combine'](src,with_p,{**unit,(0,bad_q,q):-1})


def certified(src,u,cap):
    t = a+B*u
    if src['v_unit'](t,P)[0] != 2 or src['v_unit'](t,q)[0] != 1:
        return False
    for p,_,_ in ROWS:
        depth,_ = src['v_unit'](t,p)
        if depth <= cap and depth%2:
            return False
    return True


def ceiling(x):
    return -((-x.numerator)//x.denominator)


def main():
    src = pin('h91_first_joint_odd_veto',
              'd7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c')
    ori = pin('h91_oriented_relative_norm',
              '92bc80750b7d8bee8c41e09ce315580c2d151b0a594e786d504e1c9590e65975')
    old = pin('h91_finite_crt_tree',
              '8cf4db55e43d75b634630855c4d20b454ea3953d010da5a2af900138f9fd42eb')
    hist = pin('h91_private_digits_hit_histogram',
               '5955226c54e8aa62b018dfb5e75b0a3442a39d370e9d1327f3b0b834adc82042')
    win = pin('h91_six_row_clipped_windows',
              'b665c8ae25ba79bd49de8025ce878c1d3986623b60b990c21564eab5468029a2')
    proof = pin('h91_survivor_cell_uniform_discrepancy',
                'caa47858eb6b4d77b8381e488ee568ac086c3c5625163260da3da08ef38b6ee1')
    hist['controls'](src,ori)
    proof['cell'](src)
    assert src['join']((6982058,5039*P),(205,719)) == (a,B)
    assert src['pell'](src['S']*B,161263) == (1,0) and src['read'](a,161263,1)
    bad_p,s_p = affine_guard(src,P,2)
    bad_q,s_q = affine_guard(src,q,1)
    assert (bad_p,s_p,bad_q,s_q) == (3543,5995,596,545)
    assert 5*B == 182583151195
    gap = gap_controls(src,bad_p,bad_q)

    for cap in (1,3):
        T = table(src,old,win,cap,bad_p,bad_q)
        blocks = win['grouped'](T,pass_only=True)
        M = P*q*lcm(*(d*p**cap for p,d,_ in ROWS))
        mass = [Fraction(len(roots)*p,d*(p+1))*(1-Fraction(1,p**(cap+1)))
                for p,d,roots in ROWS]
        rho = (1-mass[0])*(1-sum(mass[1:]))*Fraction(P-1,P)*Fraction(q-1,q)
        low,high = proof['envelope'](blocks,M,197)
        uniform = Fraction(max(high)-min(low),M)
        count,mean,bound = win['query'](blocks,31,M+30,0)
        assert mean == [rho] and count == [rho*M] and bound == [0]

        n = 10**7
        lower = min(low[(r+n)%197]-high[r] for r in range(197))
        upper = max(high[(r+n)%197]-low[r] for r in range(197))
        guarantee = ceiling(n*rho+Fraction(lower,M))
        root_bound = n-sum(mult*((n+m-1)//m) for mult,m in (
            (2,761),(4,197),(1,2561),(1,P),(1,q)))
        assert root_bound == 9758822 and guarantee > root_bound
        assert (ceiling(uniform),guarantee) == ((123,9759488) if cap == 1 else (437,9759175))
        print('cap, exact u-period proportion, uniform ceiling, guarantee per 10^7, root bound:',
              cap,rho,ceiling(uniform),guarantee,root_bound)
        for lo,hi in ((0,17),(gap-3,gap+9),(0,n-1),(gap-63,gap+n-64)):
            got,_,_ = win['query'](blocks,lo,hi,0)
            delta = (got[0]-(hi-lo+1)*rho)*M
            assert low[(hi+1)%197]-high[lo%197] <= delta <= high[(hi+1)%197]-low[lo%197]
            if hi-lo+1 == n:
                assert lower <= delta <= upper and got[0] >= guarantee
            else:
                assert got == [sum(certified(src,u,cap) for u in range(lo,hi+1))]
        for lo,hi in ((gap,gap+3),(gap-1,gap+3),(gap,gap+4)):
            got,_,_ = win['query'](blocks,lo,hi,0)
            assert got == [hi-lo-3]


if __name__ == '__main__':
    main()
