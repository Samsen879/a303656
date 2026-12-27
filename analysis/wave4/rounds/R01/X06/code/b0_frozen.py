"""Verify frozen B0 hypotheses and negative controls on the actual native exponents."""
from fractions import Fraction
from itertools import product
from math import lcm


def order(base,p):
    n=1
    while pow(base,n,p)!=1:
        n+=1
    return n


def value(p,a,b):
    return (pow(9,a,p)+pow(25,b,p))%p


def dense_rows(primes, residues):
    periods=[(order(9,p),order(25,p)) for p in primes]
    a,b=(lcm(*(h for h,_ in periods)),lcm(*(k for _,k in periods)))
    assert (a,b)==(19554315445665,315)
    tail=sum((Fraction(1,max(h,k)) for p,(h,k) in zip(primes,periods)
              if p not in (7,11,19,43)),Fraction(0))
    assert (1-Fraction(569,1323))*Fraction(22,25)-tail==Fraction(26090215879394,76044560066475)
    targets={p:value(p,0,r) for p,r in zip(primes,residues)}
    def survivors(row):
        return {b for b in range(315) if all(value(p,row,b)!=z for p,z in targets.items())}
    assert not survivors(0)
    targets[23311]=10
    assert survivors(0)=={274}
    assert survivors(1)=={b for b in range(315) if b%9}
    print("B0 18-prime native periods, sigma, and adverse 0/1/280 row counts passed")


def subgrid_records():
    top=dict(zip((11,31,71,211,331),(2,9,55,72,324)))
    assert (order(9,331),order(25,331))==(165,165)
    for steps,shape,lower,predicate in [
        ((231,385),(5,3),{7:5,43:7},lambda i,j:j==0),
        ((77,1155),(15,1),{7:5,43:37},lambda i,j:i%3==0),
    ]:
        for i,j in product(*map(range,shape)):
            a,b=steps[0]*i,steps[1]*j
            uncovered=all(value(p,a,b)!=z for p,z in lower.items())
            assert uncovered==predicate(i,j)
            if uncovered:
                assert sum(value(p,a,b)==z for p,z in top.items())==1
        assert all(value(p,1,0)!=z for p,z in (top|lower).items())
    assert [(order(9,p),order(25,p)) for p in (7,19,163)]==[(3,3),(9,9),(81,27)]
    print("B0 both subgrid tilings admit native (1,0); t=M=3 without full layer permits dual actives")


if __name__=="__main__":
    dense_rows((7,11,19,31,43,71,127,211,379,631,883,1171,5167,7603,19531,23311,34651,169831),
               (0,3,7,2,7,1,4,22,19,15,31,34,1,16,6,274,314,20))
    subgrid_records()
