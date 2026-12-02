"""Exact signed linear prefix charge at the collision-free divisor 1."""

from fractions import Fraction as F
from itertools import product

from finite_arithmetic import axis_clock, integer_availability, powers
from pair_input import STATES, divisor_weight, kernel_numerator
from signed_endpoint import score_extrema
from transfer_input import CLASS, phase_tag


def geometry15():
    B=2**15
    # Over q=15, B+9<2^17 and ceil((B+1)^(1/4))<=16.
    first_positive=54+5*17+104*16
    assert 16**4==2**16 and first_positive==1803
    assert B//16-first_positive>=81 and B//6-(53+17)>=81
    assert B//6-29>=80 and B//2-19>=80
    assert B//2>=99 and B-1>=46


def prefix_losses(seq):
    """Directed loss numerators for one fixed head and a cycle remainder."""
    h,*cycle=seq
    mean=sum(cycle)/len(cycle)
    return tuple((j+1)*mean-h-sum(cycle[:j]) for j in range(len(cycle)))


def conditionals(score):
    state={x:i for i,x in enumerate(STATES)}
    endpoints={(c,d):(phase_tag(c,d),(3**c+5**d)%120)
               for c,d in product(range(5),range(3))}

    def kernel(e,f):
        x,s=endpoints[e]
        y,t=endpoints[f]
        return score[state[x]][state[y]]*F(kernel_numerator(0,0,0,CLASS,s,t),720)

    assert all(kernel(e,f)==kernel(f,e) for e,f in product(endpoints,repeat=2))
    cycle=tuple(product(range(1,5),range(1,3)))
    thirds=tuple(sum(kernel((c,d),t) for d,t in product(range(1,3),cycle))/16 for c in range(5))
    fifths=tuple(sum(kernel((c,d),t) for c,t in product(range(1,5),cycle))/32 for d in range(3))
    assert sum(thirds[1:])/4==sum(fifths[1:])/2
    return thirds,fifths


def mixed_linear_replacement(score, raw_band):
    h3,p3=axis_clock(3,120)
    h5,p5=axis_clock(5,120)
    assert (h3,p3,h5,p5)==(1,4,1,2)
    a1=divisor_weight(1,0)
    assert a1==F(1,16)
    g3=F(10,3)*(h3+F(p3,4))
    g5=5*(h5+F(p5,4))
    complete=2*sum(score_extrema(score))*raw_band
    original=2*sum(score_extrema(score))*a1*(g3+g5)
    rows=conditionals(score)
    d3,d5=(max(F(0),*prefix_losses(row)) for row in rows)
    direct=2*a1*(F(5,3)*d3+F(5,2)*d5)
    assert 0<=direct<original<=complete
    return complete,original,direct,rows


def native_prefix_controls(rows):
    X=F(723,4)
    assert (X//1,(2*X)//1)==(180,361)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        W=U-L
        assert integer_availability(L,U,U)==1
        assert integer_availability(L,U,U+1)==0
        assert W==U if L==0 else W==181
        for base,seq in zip((3,5),rows):
            n=len(powers(base,U))
            p=len(seq)-1
            for m in (n,*range(n+1,n+p)):
                finite=seq[0]+sum(seq[1+(e-1)%p] for e in range(1,m))
                mean=sum(seq[1:])/p
                assert mean-finite/m==prefix_losses(seq)[(m-1)%p]/m
    assert phase_tag(0,1)==86 and 1+5==6
    assert kernel_numerator(0,0,0,CLASS,6,8)==18
    assert kernel_numerator(0,0,0,CLASS,86,8)==0
    # The order and sign of the cycle remainder matter.
    assert max(prefix_losses((F(0),F(1),F(4))))==4
    assert max(prefix_losses((F(0),F(4),F(1))))==F(5,2)
