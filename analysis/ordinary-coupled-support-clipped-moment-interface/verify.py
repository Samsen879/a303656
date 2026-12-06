"""Exact support-moment controls for the archived 60-class caps."""

from fractions import Fraction as F

from allocation_input import (
    first_profiles, arctan_sum, SIX_LOW, SIX_HIGH, THREE_LOW, THREE_HIGH,
    PARITY_LOW, PARITY_HIGH, TOTAL_HIGH,
)
from moment_inputs import GROUP15, GROUP60, ODD4


def lower_upper_mu():
    return tuple((arctan_sum(F(1,2),n)+arctan_sum(F(1,3),n))/2 for n in (24,25))


def interval(lo,hi,places=12):
    scale = 10**places
    a,b = (lo*scale).__floor__(), (hi*scale).__ceil__()
    def fmt(v):
        return f"{v//scale}.{v%scale:0{places}d}"
    return f"[{fmt(a)}, {fmt(b)}]"


def fill(ids,budget,profile,uppers,result):
    """Allocate in a disjoint group, proportional to f until capped."""
    free = list(ids)
    while free:
        ratio = budget/sum(profile[i] for i in free)
        assert ratio>0
        over = {i for i in free if ratio*profile[i]>uppers[i]}
        if not over:
            for i in free:
                result[i] = ratio*profile[i]
            return 1/ratio**2
        for i in over:
            result[i] = uppers[i]
            budget -= uppers[i]
        free = [i for i in free if i not in over]
    raise AssertionError("unexpected all-capped group")


def second_solution():
    mlo,mhi = lower_upper_mu()
    profile = first_profiles()
    lowers,uppers = zip(*GROUP60)
    z = [F(0)]*60
    prices = [F(0)]*60
    signed = {}
    for j in range(3):
        rows = list(range(j,60,3))
        even_class = j if j%2==0 else j+3
        class15 = next(r for r in range(0,15,5) if r%3==j)
        even0 = [r for r in rows if r%2==0 and r%5==0]
        even_rest = [r for r in rows if r%2==0 and r%5]
        odd0 = [r for r in rows if r%2 and r%5==0]
        odd_rest = [r for r in rows if r%2 and r%5]
        for r in odd0:
            z[r] = uppers[r]
        odd0_budget = sum(z[r] for r in odd0)
        even0_budget = GROUP15[class15][1]-odd0_budget
        b_even = SIX_HIGH[even_class]
        b_total = THREE_HIGH[j]
        p20 = fill(even0,even0_budget,profile,uppers,z)
        p2 = fill(even_rest,b_even-even0_budget,profile,uppers,z)
        p1 = fill(odd_rest,b_total-b_even-odd0_budget,profile,uppers,z)
        assert p20>=p2>=p1>0
        signed[3,j] = p1
        signed[6,even_class] = p2-p1
        signed[15,class15] = p20-p2
        for r in rows:
            prices[r] = p1 + (p2-p1)*(r%2==0) + (p20-p2)*(r%5==0)

    assert all(a<=b<=c for a,b,c in zip(lowers,z,uppers))
    assert all(60*mhi**2*f*f<=b for f,b in zip(profile,z))
    for mod,ranges in ((2,zip(PARITY_LOW,PARITY_HIGH)),(3,zip(THREE_LOW,THREE_HIGH)),
                       (6,zip(SIX_LOW,SIX_HIGH)),(15,GROUP15)):
        for j,(lo,hi) in enumerate(ranges):
            assert lo<=sum(z[j::mod])<=hi
    assert sum(z)<=TOTAL_HIGH
    for j,(lo,hi) in ODD4.items():
        assert lo<=sum(z[j::4])<=hi
    for (mod,j),weight in signed.items():
        assert weight>=0
        if weight:
            hi = {3:THREE_HIGH,6:SIX_HIGH,15:tuple(x[1] for x in GROUP15)}[mod][j]
            assert sum(z[j::mod])==hi
    for r,(f,b,p,u) in enumerate(zip(profile,z,prices,uppers)):
        assert p==sum(w for (mod,j),w in signed.items() if r%mod==j)
        derivative = f*f/(b*b)
        assert derivative>=p if b==u else derivative==p
    assert sum(z)==sum(THREE_HIGH)

    obj = sum(f*f/b for f,b in zip(profile,z))
    third = sum(b*b/f for f,b in zip(profile,z))
    total = sum(z)
    print("Scalar optimum, with the projected total cap:",interval(mlo*mlo/total,mhi*mhi/total))
    print("Scalar threshold for an upper third cap:",interval(total*total/mhi,total*total/mlo))
    print("Coupled 60-class relaxed optimum:", interval(obj*mlo*mlo,obj*mhi*mhi))
    print("Coupled threshold for the full third moment:",interval(third/mhi,third/mlo))
    for j in range(3):
        g = sum(z[r]**2/profile[r] for r in range(j,60,3))
        print(f"Threshold for third moment in class {j} mod 3:",interval(g/mhi,g/mlo))
    print("All archived group bounds and exact tangent signs checked.")
    return z


