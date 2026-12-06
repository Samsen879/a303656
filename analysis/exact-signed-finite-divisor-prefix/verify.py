"""Offline certificate for the finite prefix of the frozen class-8 score."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

from arithmetic import lower_upper_mu
from finite_arithmetic import (
    RHO_MAX, first_moment_cost, integer_availability, label_grid, pair_prefix_cost, square_sum_bound,
)
from frozen_input import frozen_score, small_labels
from pair_input import STATES, joint_counts, kernel_numerator
from phase_model import DIRECTED_SCALE, PREFIX_CUTOFF, kernel_tables, prefix_matrix
from prefix_arithmetic import (
    GROUPS, H, Grid, actual_repeats, contraction, flatten, group,
    histograms, matrices, moduli, prefix_bracket, repeat_matrices,
)
from ray_optimizer import contract, negated, upper_margin
from signed_tail import finite_tail_budget
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, norm_count

UNWEIGHTED_NEGATIVE=tuple(tuple(F(-1) for _ in STATES) for _ in STATES)
MU_LO,MU_HI=lower_upper_mu()


def interval(lo,hi,places=16):
    scale=10**places
    def decimal(n):
        whole,rest=divmod(abs(n),scale)
        sign="-" if n<0 else ""
        return f"{sign}{whole}.{rest:0{places}d}"
    a,b=(lo*scale).__floor__(),(hi*scale).__ceil__()
    return f"[{decimal(a)}, {decimal(b)}]"


def display(label,value,places=16):
    print(label,interval(value,value,places),flush=True)


def first_bracket(grid,weights):
    root=isqrt(grid.U)
    head=root+(root*root<grid.U)
    lattice=2*60**2*RHO_MAX*(F(head,3)+12)*max(weights)/grid.W
    density={s:F(sum((x*x+y*y+s-CLASS)%60==0 for x,y in product(range(60),repeat=2)),3600)
             for _,s in GROUPS}
    norm=F(0)
    for g,(x,s) in enumerate(GROUPS):
        length=grid.U*grid.full_count[g]-grid.full_sum[g]
        length-=grid.L*grid.low_count[g]-grid.low_sum[g]
        norm+=weights[x]*density[s]*length/(grid.W*grid.N)
    return norm*MU_LO-lattice,norm*MU_HI+lattice


def native_controls(v,score):
    counts,den=joint_counts(25)
    dot=sum(a*b for a,b in zip(counts[8],counts[28]))
    assert F(dot,den**2)==F(1,320)
    by_residue=[sum(counts[x][r] for x in STATES) for r in range(25)]
    assert F(sum(a*a for a in by_residue),64*den**2)==F(1,1280)
    assert kernel_numerator(0,0,0,CLASS,6,8)==18
    assert kernel_numerator(0,0,0,CLASS,86,8)==0
    assert score[STATES.index(86)][STATES.index(8)]!=0
    for L,U in ((0,75),(75,150)):
        assert integer_availability(L,U,8)>0
        g=Grid(L,U)
        labels=small_labels(U)
        assert g.N==len(labels)
        assert g.N==label_grid(U).size
        assert [STATES[x] for _,_,s,x in labels if s==28]==[28,52]
        numeric=Counter(s for _,_,s,_ in labels)
        repeated=tuple(actual_repeats(g))
        assert 2*len(repeated)+g.N==sum(v*v for v in numeric.values())
        for r in (1,16,25,27,32):
            actual=histograms(g,r)
            test=[[[0]*r for _ in GROUPS] for _ in range(3)]
            for c,d,s,_ in labels:
                group_id=group(c,d)
                w=(H*(s-L-1))//g.W if L and s>L+1 else g.wa[c]+g.wb[d]
                test[0][group_id][s%r]+=1
                test[1][group_id][s%r]+=w
                test[2][group_id][s%r]+=F(max(0,s-L-1),g.W)>g.eta
            assert list(actual)==test
        cutoff=64
        exact_first=sum(v[x]*norm_count(n-s) for _,_,s,x in labels
                        for n in range(L+1,U+1) if n%60==CLASS)/(g.W*g.N)
        flo,fhi=first_bracket(g,v)
        assert flo<=exact_first<=fhi
        blocks=matrices(g,cutoff)
        eq,physical=repeat_matrices(g,repeated,cutoff)
        assert sum(physical)==sum(v*v for v in numeric.values())
        for S in (score,UNWEIGHTED_NEGATIVE):
            raw=exact=diagonal=F(0)
            changed=False
            for r,typ,coefficient in moduli(cutoff):
                for (_,_,s,x),(_,_,t,y) in product(labels,repeat=2):
                    if (s-t)%r:
                        continue
                    kernel=kernel_numerator(*typ,CLASS,s,t)
                    pinned=kernel_numerator(*typ,CLASS,STATES[x],STATES[y])
                    changed |= bool(kernel and pinned!=kernel and S[x][y])
                    term=coefficient*F(kernel,720)*S[x][y]/g.N**2
                    raw+=term
                    val=term*F(integer_availability(L,U,max(s,t)),g.W)
                    if s==t:
                        diagonal+=val
                    else:
                        exact+=val
            lo,hi,found,_=prefix_bracket(g,blocks,eq,S)
            assert raw==found and diagonal==contraction(eq,flatten(S))
            assert lo<=exact<=hi and changed
        print(f"Native cut ({L},{U}] exact histogram, weighted prefix, two labels of 28, and positive transient control PASS",flush=True)
    print("Native mod-25 joint collision 1/320 versus factorized 1/1280",flush=True)


def cut_score(name,grid,blocks,eq,physical,S,limit,tables):
    bound=label_grid(grid.U)
    B=max(abs(s) for row in S for s in row)
    pred=contract(limit,S)
    lo,hi,raw,center=prefix_bracket(grid,blocks,eq,S)
    finite_loss=pred-lo
    old=B*pair_prefix_cost(bound,grid.L,PREFIX_CUTOFF)
    repeat=contraction(physical,tuple(max(0,-s) for s in flatten(S)))
    repeat*=F(square_sum_bound(grid.U),grid.W*grid.N**2)
    tail=sum(finite_tail_budget(bound,CLASS,S,PREFIX_CUTOFF,isqrt(grid.U)+1,4,TAIL_ENVELOPES))
    tail_base=upper_margin(tables,TAIL_ENVELOPES,negated(S),DIRECTED_SCALE)
    assert max(F(0),finite_loss)<old/10
    if name=="square drop":
        assert finite_loss<F("0.000002")
    print(f"  {name} prefix interval:",interval(lo,hi,16),flush=True)
    display("    exact unweighted joint-law loss",pred-raw)
    display("    additive availability correction",2*contraction(blocks[1],flatten(S)))
    display("    exact artificial equal-main subtraction",contraction(eq,flatten(S)))
    assert raw-center==2*contraction(blocks[1],flatten(S))+contraction(eq,flatten(S))
    display("    directed terminal and rounding reserve",center-lo)
    display("    total directed prefix loss",finite_loss)
    display("    old absolute prefix allowance",old)
    display("    directed physical-repeat allowance",repeat)
    display("    limiting tail allowance",tail_base)
    display("    extra finite tail allowance",tail)
    return finite_loss,repeat,tail


def main():
    assert __debug__
    f,v,S=frozen_score()
    native_controls(v,S)
    tables=kernel_tables(CLASS)
    limit=prefix_matrix(tables)
    X=F(2**2048)+F(3,4)
    cuts=((0,X//1),(X//1,2*X//1))
    assert tuple(U-L for L,U in cuts)==(2**2048,2**2048+1)
    for idx,(L,U) in enumerate(cuts):
        g=Grid(L,U)
        bound=label_grid(U)
        assert (g.N,sum(g.full_sum),len(g.deleted))==(bound.size,bound.shift_sum,bound.deleted)
        repeats=tuple(actual_repeats(g))
        assert len(repeats)<=bound.D*(bound.D+1)//2
        print(f"{'Initial' if idx==0 else 'Dyadic'} cut: N={g.N}, deleted={len(g.deleted)}, distinct-label coincidences={len(repeats)}, edge labels={len(g.edge)}.",flush=True)
        flo,fhi=first_bracket(g,v)
        print("  finite first moment:",interval(flo,fhi,17),flush=True)
        print("  finite minus limiting first:",interval(flo-f*MU_HI,fhi-f*MU_LO,17),flush=True)
        display("  old absolute first allowance",first_moment_cost(bound,L,max(v)))
        blocks=matrices(g)
        eq,physical=repeat_matrices(g,repeats)
        assert sum(physical)==g.N+2*len(repeats)
        cut_score("square drop",g,blocks,eq,physical,S,limit,tables)
        cut_score("negative unweighted",g,blocks,eq,physical,UNWEIGHTED_NEGATIVE,limit,tables)


if __name__=="__main__":
    main()
