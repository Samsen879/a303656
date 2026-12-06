"""Cold verifier for the physical-repeat refinement of the signed-prefix ledger."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

from adaptive_input import DROP_HI, DROP_LO, clock_charge, errors, interval, prefix_charges, score_caps
from arithmetic import lower_upper_mu
from diagonal import majorant, reduce_mark
from frozen_input import frozen_score, small_labels
from pair_input import STATES
from phase_model import DIRECTED_SCALE, kernel_tables, prefix_matrix
from ray_optimizer import contract, negated, upper_margin
from repeat_uniform import TINY, mark_line, repeat_cost
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS, COARSE_CAP, norm_count

TARGET=F(217,250)
PREFIX_26=F("0.000000208247328247")
LINEAR_26=F("0.000000000105521738")+F("0.000000001100342512")+F("0.000000206542271078")
HIGHER_26=F("0.000000000499192921")


def show(name,x):
    print(name,interval(x),flush=True)


def v_p(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e


def controls():
    # Fix k=d-d'=2. The candidate with d'=0 gives the original repeat,
    # while d'=1 obeys the valuation screen but 41 is outside the powers of 3.
    k=2
    c=v_p(5**k-1,3)
    unit=(5**k-1)//3**c
    assert c==1 and unit+1==3**2 and 5*unit+1==41
    assert 3**3<41<3**4
    assert (3**c+5**k,3**(c+2)+1)==(28,28)
    for X in (F(188)+F(3,4),F(94)+F(1,4)):
        L=X//1
        for a,U in ((0,L),(L,2*X//1)):
            W=U-a
            assert W>=F(U,2)
            labels=small_labels(U)
            groups=defaultdict(list)
            for c,d,s,x in labels:
                groups[s].append((c,d,x))
            assert [STATES[x] for _,_,x in groups[28]]==[28,52]
            nontransient=temporary=0
            for s,items in groups.items():
                for c,d,x in items:
                    for cp,dp,y in items:
                        if c>=cp:
                            continue
                        assert d>dp and c==v_p(5**(d-dp)-1,3)
                        assert dp==v_p(3**(cp-c)-1,5)
                        if c and dp:
                            assert x==y
                            nontransient+=1
                        else:
                            temporary+=1
            assert nontransient==0 and temporary==1
            # A synthetic cross-tag loss charges both orders of the genuine pair.
            # Assigning the same phase to both labels would make this charge zero.
            s=28
            d,M,j=reduce_mark(s)
            lo=max(0,(a-s)//d)
            hi=(U-s)//d
            positive=sum(norm_count(t)**2 for t in range(lo+1,hi+1) if t%M==j)
            actual=sum(norm_count(n-s)**2 for n in range(a+1,U+1) if n%60==CLASS)
            assert positive==actual
            tags={28,52}
            score=sum(1 for _,_,x in groups[s] for _,_,y in groups[s]
                      if {STATES[x],STATES[y]}==tags)
            assert score==2 and F(score*actual,W*len(labels)**2)>0
            print(f"Native ({a},{U}] ordered distinct pair at 28, actual marked norm count and W={W} PASS",
                  flush=True)
    assert reduce_mark(8)==(36,5,0) and norm_count(188-8)==norm_count(5)==1
    assert reduce_mark(6)==(2,30,1) and norm_count(8-6)==norm_count(1)==1
    assert norm_count(8-2)==0 and norm_count(0)==1
    for U in (2**40,2**40+1):
        B=U.bit_length()-1
        for s in range(0,120,2):
            d,M,j=reduce_mark(s)
            a,b=mark_line(s)
            c,e=majorant(U,M,j)
            assert c/d<=a*B+b
            assert e**6<=2**(27*6)*U**5
    # The pair-error block induction already works at q=25.
    q=25
    assert q+1<=4*(q//2) and 104*2**(q//2)<=2**(q-6)
    assert 54+5*(q+2)<=2**(q-6) and 53+q+2<=2**(q-6)
    assert 2**q//32>=81 and 2**q//2>=99 and 2**q//6>=109
    assert F(25,6)*F(15,8)<8 and 56*30*2+7*(2*30**2+1)+2**26+1<2**27
    print("Positive and near-miss valuation controls, all 60 even residue slopes and q=25 analytic start PASS",
          flush=True)


def ledger(q,f,scores,bases,caps,prefix_weights,prefix_coefficient):
    B=2**q
    first=2*(12+clock_charge(1))/B+TINY
    mu_lo,mu_hi=lower_upper_mu()
    mlo,mhi=f*mu_lo-first,f*mu_hi+first
    assert 0<mlo<mhi
    tails=[errors(q,c,prefix_weights,prefix_coefficient) for c in caps]
    repeat=[repeat_cost(q,S) for S in scores]
    for tail in tails:
        assert tail.pop("physical repeat")>0
    # Preserve the signed weighted prefix. For D and Z use the older
    # clock prices only in the separate relative-quotient comparison.
    tails[2]["prefix"]=PREFIX_26 if q==26 else 2*LINEAR_26+16*HIGHER_26
    total=tuple(sum(t.values())+sum(r.values()) for t,r in zip(tails,repeat))
    D,Z,V=bases
    Dlo,Zhi,Vhi=D-total[0],Z+total[1],V+total[2]
    norm=60*mlo**2/(1+F(1,2**40))
    room=norm/TARGET-Vhi
    budget=norm/TARGET-V
    relative=Dlo-Zhi*(1-(mlo/mhi)**2)
    support=norm/Vhi
    assert relative>0
    assert mlo**2/Vhi>(f*mu_hi)**2/(COARSE_CAP-DROP_HI)
    print(f"Block floor q={q}, uniform envelope for X >= 2^(2^{q}) on both cuts.",flush=True)
    show("  First-moment absolute error",first)
    for key,x in repeat[2].items():
        show(f"  Weighted repeat {key}",x)
    show("  Weighted repeat total",sum(repeat[2].values()))
    for key,x in tails[2].items():
        show(f"  Weighted {key}",x)
    show("  Weighted second-moment upper",Vhi)
    show("  Total room at 86.8% before finite allowances",budget)
    show("  Room at 86.8% with repeats set to zero",budget-sum(tails[2].values()))
    show("  Room at 86.8% with all allowances",room)
    show("  Actual finite relative-quotient margin",relative)
    show("  Class-8 lower support certificate",support)
    return support,room,budget-sum(tails[2].values()),sum(repeat[2].values())


def main():
    assert __debug__
    controls()
    weight,coefficient=prefix_charges()
    f,v,S=frozen_score()
    assert f==F(7,480) and 0<min(v)<=max(v)<2
    Z=tuple(tuple(F(-1) for _ in v) for _ in v)
    V=tuple(tuple(-a*b for b in v) for a in v)
    scores=(S,Z,V)
    tables=kernel_tables(CLASS)
    P=prefix_matrix(tables)
    directed=tuple(contract(P,s)-upper_margin(tables,TAIL_ENVELOPES,negated(s),DIRECTED_SCALE)
                   for s in scores)
    D,Z0,V0=directed
    assert DROP_LO<=D<=DROP_HI
    caps=tuple(score_caps(s,tables) for s in scores)
    assert all(B_S<=4 for B_S,_ in caps)
    results=tuple(ledger(q,f,scores,(D,-Z0,-V0),caps,weight,coefficient) for q in (25,26))
    wrong,good=results
    assert wrong[0]<TARGET<good[0] and wrong[2]<0
    assert good[0]>F("0.8683625866")
    assert good[3]<F("0.000002722687251284")/29000
    print("Both cuts clear 86.8% for every real X >= 2^(2^26).",flush=True)
    print("At q=25 the unchanged nonrepeat ledger falls short even with zero repeat cost.",flush=True)


if __name__=="__main__":
    main()
