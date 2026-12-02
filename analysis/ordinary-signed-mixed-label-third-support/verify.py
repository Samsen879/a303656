"""Exact 61-cell optimization and a signed mixed-label third certificate."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product

from fine_input import check_coarse, first_split, prefix as fine_prefix, r as norm_count
from pair_input import (
    KERNELS, STATES, compatible, divisor_weight, joint_counts, kernel_numerator, valuations
)
from baseline import fill, first_profiles, interval, lower_upper_mu, second_solution
from allocation_input import SIX_HIGH, THREE_HIGH
from moment_inputs import GROUP15, GROUP60

def optimize(load, split, profile, mu_hi):
    marked = 2
    uppers = [hi for _,hi in GROUP60]
    new_z = [F(0)]*60
    prices = {}
    for j in range(3):
        even = j if not j % 2 else j+3
        group15 = next(r for r in range(0,15,5) if r%3==j)
        even5, even_unit, odd5, odd_unit = [], [], [], []
        for r in range(j,60,3):
            lists = (even5, even_unit) if not r%2 else (odd5,odd_unit)
            lists[bool(r%5)].append(r)
        for r in odd5:
            new_z[r] = uppers[r]
        odd_fixed = sum(new_z[r] for r in odd5)
        even5_budget = GROUP15[group15][1] - odd_fixed
        even_unit_budget = SIX_HIGH[even] - even5_budget
        if marked in even_unit:
            new_z[marked] = uppers[marked]
            even_unit.remove(marked)
            even_unit_budget -= new_z[marked]
        odd_unit_budget = THREE_HIGH[j] - SIX_HIGH[even] - odd_fixed
        p_hi = fill(even5,even5_budget,profile,uppers,new_z)
        p_mid = fill(even_unit,even_unit_budget,profile,uppers,new_z)
        p_lo = fill(odd_unit,odd_unit_budget,profile,uppers,new_z)
        prices[3,j], prices[6,even], prices[15,group15] = p_lo, p_mid-p_lo, p_hi-p_mid
    check_coarse(new_z,profile,mu_hi)
    for (q,r),value in prices.items():
        cap = {3:THREE_HIGH,6:SIX_HIGH,15:[hi for _,hi in GROUP15]}[q][r]
        assert value >= 0 and sum(new_z[r::q]) == cap
    for r, z in enumerate(new_z):
        price = sum(v for (q,j),v in prices.items() if r%q==j)
        derivative = (profile[r]/z)**2 if r!=marked else (split[2]/(z-load))**2
        assert derivative>=price if z==uppers[r] else derivative==price
    result = sum(profile[r]**2/z for r,z in enumerate(new_z) if r!=marked)
    result += split[62]**2/load + split[2]**2/(new_z[marked]-load)
    return new_z, result


COARSE_CELL = 10
SELECTED_PHASES = frozenset((8, 32))
TAIL_ENVELOPES = {
    (0, 0): F("0.001678724883"),
    (0, 2): F("0.000411582467"),
    (4, 0): F("0.001127462501"),
    (4, 2): F("0.000433181481"),
}
CUTOFF = 4096


def phase_score(x, y):
    # Ten times the symmetric label indicator after centering by beta = 2/5.
    return 5*((x in SELECTED_PHASES) + (y in SELECTED_PHASES))-4


def band_first_profiles():
    phases = {(3**c+5**d) % 120: (c,d) for c,d in product(range(1,5), range(1,3))}
    selected = {s for s, (c,d) in phases.items() if c%2 and d%2}
    assert selected == SELECTED_PHASES and set(phases) == set(STATES)
    counts = {x: 0 for x in STATES}
    for a,b in product(range(60), repeat=2):
        for x in STATES:
            counts[x] += (a*a+b*b+x-COARSE_CELL)%60 == 0
    total = F(sum(counts.values()),8*60**2)
    subset = F(sum(counts[x] for x in selected),8*60**2)
    assert total == F(1,90) and subset/total == F(2,5)
    return total, subset/total


def signed_prefix():
    total = F(0)
    j = COARSE_CELL
    for m in range(1,CUTOFF+1):
        b,i,k = valuations(m)
        weight = divisor_weight(m,b)
        if not weight or i==1 or k==1:
            continue
        typ = min(b,4),min(i,2),min(k,2)
        coefficients = { (x,y): phase_score(x,y)*nums[j]
                         for (x,y),nums in KERNELS[typ].items()
                         if nums[j] }
        counts, den = joint_counts(m)
        terms = 0
        for (x,y), coeff in coefficients.items():
            dot = sum(a*b for a,b in zip(counts[x],counts[y]))
            terms += coeff*dot*(1 if x==y else 2)
        total += F(terms,10*720*den**2)*weight
    return total


def negative_tail():
    def factor(b,i,k):
        total = 0
        for y in STATES:
            losses = [
                max(0, -phase_score(x,y)*kernel_numerator(b,i,k,COARSE_CELL,x,y))
                if compatible(b,i,k,x,y) else 0
                for x in STATES
            ]
            total += sum(sorted(losses)[-2:])
        return F(total,16*720*10)
    return sum(max(factor(b,i,k) for k in (0,2))*envelope
               for (b,i),envelope in TAIL_ENVELOPES.items())


def identities_control():
    sample = [(F(0),F(0),F(1,2)), (F(1),F(0),F(1,4)), (F(3),F(3),F(1,4))]
    moments = [sum(x**k*w for x,_,w in sample) for k in range(1,5)]
    m,z,c,d = moments
    support = F(1,2)
    mb = sum(b*w for _,b,w in sample)
    u = sum(x*b*w for x,b,w in sample)
    beta = mb/m
    assert u-beta*z == F(3,8)
    assert sum(x*(beta*x)*w for x,_,w in sample)-beta*z == 0
    assert sum(beta*x*w for x,_,w in sample) == mb
    assert c == u**2/mb+(z-u)**2/(m-mb)
    assert support == mb**2/u+(m-mb)**2/(z-u)
    assert support == (m*m*d-2*m*z*c+z**3)/(z*d-c*c)

    labels = [(0,0),(0,1),(1,0),(1,1),(2,0),(0,2),(1,2),(3,0),(3,1)]
    shifts = [3**c+5**d for c,d in labels]
    selected = [bool(c%2 and d%2) for c,d in labels]
    assert sum(s==28 for s in shifts)==2
    assert all(not label for label,s in zip(selected,shifts) if s==28)
    X = F(173,4)
    gets = []
    pairs_at_atom = 0
    for low, high in ((F(0),X),(X,2*X)):
        for n in range(low.__floor__()+1,high.__floor__()+1):
            rr = [norm_count(n-s) for s in shifts]
            A = sum(rr)
            B = sum(v for v,chosen in zip(rr,selected) if chosen)
            value = 0
            for a,b in product(range(len(labels)), repeat=2):
                score = F(int(selected[a])+int(selected[b]),2)-F(2,5)
                value += score*rr[a]*rr[b]
                if n==28 and {shifts[a],shifts[b]}=={26,28}:
                    pairs_at_atom+=rr[a]*rr[b]
                if n%60==10 and 28 in (shifts[a],shifts[b]) and (selected[a] or selected[b]):
                    assert rr[a]*rr[b]==0
            assert value==A*B-F(2,5)*A*A
            if n==10:
                assert (A,B)==(4,1)
            if n%60==10:
                gets.append(n)
    assert gets==[10,70] and pairs_at_atom==4
    print("Moment extremizers, native signed pairing, both cuts and duplicate shift 28 checked.")


def fourth_obstruction(zstar, scalar, L, split, profile, mu_lo, mu_hi):
    Z = zstar[2]
    m = profile[2]
    fine_support = split[62]**2/L+split[2]**2/(Z-L)
    T = L**2/split[62]+(Z-L)**2/split[2]
    D = L**3/split[62]**2+(Z-L)**3/split[2]**2
    print("Split nonlinear third at the 61-cell optimum:",interval(T/mu_hi,T/mu_lo,15))
    print("Fourth threshold for preserving the 61-cell extremizer:",interval(D/mu_hi**2,D/mu_lo**2,15))
    assert Z*D>T*T and fine_support==(m*m*D-2*m*Z*T+Z**3)/(Z*D-T*T)
    a = L/split[62]
    b = (Z-L)/split[2]
    assert a>b>0 and 3/a**2-1/b**2>0

    # The exact scalar lower certificate is attained by a two-height model.
    # Use one fixed reduction of the coarse allocation to separate the two estimators.
    ztry = zstar.copy()
    ztry[2] -= F(1,100000)
    check_coarse(ztry,profile,mu_hi)
    W = ztry[2]
    C = L**2/split[62]+(W-L)**2/split[2]
    assert C>W*W/m and W*D>C*C
    p = (m*m*D-2*m*W*C+W**3)/(W*D-C*C)
    assert 0<p<fine_support and mu_hi**2*p<F(1,60)
    example = scalar-fine_support+p
    with redirect_stdout(StringIO()):
        zold = second_solution()
    old = sum(pr*pr/z for pr,z in zip(profile,zold))
    delta = L-split[62]*Z/m
    earlier = old+(m*delta)**2/(Z*L*(Z-L))
    assert example < earlier < scalar
    print("Coarsened model support at the critical fourth cap:",interval(example*mu_lo**2,example*mu_hi**2,15))
    print("Earlier explicit 61-cell certificate:",interval(earlier*mu_lo**2,earlier*mu_hi**2,15))


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    identities_control()
    mu_lo, mu_hi = lower_upper_mu()
    profile = first_profiles()
    split = first_split()
    lower,_ = fine_prefix(128)
    L = lower[62]
    z_min,z_max = GROUP60[2]
    assert L>split[62]/profile[2]*z_max
    assert z_min-L > max(lower[2],120*(mu_hi*split[2])**2)
    assert L > 120*(mu_hi*split[62])**2

    zstar,scalar = optimize(L,split,profile,mu_hi)
    assert zstar[2]==z_max
    print("Exact 61-cell optimum:",interval(scalar*mu_lo**2,scalar*mu_hi**2,15))
    fourth_obstruction(zstar,scalar,L,split,profile,mu_lo,mu_hi)

    f,beta = band_first_profiles()
    assert f==profile[COARSE_CELL]
    leading = signed_prefix()
    tail = negative_tail()
    H = leading-tail
    assert H>0
    print("Signed contrast prefix:",interval(leading,leading,15))
    print("Upper bound for negative tail:",interval(tail,tail,15))
    print("Lower bound for signed contrast:",interval(H,H,15))
    cubic = H*H/(beta*(1-beta)*f)
    print("Independent third surplus in class 10:",interval(cubic/mu_hi,cubic/mu_lo,15))
    U = GROUP60[COARSE_CELL][1]
    extra = 4*f*f*H*H/U**3
    print("Independent support increment:",interval(extra*mu_lo**2,extra*mu_hi**2,15))
    print("Support certificate with the independent input:",
          interval((scalar+extra)*mu_lo**2,(scalar+extra)*mu_hi**2,15))


if __name__ == "__main__":
    main()
