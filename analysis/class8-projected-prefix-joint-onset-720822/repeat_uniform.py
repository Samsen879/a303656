"""Uniform phase-weighted cap on physical self and equal-shift pairs."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt

from diagonal import BASE,CIRCLE_MU,norm_residues,reduce_mark,short_harmonic
from pair_input import STATES

TINY=F(1,2**80)


@lru_cache(maxsize=None)
def mark_line(s):
    """Return a,b with quadratic norm sum / W <= a B + b + TINY."""
    d,M,j=reduce_mark(s)
    rho=norm_residues(M)
    head=short_harmonic(M)
    slope=constant=F(0)
    for u,v in product(range(M),repeat=2):
        if u*v%M!=j:
            continue
        nonlog=head[u]+(F(12*M,isqrt(BASE))+F(2*M*M,BASE))*rho[u]+F(u==0,2*BASE)
        linear=CIRCLE_MU*F(7,20)*rho[u]
        slope+=linear*rho[v]
        # Replace ceil(log2 U) by B+1 and discard the favorable -log(BASE).
        constant+=(nonlog+linear)*rho[v]
    scale=CIRCLE_MU/(2*d)
    assert d*scale*max(slope,constant)<2**10
    return scale*slope,scale*constant


def repeat_cost(q,score,*,log_floor=None):
    """Four nonnegative terms at a lower integer B in the q-block."""
    assert q>=18
    B=2**q if log_floor is None else log_floor
    assert 2**q<=B<2**(q+1)
    inverse_N=F(25,6*B**2)  # bound for 1/N
    BS=max(abs(v) for row in score for v in row)
    adverse=tuple(max(F(0),-score[i][i]) for i in range(len(STATES)))
    phase=[a*B+b+TINY for a,b in map(mark_line,STATES)]
    lines=[mark_line(s) for s in range(0,120,2)]
    # Separate maxima of the linear coefficients give a uniform monotone line.
    all_marks=max(a for a,_ in lines)*B+max(b for _,b in lines)+TINY
    weighted=[m*p for m,p in zip(adverse,phase)]
    return {
        "self good":inverse_N*(F(1,8)+F(11,B))*sum(weighted),
        "self transient":inverse_N*F(5,B)*BS*all_marks,
        "distinct good":inverse_N**2*B*(1+q//2)*max(weighted),
        "distinct transient":inverse_N**2*3*B*BS*all_marks,
    }
