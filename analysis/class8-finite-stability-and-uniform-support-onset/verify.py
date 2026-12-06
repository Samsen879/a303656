"""Exact arithmetic replay for the uniform and local class-8 comparisons."""
from fractions import Fraction as F
from itertools import product

from arithmetic import lower_upper_mu
from frozen_input import frozen_score
from phase_model import DIRECTED_SCALE, PREFIX_CUTOFF, kernel_tables, prefix_matrix
from ray_optimizer import contract, negated, upper_margin
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, COARSE_CAP

B0=2**72
ANCHOR_LO=(F("0.01418980261076271"),F("0.01420219230420224"))
HISTORICAL_DROP=F("0.000031255556441")
HISTORICAL_DROP_HI=F("0.000031255556442")


def decimal_interval(lo,hi,places=17):
    scale=10**places
    def fmt(n):
        p,r=divmod(abs(n),scale)
        return f"{'-' if n<0 else ''}{p}.{r:0{places}d}"
    return f"[{fmt((lo*scale).__floor__())}, {fmt((hi*scale).__ceil__())}]"


def show(label,q):
    print(label,decimal_interval(q,q),flush=True)


def cutoffs(X):
    L=X//1
    return ((0,L),(L,(2*X)//1))


def class_size(L,U):
    if U<=L:
        return 0
    return (U-CLASS)//60-(L-CLASS)//60


def local_interval():
    M=2**2048
    p=F(17,1200)
    widths=M,M+1
    costs=((F(1,60)-p,p),(F(2,60)-p,F(1,60)+p))
    max_moves=F(M,600),F(M,900)
    print("Local interval has left radius 2^2048/600 and right radius 2^2048/900.",flush=True)
    for cut,anchor in enumerate(ANCHOR_LO):
        for side,h in enumerate(max_moves):
            margin=(anchor-p)*widths[cut]-costs[cut][side]*h-3
            assert margin>F("0.00000126")*M
            show(f"  cut {cut+1}, {'left' if side==0 else 'right'} endpoint slack / 2^2048",margin/M)
    print("Both cuts exceed 85% within class 8 throughout the closed local interval.",flush=True)


def floor_controls():
    for M in (16,60,188):
        X0=M+F(3,4)
        anchor=cutoffs(X0)
        for j in range(-31,32):
            X=X0+F(j,8)
            h=abs(X-X0)
            for i,((L0,U0),(L,U)) in enumerate(zip(anchor,cutoffs(X))):
                W0=U0-L0
                intersection=class_size(max(L,L0),min(U,U0))
                lost=class_size(L0,U0)-intersection
                direct=len(set(range(L0+1,U0+1,1)).difference(range(L+1,U+1,1))
                           .intersection(n for n in range(L0+1,U0+1) if n%60==CLASS))
                assert lost==direct
                if X>=X0:
                    assert U-L<=W0+h+1
                    assert lost<=((h+1)/60+1 if i else 0)
                else:
                    assert U-L<=W0-h+1
                    assert lost<=((i+1)*h+1)/60+1
                assert class_size(L,U)<=F(U-L,60)+1
    print("Native integer/half-integer endpoint controls and direct class-loss counts PASS.",flush=True)


def constants():
    assert PREFIX_CUTOFF==4096 and sum(TAIL_ENVELOPES.values())<1 and COARSE_CAP==F("0.002315202")
    assert 132==F(11,2)*12*2 and 12+2*12**2==300
    assert 1+12*F(7,10)<F(4)*8/3
    assert 36+5*(120*PREFIX_CUTOFF+20)<=2**22
    assert 2*(132+2**22)<2**24 and 8*3600*13<2**19
    assert 32*(264+25+2**24)<2**30
    assert 24*300*4<=2**15
    assert 2*8*8*43+16*36<=2**13
    assert 2*16*24<=2**10 and 2**10*82<=2**17
    assert 5+3240*12**2<=2**19
    assert 8*16*2880<2**19
    assert 2*2**19*165*2*2**19*2<2**50
    assert 2*2**19*656*2<=2**31
    assert 2**19*20*2*2**24<=2**49
    assert 4*32*2*2**24<=2**32
    assert 2**49+2**32+8+2**22<=2**50
    # The dyadic-block inequalities at q=72 persist when q increases:
    # the RHS doubles, the q-dependent linear terms grow by at most 5,
    # and the fourth-root surrogate grows by a factor at most 2.
    q=B0.bit_length()-1
    assert q==72 and q+1<=4*(q//2)
    assert 104*2**(q//2)<=2**(q-6)
    assert 54+5*(q+2)<=2**(q-6) and 53+q+2<=2**(q-6)
    assert 2**(q-6)>=5
    assert B0//32>=81 and B0//2>=79 and 4*2**36>=82
    assert B0-1>=46  # makes 60 / W <= 2^-40
    first=F(1,2**48)+F(1,2**60)
    second={
        "Prefix":F(1,2**42),
        "Physical repeat":F(1,2**57),
        "Finite order surplus":F(1,2**59),
        "Harmonic tail":F(1,2**19),
        "Far tail":F(1,2**80),
        "Unequal-shift analytic":F(1,2**80),
    }
    print("Growth-envelope constants and their dyadic-block start PASS.",flush=True)
    return first,second


def uniform_comparison(first_error,errors):
    f,v,S=frozen_score()
    assert f==F(7,480) and 0<min(v)<=max(v)<2
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    Z=tuple(tuple(F(-1) for _ in v) for _ in v)
    V=tuple(tuple(-a*b for b in v) for a in v)
    assert all(V[i][j]==S[i][j]+Z[i][j] for i,j in product(range(8),repeat=2))
    assert all(abs(a)<=4 for score in (S,Z,V) for row in score for a in row)
    D0=contract(P,S)-upper_margin(tables,TAIL_ENVELOPES,negated(S),DIRECTED_SCALE)
    Z0=-contract(P,Z)+upper_margin(tables,TAIL_ENVELOPES,negated(Z),DIRECTED_SCALE)
    V0=-contract(P,V)+upper_margin(tables,TAIL_ENVELOPES,negated(V),DIRECTED_SCALE)
    assert HISTORICAL_DROP<=D0<=HISTORICAL_DROP_HI
    mu_low,mu_high=lower_upper_mu()
    mlo=f*mu_low-first_error
    mhi=f*mu_high+first_error
    assert 0<mlo<mhi
    e=sum(errors.values())
    Dlo,Zhi,Vhi=D0-e,Z0+e,V0+e
    quotient_room=Dlo-Zhi*(1-(mlo/mhi)**2)
    weighted_floor=mlo*mlo/Vhi
    class_floor=60*weighted_floor/(1+F(1,2**40))
    stronger=(f*mu_high)**2/(COARSE_CAP-HISTORICAL_DROP_HI)
    assert quotient_room>0 and weighted_floor>stronger
    assert class_floor>F(217,250)
    print("Uniform ledger valid for every real X >= 2^(2^72) and both original cuts.",flush=True)
    show("  First-moment error at most",first_error)
    for name,val in errors.items():
        show(f"  {name} allowance at most",val)
    show("  Limiting weighted second-moment cap",V0)
    show("  Uniform first-moment lower",mlo)
    show("  Uniform weighted second-moment upper",Vhi)
    show("  Remaining relative-quotient margin",quotient_room)
    show("  Certified full-denominator support",weighted_floor)
    show("  Certified class-8 support",class_floor)
    show("  Stronger published comparator on full denominator, upper",stronger)


def main():
    assert __debug__
    floor_controls()
    local_interval()
    first,second=constants()
    uniform_comparison(first,second)


if __name__=="__main__":
    main()
