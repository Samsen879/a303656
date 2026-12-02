"""Frozen class-8 input from the pinned finite-window replay."""
from fractions import Fraction as F

from arithmetic import interval
from finite_arithmetic import powers
from pair_input import STATES
from phase_model import DIRECTED_SCALE, center, first_profile, kernel_tables, prefix_matrix
from polygon_certificate import active_tail, add_matrix, coefficients, inner, weights
from ray_optimizer import lower_contraction
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, RAW_SCORES, phase_tag


def frozen_score():
    f,pi=first_profile(CLASS)
    dims=tuple(center(raw,pi) for raw in RAW_SCORES.values())
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    seed=(F(-3,20),F(9,20))
    v0=weights(dims,seed)
    loss=tuple(tuple(a*b-1 for a in v0) for b in v0)
    T,_=active_tail(tables,TAIL_ENVELOPES,DIRECTED_SCALE,loss)
    h,j,a,b,c=coefficients(add_matrix(P,T),dims)
    det=a*c-b*b
    assert a>0 and det>0
    # Published stationary point, computed algebraically from the pinned branch.
    point=((c*h-b*j)/det,(a*j-b*h)/det)
    v=weights(dims,point)
    assert min(v)>0 and inner(pi,v)==1
    score=tuple(tuple(1-a*b for a in v) for b in v)
    d=lower_contraction(P,tables,TAIL_ENVELOPES,score,DIRECTED_SCALE)
    assert F("0.000031255556441")<d<F("0.000031255556442")
    assert d==inner((h,j),point)
    print("Frozen published square drop:",interval(d,d,15))
    return f,v,score


def small_labels(U):
    return [(c,d,a+b,STATES.index(phase_tag(c,d))) for c,a in enumerate(powers(3,U))
            for d,b in enumerate(powers(5,U)) if a+b<=U]


