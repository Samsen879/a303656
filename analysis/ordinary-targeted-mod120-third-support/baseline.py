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

