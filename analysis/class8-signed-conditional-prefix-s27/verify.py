"""Cold replay of the signed prefix and the exact finite weighted comparison."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm

from adaptive_input import DROP_LO, DROP_HI, TINY, clock_charge, errors, interval, score_caps
from arithmetic import lower_upper_mu
from finite_arithmetic import integer_availability, label_grid, powers
from frozen_input import frozen_score, small_labels
from pair_input import STATES, joint_counts
from phase_model import COEFFICIENT_SCALE, DIRECTED_SCALE, PREFIX_CUTOFF, kernel_tables, prefix_matrix
from ray_optimizer import contract, negated, upper_margin
from signed_prefix import allowed, endpoint, kernel, prefix_cost, prefix_data
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, COARSE_CAP

OLD_28=F("0.000003762864403885")


def show(name,value):
    print(name,interval(value),flush=True)


def exact_pair(score,typ,groups,den):
    ans=F(0)
    for row in groups.values():
        for (x,z),nx in row.items():
            for (y,t),ny in row.items():
                ans+=nx*ny*score[x][y]*kernel(typ,z,t)
    return ans/(COEFFICIENT_SCALE*den**2)


def finite_prefix(L,U,scores):
    B=U.bit_length()-1
    g=label_grid(U)
    a,b=powers(3,U),powers(5,U)
    assert len(a)>=F(3*B,5) and len(b)>=F(2*B,5)
    assert g.deleted_fraction<=F(5,B)
    assert F(2*g.shift_sum,(U-L)*g.size)<=F(24,B)
    eligible=small_labels(U)
    repeated=Counter(s for _,_,s,_ in eligible)
    assert F(sum(n*n for n in repeated.values()),g.size**2)<=F(8,B**2)
    assert [STATES[x] for _,_,s,x in eligible if s==28]==[28,52]

    limits=[F(0)]*len(scores)
    rectangle=[F(0)]*len(scores)
    actual=[F(0)]*len(scores)
    for r,typ,weight in allowed(32):
        lim,den=joint_counts(r)
        law=defaultdict(Counter)
        for x,z in enumerate(STATES):
            for u,n in enumerate(lim[z]):
                if n:
                    law[u][x,z]+=n
        full=defaultdict(Counter)
        for c,x in enumerate(a):
            for d,y in enumerate(b):
                v,z,s=endpoint(r,c,d,x,y)
                full[s][v,z]+=1
        for i,S in enumerate(scores):
            limits[i]+=weight*exact_pair(S,typ,law,den)
            rectangle[i]+=weight*exact_pair(S,typ,full,len(a)*len(b))
            inner=F(0)
            for (_,_,s,x),(_,_,t,y) in product(eligible,repeat=2):
                if s!=t and (s-t)%r==0:
                    inner+=S[x][y]*kernel(typ,s%120,t%120)*integer_availability(L,U,max(s,t))
            actual[i]+=weight*inner/((U-L)*g.size**2*COEFFICIENT_SCALE)
    w,compiled=prefix_data(scores,32)
    for s,parts,limit,raw,observed in zip(scores,compiled,limits,rectangle,actual):
        p=prefix_cost(B,s,parts,w)
        assert limit-raw<=p["preperiod"]+p["cycle rows"]+p["quadratic and higher"]
        assert limit-observed<=sum(p.values())
        if all(x<=0 for row in s for x in row):
            assert p["integer availability"]==p["equal-shift removal"]==0
    print(f"Native ({L},{U}] direct signed prefix, preperiods, both labels of 28 and availability PASS",flush=True)


def negative_controls():
    # With independent fair signs in the limiting law, the conditional rows
    # of F(x,y)=-xy vanish. Finite biased signs give a genuine negative cross term.
    mean=F(3,4)-F(1,4)
    assert -(mean**2)==-F(1,4)<0
    for flag in (-1,1):
        assert sum(-flag*y for y in (-1,1))==0
    # The actual transient 6 has phase tag 86; its kernel with shift 8 changes.
    assert kernel((0,0,0),6,8)==18 and kernel((0,0,0),86,8)==0
    for typ in product((0,4),(0,2),(0,2)):
        for z,t in product(range(0,120,2),repeat=2):
            k=kernel(typ,z,t)
            assert 0<=k<=2*COEFFICIENT_SCALE and k==kernel(typ,t,z)
    print("Negative controls for dropping the product remainder or replacing actual preperiod marks PASS",flush=True)


def comparison(q,f,bases,caps,scores,weight,compiled):
    B=2**q
    first=2*(12+clock_charge(1))/B+TINY
    mu_lo,mu_hi=lower_upper_mu()
    mlo,mhi=f*mu_lo-first,f*mu_hi+first
    assert mlo>0
    tails=[errors(q,c,F(0),F(0)) for c in caps]
    prefixes=[prefix_cost(B,S,p,weight) for S,p in zip(scores,compiled)]
    total=tuple(sum(t.values())+sum(p.values()) for t,p in zip(tails,prefixes))
    D,Z,V=bases
    Dlo,Zhi,Vhi=D-total[0],Z+total[1],V+total[2]
    relative=Dlo-Zhi*(1-(mlo/mhi)**2)
    norm=60*mlo**2/(1+F(1,2**40))
    support=norm/Vhi
    slack=norm/F(217,250)-Vhi
    assert relative>0 and mlo**2/Vhi>(f*mu_hi)**2/(COARSE_CAP-DROP_HI)
    print(f"Block floor q={q} covers both cuts from X=2^(2^{q}).",flush=True)
    show("  First-moment error",first)
    for name,val in prefixes[2].items():
        show(f"  Weighted prefix {name}",val)
    show("  Weighted total prefix",sum(prefixes[2].values()))
    for name,val in tails[2].items():
        if name!="prefix":
            show(f"  Weighted {name}",val)
    show("  Weighted second-moment upper",Vhi)
    show("  Remaining true finite relative-quotient margin",relative)
    show("  Room left at 86.8%",slack)
    show("  Class-8 support lower certificate",support)
    return support,sum(prefixes[2].values())


def main():
    assert __debug__ and PREFIX_CUTOFF==4096
    negative_controls()
    f,v,S=frozen_score()
    assert f==F(7,480) and 0<min(v)<=max(v)<2
    Z=tuple(tuple(F(-1) for _ in v) for _ in v)
    V=tuple(tuple(-a*b for b in v) for a in v)
    finite_prefix(0,188,(S,V))
    finite_prefix(188,377,(S,V))
    scores=(S,Z,V)
    weight,compiled=prefix_data(scores)
    assert weight<F(1)
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    original=tuple(contract(P,s)-upper_margin(tables,TAIL_ENVELOPES,negated(s),DIRECTED_SCALE)
                   for s in scores)
    assert DROP_LO<=original[0]<=DROP_HI
    D,Z0,V0=original
    caps=tuple(score_caps(s,tables) for s in scores)
    assert all(B_S<=4 for B_S,_ in caps)
    results={}
    for q in (26,27,28):
        results[q]=comparison(q,f,(D,-Z0,-V0),caps,scores,weight,compiled)
    assert results[26][0]<F(217,250)<results[27][0]
    assert results[28][0]>F("0.8685568283")
    assert results[28][1]<OLD_28/72
    print("The signed prefix budget clears 86.8% uniformly from s=28.",flush=True)


if __name__=="__main__":
    main()
