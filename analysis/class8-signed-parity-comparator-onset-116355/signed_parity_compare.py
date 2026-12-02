"""Signed parity order and native algebra controls for the finite comparator."""

from fractions import Fraction as F

from finite_arithmetic import axis_clock, integer_availability, powers
from native_tail import type_info
from pair_input import STATES, compatible, kernel_numerator, valuations
from parity_row_order import PARITY
from signed_tail import loss_value
from transfer_input import CLASS, phase_tag


def geometry16():
    B=2**16
    # For all q=16, B+9<2^18 and ceil((B+1)^(1/4))<=32.
    first_positive=54+5*18+104*32
    assert 32**4>=2**17
    assert first_positive==3472 and B//16-first_positive>=81
    assert B//6-(53+18)>=81
    assert B//6-29>=80 and B//2-19>=80
    assert B//2>=99 and B-1>=46


def algebra_controls():
    # Actual nonnegative values with the same positive support.
    a=(F(1),F(1),F(0),F(0))
    v=(F(3,4),F(1,4),F(0),F(0))
    m0,mv=sum(a)/4,sum(v)/4
    Z,V=sum(x*x for x in a)/4,sum(x*x for x in v)/4
    r=mv/m0
    drop=Z-V
    assert mv**2/V<m0**2/Z and drop<Z*(1-r*r)
    assert drop>Z*(1-r) and drop>V*(1-r*r)

    # Native wrong-parity test with a synthetic signed score.
    # The source of the collision has d odd and the target has d even.
    x,y=phase_tag(1,1),phase_tag(2,2)
    assert (x,y)==(8,34) and (34-8)%13==0
    score=tuple(tuple(F(-1) if (a,b) in {(x,y),(y,x)} else F(1)
                      for b in STATES) for a in STATES)
    L={a:loss_value((0,0,0),CLASS,score,(a,a),(y,y)) for a in STATES}
    assert PARITY[x]==1 and PARITY[y]==0 and L[x]>0
    assert max(L[a] for a in STATES if PARITY[a]==PARITY[y])==0
    # An empty collision set has zero loss. A signed negative maximum
    # times an upper hit count is not an upper bound for its loss.
    assert F(-1)*(F(4,3)+1)<0


def native_signed_rows(score):
    state={x:i for i,x in enumerate(STATES)}
    X=F(723,4)
    all_signs=set()
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        assert integer_availability(L,U,U)==1
        assert integer_availability(L,U,U+1)==0
        W=U-L
        threes,fives=powers(3,U),powers(5,U)
        eligible=[(c,d,a+b,phase_tag(c,d))
                  for c,a in enumerate(threes) for d,b in enumerate(fives) if a+b<=U]
        assert sorted(x for c,d,s,x in eligible if s==28)==[28,52]
        assert any(s==6 and x==86 for c,d,s,x in eligible)
        good=[(c,d,s,x) for c,d,s,x in eligible if c and d]
        for r in (7,9,13,16,25):
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            f=type_info(typ)[0]
            ell=axis_clock(3,r)[1]
            for _,_,t,y in good:
                loss={x:loss_value(typ,CLASS,score,(x,x),(y,y)) for x in STATES}
                for d in range(1,len(fives)):
                    row=[(s,x) for _,d0,s,x in good if d0==d]
                    height=max(loss[x] for x in STATES if PARITY[x]==d%2)
                    remainder=max((loss[x] for s,x in row if (s-t)%f==0),default=F(0))
                    actual=F(0)
                    for s,x in row:
                        if s==t or (s-t)%r or not compatible(*typ,s%120,t%120):
                            continue
                        term=score[state[x]][state[y]]*F(kernel_numerator(*typ,CLASS,s%120,t%120),720)
                        factor=F(integer_availability(L,U,max(s,t)),W)
                        assert 0<=factor<=1
                        actual+=term*factor
                        if term*factor:
                            all_signs.add(1 if term>0 else -1)
                    assert actual>=-(F(len(row),ell)*height+remainder)
    assert all_signs=={-1,1}