def moments(atoms):
    return tuple(sum(m*x**k for x,m in atoms) for k in range(1,5))


def sharp_scalar_control():
    atoms = [(F(0),F(1,2)),(F(1),F(1,4)),(F(3),F(1,4))]
    a,b,c,d = moments(atoms)
    assert (a,b,c,d)==(1,F(5,2),7,F(41,2))
    den = b*d-c*c
    alpha,beta = (a*d-b*c)/den,(b*b-a*c)/den
    assert (alpha,beta)==(F(4,3),-F(1,3))
    rhs = 2*alpha*a + (2*beta-alpha**2)*b - 2*alpha*beta*c - beta**2*d
    assert rhs==F(1,2)
    assert all((alpha*x+beta*x*x)==int(x>0) for x,_ in atoms)
    assert rhs==a*a/b+(b-a*c/b)**2/(d-c*c/b)
    cauchy = [(F(0),1-a*a/b),(b/a,a*a/b)]
    assert moments(cauchy)[:2]==(a,b) and moments(cauchy)[2]==b*b/a<c
    print("Signed polynomial control: support 1/2 is sharp, versus Cauchy 2/5.")

    # Two identical half-mass classes, with second-moment total cap 5/2.
    A = F(1,2)
    zstar = (F(5,4),F(5,4))
    U = F(3,2)
    phi = sum(A*A/b for b in zstar)
    c0 = sum(b*b/A for b in zstar)
    gap = c-c0
    sigma = A*A/U**3
    Lz2 = 4*2*(U/A)**2
    K = (U/A)**2*d
    improvement = sigma*gap**2/(sigma*K+Lz2)
    assert phi==F(2,5) and gap==F(3,4)
    assert improvement>0 and phi+improvement<=rhs
    print(f"Coupled gap control: {phi} + {improvement} <= {rhs}.")


def clipping_control():
    for xs,B in [((F(0),F(1),F(3)),F(2)),((F(7),F(2),F(5)),F(1)),
                 ((F(1,4),F(1,2),F(1,8)),F(4)),((F(0),F(0)),F(2)),
                 ((F(101),F(0),F(0)),F(3))]:
        total = sum(xs)
        cube_diag = sum(x**3 for x in xs)
        offdiag = total**4-sum(x**4 for x in xs)
        clipped = min(total,B)
        assert (clipped>0)==(total>0)
        assert clipped**4<=offdiag+B*cube_diag
        if total>B:
            assert total**3<=cube_diag+offdiag/B
        for k in (1,2,3):
            assert 0<=total**k-clipped**k<=(cube_diag+offdiag/B)/B**(3-k)
    print("Clipping positivity, moment loss and fourth budget checked with exact fractions.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    second_solution()
    sharp_scalar_control()
    clipping_control()
