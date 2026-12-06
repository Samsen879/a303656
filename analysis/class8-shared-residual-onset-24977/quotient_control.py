"""Independent small-cut controls for the two literal finite quotients."""

from fractions import Fraction as F

from adaptive_input import interval
from finite_arithmetic import integer_availability, powers
from frozen_input import frozen_score
from pair_input import STATES
from transfer_input import norm_count, phase_tag


def quotient(counts, width):
    return sum(counts)**2/(width*sum(x*x for x in counts))


def main():
    assert __debug__
    by_tag = dict(zip(STATES, frozen_score()[1]))
    X = F(723, 4)
    cuts = ((0, X//1), (X//1, (2*X)//1))
    expected = ((3, 7, 7), (9, 8, 9))
    brackets = (("0.000178046290", "0.000178046291"),
                ("-0.000164526276", "-0.000164526275"))
    for cut, unweighted_counts, bracket in zip(cuts, expected, brackets):
        L, U = cut
        labels = [(c, d, a+b, phase_tag(c,d))
                  for c, a in enumerate(powers(3,U))
                  for d, b in enumerate(powers(5,U)) if a+b<=U]
        assert [(c,d,tag) for c,d,s,tag in labels if s==28]==[(1,2,28),(3,0,52)]
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        # The candidate s=n contributes norm_count(0)=1 on its physical endpoint.
        assert norm_count(0)==1
        plain, weighted = [], []
        for n in range(L+1,U+1):
            if n%60!=8:
                continue
            counts = [(norm_count(n-s), by_tag[tag]) for _,_,s,tag in labels]
            plain.append(F(sum(k for k,_ in counts)))
            weighted.append(sum(k*v for k,v in counts))
        assert tuple(plain)==unweighted_counts
        assert [x>0 for x in plain]==[x>0 for x in weighted]
        gap=quotient(weighted,U-L)-quotient(plain,U-L)
        assert F(bracket[0])<gap<F(bracket[1])
        print(f"Window ({L},{U}], W={U-L}, weighted minus unweighted quotient {interval(gap,12)}.")
    print("Exact physical quotient controls PASS.")


if __name__=="__main__":
    main()
