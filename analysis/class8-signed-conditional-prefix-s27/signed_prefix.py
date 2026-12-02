"""Directed signed prefix coefficients for the frozen class-8 scores."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import lcm, prod
from operator import add

from finite_arithmetic import axis_clock
from pair_input import STATES, compatible, divisor_weight, joint_counts, kernel_numerator, valuations
from phase_model import COEFFICIENT_SCALE, PREFIX_CUTOFF
from transfer_input import CLASS, phase_tag

Q=2**32
TAGS=tuple(tuple(STATES.index(phase_tag(c,d)) for d in range(2)) for c in range(4))


def allowed(cutoff=PREFIX_CUTOFF):
    for r in range(1,cutoff+1):
        b,i,k=valuations(r)
        w=divisor_weight(r,b)
        if w and i!=1 and k!=1:
            yield r,(min(4,b),min(2,i),min(2,k)),w


def kernel(typ,z,t):
    return kernel_numerator(*typ,CLASS,z,t) if compatible(*typ,z,t) else 0


def powers_at(base,M,n):
    states=[]
    power=1
    for _ in range(n):
        states.append(power)
        power=power*base%M
    return states


def endpoint(r,c,d,x,y):
    z=x+y
    return TAGS[c%4][d%2],z%120,z%r


def preperiods(r):
    M=lcm(120,r)
    h,p=axis_clock(3,M)
    j,k=axis_clock(5,M)
    x=powers_at(3,M,h+p)
    y=powers_at(5,M,j+k)
    first=Counter(endpoint(r,c,d,x[c],y[d]) for c in range(h) for d in range(j,j+k))
    second=Counter(endpoint(r,c,d,x[c],y[d]) for c in range(h,h+p) for d in range(j))
    assert sum(first.values())==h*k and sum(second.values())==j*p
    return (h,p),(j,k),first,second


class Rows:
    def __init__(self,r,typ,counts,rounded):
        self.r,self.typ,self.counts,self.rounded=r,typ,counts,rounded
        self.cache={}

    def row(self,x,z):
        key=x,z
        if key not in self.cache:
            result=[0]*self.r
            for b,t in enumerate(STATES):
                c=self.rounded[x][b]*kernel(self.typ,z,t)
                if c:
                    result=list(map(add,result,map(c.__mul__,self.counts[b])))
            self.cache[key]=result
        return self.cache[key]


def modulus_coefficients(r,typ,counts,den,heads,rounded):
    (h,p),(j,k),H3,H5=heads
    data=Rows(r,typ,counts,rounded)
    d=COEFFICIENT_SCALE*Q*den
    lowest=highest=None
    pnum=0
    for x,z in enumerate(STATES):
        line=data.row(x,z)
        for value,n in zip(line,counts[x]):
            if n:
                lowest=value if lowest is None else min(lowest,value)
                highest=value if highest is None else max(highest,value)
                pnum+=value*n
    assert lowest is not None and highest is not None
    P=F(pnum,d*den)+F(2,Q)
    osc=F(highest-lowest,d)+F(2,Q)
    head3=sum(n*data.row(x,z)[s] for (x,z,s),n in H3.items())
    head5=sum(n*data.row(x,z)[s] for (x,z,s),n in H5.items())
    q3=max(F(0),h*P-F(head3,d*k))
    q5=max(F(0),j*P-F(head5,d*p))
    head=2*(F(5,3)*q3+F(5,2)*q5)
    cycle=2*osc*(F(5,3)*F(p,4)+F(5,2)*F(k,4))
    g3=F(10,3)*(h+F(p,4))
    g5=5*(j+F(k,4))
    other=tuple(sum(prod(c) for c in combinations((g3,g5,g3,g5),e))
                for e in (2,3,4))
    return head,cycle,other


def score_parts(score):
    plus=max([F(0)]+[a for row in score for a in row])
    minus=max([F(0)]+[-a for row in score for a in row])
    return plus,minus


def prefix_data(scores,cutoff=PREFIX_CUTOFF):
    floorings=[tuple(tuple((Q*a).__floor__() for a in row) for row in S) for S in scores]
    totals=[[F(0)]*5 for _ in scores]
    weight=F(0)
    for r,typ,a in allowed(cutoff):
        count,den=joint_counts(r)
        counts=tuple(count[x] for x in STATES)
        heads=preperiods(r)
        assert heads[0][1]*heads[1][1]==den
        for accum,rounded in zip(totals,floorings):
            h,c,others=modulus_coefficients(r,typ,counts,den,heads,rounded)
            for k,n in enumerate((h,c,*others)):
                accum[k]+=a*n
        weight+=a
    return weight,totals


def prefix_cost(B,score,data,weight):
    plus,minus=score_parts(score)
    h,c,a,b,d=data
    cross=2*max(plus,minus)*(a/B**2+b/B**3+d/B**4)
    return {
        "preperiod":h/B,
        "cycle rows":c/B,
        "quadratic and higher":cross,
        "deleted labels":20*(plus+minus)*weight/B,
        "integer availability":48*plus*weight/B,
        "equal-shift removal":16*plus*weight/B**2,
    }
