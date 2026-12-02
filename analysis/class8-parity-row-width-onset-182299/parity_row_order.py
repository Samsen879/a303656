"""Bound the direct weighted order term by actual source row parity."""

from fractions import Fraction as F

from finite_arithmetic import axis_clock, integer_availability, powers
from native_tail import type_info
from pair_input import STATES, valuations
from signed_tail import TYPES, loss_value
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, phase_tag

PARITY = {phase_tag(c,d): d for c in range(4) for d in range(2)}


def parity_order_rows(score, pinned):
    rows={}
    for typ in TYPES:
        Q=F(0)
        for y in STATES:
            losses={x:loss_value(typ,CLASS,score,(x,x),(y,y)) for x in STATES}
            Q += sum(max(losses[x] for x in STATES if PARITY[x]==p) for p in (0,1))
        old=sum(x[0] for x in pinned[typ][0])
        assert 0<=Q<=old
        rows[typ]=(Q,pinned[typ][1])
    return rows


def baseline_order(pinned):
    return {key:weight*max(sum(row[0] for row in pinned[key+(k,)][0]) for k in (0,2))/16
            for key,weight in TAIL_ENVELOPES.items()}


def parity_order(B, rows):
    leading = {}
    finite = {}
    for key, weight in TAIL_ENVELOPES.items():
        pairs=[rows[key+(k,)] for k in (0,2)]
        leading[key]=weight*max(Q for Q,_ in pairs)/16
        finite[key]=weight*max((F(11,B)+F(484,B**2))*Q+F(5,B)*T for Q,T in pairs)
    return leading,finite


def native_parity_controls(score):
    # At r=13, c=1 and c=4 hit in the same d=2 row of the literal initial cut.
    # A maximum remainder without reallocating the old leading term can fail.
    source=[3**c+25 for c in range(1,5)]
    assert source==[28,34,52,106]
    hits=[i for i,s in enumerate(source) if (s-28)%13==0]
    assert hits==[0,3] and axis_clock(3,13)[1]==3
    actual=20
    old_order_plus_max=F(20,3)+10
    parity_order_plus_max=F(40,3)+10
    assert old_order_plus_max < actual <= parity_order_plus_max

    X=F(723,4)
    assert (X//1,(2*X)//1)==(180,361)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        W=U-L
        C,D=powers(3,U),powers(5,U)
        all_labels=[(c,d,a+b,phase_tag(c,d)) for c,a in enumerate(C) for d,b in enumerate(D) if a+b<=U]
        assert sorted(x for c,d,s,x in all_labels if s==28)==[28,52]
        assert any(s==6 and x==86 for c,d,s,x in all_labels)
        eligible={(c,d):(s,x) for c,d,s,x in all_labels if c and d}
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        for r in (7,9,11,13,16,17,25):
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            f,_,_=type_info(typ)
            ell=axis_clock(3,r)[1]
            for target,y in eligible.values():
                Lx={x:loss_value(typ,CLASS,score,(x,x),(y,y)) for x in STATES}
                Q=[max(Lx[x] for x in STATES if PARITY[x]==z) for z in (0,1)]
                for d in range(1,len(D)):
                    row=[(s,x) for (c,j),(s,x) in eligible.items() if j==d]
                    hits=[(s,x) for s,x in row if (s-target)%r==0]
                    choices=[Lx[x] for s,x in row if (s-target)%f==0]
                    remainder=max(choices,default=F(0))
                    exact=sum(Lx[x] for s,x in hits)
                    assert len(hits)<=F(len(row),ell)+1
                    assert exact<=F(len(row),ell)*Q[d%2]+remainder
                    physical=sum(Lx[x]*F(integer_availability(L,U,max(s,target)),W)
                                 for s,x in hits if s!=target)
                    assert physical<=exact
