"""Marked joint row caps for the signed prefix restriction."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from struct import iter_unpack

from balanced_fibre import RECORDS,signed_kernel
from finite_arithmetic import axis_clock,integer_availability,powers
from pair_input import divisor_weight,valuations
from phase_bounds import deviations
from phase_model import PREFIX_CUTOFF
from projected_prefix import axis_laws
from transfer_input import phase_tag

ROUND=2**32


def power_length(base,U):
    """Exact count of exponents e>=0 with base**e <= U."""
    lo,hi=0,U.bit_length()
    while hi-lo>1:
        m=(lo+hi)//2
        if base**m<=U:
            lo=m
        else:
            hi=m
    assert base**lo<=U<base**(lo+1)
    return lo+1


def minimal_lengths(B):
    return tuple(power_length(base,2**B) for base in (3,5))


def dominating_bins(base,r,length):
    """Integer bins of a marked empirical dominator, with its denominator."""
    M=lcm(120,r)
    h,p=axis_clock(base,M)
    assert length>=h and h>=1
    groups=defaultdict(lambda:[0]*r)
    phase_period=4 if base==3 else 2
    z=1
    for e in range(h+p):
        if e<h:
            atom=p
        else:
            atom=length+max(0,p-h-(e-h)-1)
        groups[e%phase_period,z%120][z%r]+=atom
        z=z*base%M
    return groups,p*length


def packed_joint(r,lengths):
    """Exact joint mass arrays by original tag, actual mark and r-residue."""
    left,a=dominating_bins(3,r,lengths[0])
    right,b=dominating_bins(5,r,lengths[1])
    max_coefficient=max(map(sum,left.values()))*max(map(sum,right.values()))
    width=max(8,(max_coefficient.bit_length()+7)//8)

    def pack(bins):
        return {g:int.from_bytes(b"".join(v.to_bytes(width,"little") for v in values),"little")
                for g,values in bins.items()}

    left,right=pack(left),pack(right)
    joint={}
    for ((c,u),n),((d,v),m) in product(left.items(),right.items()):
        key=phase_tag(c,d),(u+v)%120
        raw=(n*m).to_bytes(2*r*width,"little")
        if width==8:
            digits=[v for v, in iter_unpack("<Q",raw)]
        else:
            digits=[int.from_bytes(raw[j:j+width],"little") for j in range(0,len(raw),width)]
        cyclic=[digits[i]+digits[i+r] for i in range(r)]
        if key not in joint:
            joint[key]=cyclic
        else:
            joint[key]=[x+y for x,y in zip(joint[key],cyclic)]
    assert joint.keys()==RECORDS
    return joint,a*b


def rounded_kernel(score,typ):
    exact={(x,y):signed_kernel(typ,score,x,y) for x,y in product(RECORDS,repeat=2)}
    assert all(k==exact[y,x] for (x,y),k in exact.items())
    return tuple({(x,y):(ROUND*max(F(0),direction*k)).__ceil__()
                  for (x,y),k in exact.items()} for direction in (1,-1))


def marked_maxima(joint,matrix):
    """Sum opposing marks before maximizing their common reachable residue."""
    out={}
    for x,bins in joint.items():
        active=[(matrix[x,y],v) for y,v in joint.items() if matrix[x,y]]
        out[x]=max((sum(m*a[z] for m,a in active)
                    for z,m in enumerate(bins) if m),default=0)
    return out


def directed_rows(score,B):
    lengths=minimal_lengths(B)
    tables={}
    positive={x:F(0) for x in RECORDS}
    negative={x:F(0) for x in RECORDS}
    separate=[F(0),F(0)]
    for r in range(1,PREFIX_CUTOFF+1):
        b,i,k=valuations(r)
        scalar=divisor_weight(r,b)
        if not scalar or i==1 or k==1:
            continue
        typ=min(b,4),min(i,2),min(k,2)
        if typ not in tables:
            tables[typ]=rounded_kernel(score,typ)
        joint,den=packed_joint(r,lengths)
        gain=scalar/(ROUND*den)
        for side,(table,total) in enumerate(zip(tables[typ],(positive,negative))):
            values=marked_maxima(joint,table)
            for x,maximum in values.items():
                total[x]+=gain*maximum
            separate[side]+=gain*max(values.values())
    assert all(max(v.values())<=z for v,z in zip((positive,negative),separate))
    return positive,negative,tuple(separate)


def positive_boundary(rows):
    """Joint terminal-phase coefficients for deletion and physical availability."""
    g=tuple(tuple(rows[phase_tag(c,d),(3**c+5**d)%120] for d in range(3))
            for c in range(5))
    assert all(0<=v<1 for row in g for v in row)
    by_3=tuple(sum(row[1:])/2 for row in g)
    by_5=tuple(sum(g[c][d] for c in range(1,5))/4 for d in range(3))
    e3=max(F(0),max(sum(x*y for x,y in zip(row,d)) for row in g for d in deviations(2)))
    e5=max(F(0),max(sum(g[c][d]*e[c] for c in range(5))
                      for d,e in product(range(3),deviations(4))))

    def terminal(base,positive):
        p=len(positive)
        return max(positive[t]+sum(positive[(t-j)%p]/base**j for j in range(p))
                   /(1-F(1,base**p)) for t in range(p))

    a=2*(F(5,3)*terminal(3,by_3[1:])+F(5,2)*terminal(5,by_5[1:]))
    b=F(25,3)*(F(5,2)*e3+F(9,4)*e5)
    return a,b


def signed_prefix(B,ledger,rows,limiting_raw,*,joint=True):
    assert B>=4096
    from signed_endpoint import drop_prefix_cost
    old=drop_prefix_cost(B,ledger.scores[0],ledger.clocks,ledger.signed_caps)
    old["signed raw linear"]=ledger.linear_cost/B
    old["projected raw higher"]=sum(x/B**k for k,x in enumerate(ledger.signed_cost,2))
    raw_error=old["signed raw linear"]+old["projected raw higher"]
    assert limiting_raw>raw_error
    if not joint:
        return old
    positive,_,_=rows
    a,b=positive_boundary(positive)
    TINY=F(1,2**80)
    assert F(4,2**B)<TINY
    norm=(1+F(5,B))**2
    return {
        "signed raw linear":old["signed raw linear"],
        "projected raw higher":old["projected raw higher"],
        "joint positive boundary":norm*(a/B+b/B**2+TINY),
        "positive equal shifts":old["positive equal shifts"],
    }


def native_controls(score):
    from collections import Counter

    s,t=(86,6),(8,8)
    actual=signed_kernel((0,0,0),score,s,t)
    assert actual < 0 and signed_kernel((0,0,0),score,(86,86),t)==0
    X=F(723,4)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        W=U-L
        lengths=tuple(len(powers(b,U)) for b in (3,5))
        assert W in (180,181)
        assert integer_availability(L,U,8)>0
        assert actual*F(integer_availability(L,U,8),W)<0
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0
        labels=[(c,d,3**c+5**d) for c,d in product(range(lengths[0]),range(lengths[1]))]
        assert sorted(phase_tag(c,d) for c,d,a in labels if a==28)==[28,52]
        for r in (1,7,9,16,25):
            joint,den=packed_joint(r,lengths)
            M=lcm(120,r)
            lists=[]
            for base,n in zip((3,5),lengths):
                h,p=axis_clock(base,M)
                dom=[p if e<h else n+max(0,p-e-1) for e in range(h+p)]
                empirical=dict(axis_laws(base,M,n)[0])
                for index,delta in axis_laws(base,M,n)[1]:
                    empirical[index]=empirical.get(index,F(0))+delta
                assert all(F(0)<=v<=F(dom[e],p*n) for e,v in empirical.items())
                lists.append(dom)
            direct=Counter()
            for (c,a),(d,b) in product(enumerate(lists[0]),enumerate(lists[1])):
                v=pow(3,c,M)+pow(5,d,M)
                direct[(phase_tag(c,d),v%120),v%r]+=a*b
            assert all(row[z]==direct[x,z] for x,row in joint.items() for z in range(r))
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            for sign,table in zip((1,-1),rounded_kernel(score,typ)):
                caps=marked_maxima(joint,table)
                for c,d,a in labels:
                    x=phase_tag(c,d),a%120
                    exact=sum(max(F(0),sign*signed_kernel(typ,score,x,(phase_tag(e,f),v%120)))
                              for e,f,v in labels if (a-v)%r==0)
                    assert exact/(lengths[0]*lengths[1])<=F(caps[x],ROUND*den)
    print("Exact joint bins, both signed directions, two physical cuts and the mark-alias control PASS.")
