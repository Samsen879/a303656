"""Exact phase bounds for the two first moments and the adverse harmonic rows."""
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm, prod

from adaptive_input import TINY, cutoff_power
from arithmetic import lower_upper_mu
from diagonal import norm_residues
from finite_arithmetic import axis_clock
from native_tail import TYPES,type_info,typed_harmonic
from pair_input import STATES,divisor_weight,valuations
from phase_model import PREFIX_CUTOFF
from signed_tail import loss_value
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS,phase_tag


def first_table(weights):
    rho=norm_residues(60)
    v=dict(zip(STATES,weights))
    return tuple(tuple(v[phase_tag(c,d)]*rho[(CLASS-3**c-5**d)%60] for d in range(3))
                 for c in range(5))


def deviations(period):
    """Numerators of the finite-axis deviations from its uniform cycle."""
    return tuple((F(1),)+tuple(int(a<=j)-F(1+j,period) for a in range(1,period+1))
                 for j in range(period))


def first_cost(q,weights,*,log_floor=None):
    g=first_table(weights)
    a,b=deviations(4),deviations(2)
    u=(F(0),)+(F(1,4),)*4
    v=(F(0),)+(F(1,2),)*2

    def mean(x,y):
        return sum(x[c]*y[d]*g[c][d] for c,d in product(range(5),range(3)))

    f=mean(u,v)
    B=2**q if log_floor is None else log_floor
    lin3=[F(5,3)*mean(d,v) for d in a]
    lin5=[F(5,2)*mean(u,d) for d in b]
    cross=[F(25,6)*mean(x,y) for x,y in product(a,b)]
    # A fixed c row has period 2 after d=0; a fixed d column
    # has period 4 after c=0. Their signed finite remainders
    # are evaluated independently at every possible residue.
    M3=max(sum(row[d]*v[d] for d in range(3)) for row in g)
    M5=max(sum(g[c][d]*u[c] for c in range(5)) for d in range(3))
    E3=max(F(0),max(sum(row[d]*x[d] for d in range(3)) for row in g for x in b))
    E5=max(F(0),max(sum(g[c][d]*x[c] for c in range(5)) for d in range(3) for x in a))
    osc=max(max(row) for row in g)-min(min(row) for row in g)
    avail=(F(5,2)*M3+F(25,8)*M5)/B+F(25,6*B**2)*(F(3,2)*(M3+E3)+F(5,4)*(M5+E5))
    low={
        "axis 3 head and cycles":max(F(0),-min(lin3))/B,
        "axis 5 head and cycles":max(F(0),-min(lin5))/B,
        "product":max(F(0),-min(cross))/B**2,
        "deleted labels":5*osc/B,
        "physical availability":avail,
    }
    up=(max(F(0),max(lin3))+max(F(0),max(lin5)))/B+max(F(0),max(cross))/B**2+5*osc/B
    mu_lo,mu_hi=lower_upper_mu()
    return f,f*mu_lo-mu_hi*sum(low.values())-TINY,(f+up)*mu_hi+TINY,low,up


def tail_rows(score):
    good={(x,x) for x in STATES}
    heads={(phase_tag(c,d),(3**c+5**d)%120)
           for c,d in product(range(5),range(3)) if c==0 or d==0}
    all_endpoints=good|heads
    rows={}
    for typ in TYPES:
        entries=[]
        for y in STATES:
            losses=sorted(loss_value(typ,CLASS,score,(x,x),(y,y)) for x in STATES)
            entries.append((losses[-1]+losses[-2],losses[-1]+losses[-2]-2*losses[-3]))
        transient=max(max(loss_value(typ,CLASS,score,e,t) for t in all_endpoints)
                      +max(loss_value(typ,CLASS,score,t,e) for t in all_endpoints)
                      for e in heads)
        rows[typ]=(tuple(entries),transient)
    return rows


def tail_cost(q,rows,power=None,*,log_floor=None):
    power=cutoff_power(q) if power is None else power
    B=2**q if log_floor is None else log_floor
    phase=F(1,8)+F(11,B)
    order,near={},{}
    for typ,(entries,T) in rows.items():
        A=sum(row[0] for row in entries)
        Z=sum(row[1] for row in entries)
        order[typ]=F(11,2*B)*A+F(44,B)*phase*Z+F(5,B)*T
        near[typ]=(phase*A/B+F(10,B**2)*T)*type_info(typ)[2]*typed_harmonic(typ,12,power)
    order_charges={key:E*max(order[key+(k,)] for k in (0,2))
                   for key,E in TAIL_ENVELOPES.items()}
    return order,order_charges,near


def prefix_coefficients():
    """Only the fixed prefix clocks and elementary symmetric coefficients."""
    W=R=F(0)
    high=[F(0)]*3
    for r in range(1,PREFIX_CUTOFF+1):
        b,i,k=valuations(r)
        a=divisor_weight(r,b)
        if not a or i==1 or k==1:
            continue
        M=lcm(r,120)
        h,p=axis_clock(3,M)
        j,z=axis_clock(5,M)
        x,y=F(10,3)*(h+F(p,4)),5*(j+F(z,4))
        ell=max(axis_clock(3,r)[1],axis_clock(5,r)[1])
        W+=a
        R+=a*(x+y)/ell
        for idx,d in enumerate((2,3,4)):
            high[idx]+=a*sum(prod(t) for t in combinations((x,y,x,y),d))
    return W,R,tuple(high)


def prefix_charge(q,score,tables,linear_v=None,*,log_floor=None):
    B=2**q if log_floor is None else log_floor
    W,R,high=tables
    pos=max(F(0),max(z for row in score for z in row))
    neg=max(F(0),max(-z for row in score for z in row))
    higher=2*max(pos,neg)*sum(e/B**d for e,d in zip(high,(2,3,4)))
    if linear_v is not None:
        assert pos==0
        return linear_v*F(2**26,B)+higher
    return (2*(pos+neg)*R+20*(pos+neg)*W+48*pos*W)/B+16*pos*W/B**2+higher
