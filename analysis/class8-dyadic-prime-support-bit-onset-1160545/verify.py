"""Exact finite first-moment and phase-tail ledger for the original class-8 cuts."""
from fractions import Fraction as F
from itertools import product

from adaptive_input import DROP_LO,DROP_HI,cutoff_power,interval
from arithmetic import lower_upper_mu
from diagonal import norm_residues
from finite_arithmetic import label_grid, powers
from frozen_input import frozen_score, small_labels
from native_tail import TYPES,type_info,typed_harmonic
from pair_input import STATES
from phase_bounds import deviations,first_cost,first_table,prefix_coefficients,prefix_charge,tail_cost,tail_rows
from phase_model import DIRECTED_SCALE,kernel_tables,prefix_matrix
from ray_optimizer import contract,negated,upper_margin
from repeat_uniform import TINY,repeat_cost
from signed_tail import features,loss_parts
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS,COARSE_CAP,phase_tag

TARGET=F(217,250)
LINEAR_26=sum(map(F,("0.000000000105521738","0.000000001100342512","0.000000206542271078")))
OLD_V25=F("0.002266513666202790")


def show(name,value):
    print(name,interval(value),flush=True)


def geometric_controls(q=23):
    fourth=(q+4)//4
    assert 4*fourth>=q+1 and 104*2**fourth<=2**(q-6)
    assert 54+5*(q+2)<=2**(q-6) and 53+q+2<=2**(q-6)
    assert 2**(q-6)>=5 and 2**q//32>=81 and 2**q//6>=109 and 2**q//2>=99
    assert 2**q-1>=46
    # The finite list of endpoint types has a genuine preperiod.
    rho=norm_residues(60)
    assert phase_tag(0,1)==86 and 1+5==6 and rho[(8-6)%60]==4*rho[(8-86)%60]>0
    # Replacing the upper finite phase mass by its limiting value can lose a row.
    epsilon=F(1,100)
    assert (F(1,8)+epsilon)*F(3)>F(1,8)*F(3)
    print("Directed conductor extension, actual preperiod marks and phase-overflow control PASS",flush=True)


def finite_first_control(weights):
    rho=norm_residues(60)
    by_tag=dict(zip(STATES,weights))
    g=first_table(weights)
    for j,k in product(range(4),range(2)):
        C,D=8+j,6+k
        ua=(F(0),)+(F(1,4),)*4
        va=(F(0),)+(F(1,2),)*2
        u=tuple(a+b/(C+1) for a,b in zip(ua,deviations(4)[j]))
        v=tuple(a+b/(D+1) for a,b in zip(va,deviations(2)[k]))
        expanded=sum(u[c]*v[d]*g[c][d] for c,d in product(range(5),range(3)))
        actual=sum(by_tag[phase_tag(c,d)]*rho[(CLASS-3**c-5**d)%60]
                   for c,d in product(range(C+1),range(D+1)))/((C+1)*(D+1))
        assert expanded==actual
    X=F(2**40)+F(3,4)
    lower=X//1
    for L,U in ((0,lower),(lower,2*X//1)):
        labels=small_labels(U)
        a,b=powers(3,U),powers(5,U)
        W=U-L
        B=U.bit_length()-1
        q=B.bit_length()-1
        f,_,_,parts,upper=first_cost(q,weights)
        f_value=lambda s,x: weights[x]*rho[(CLASS-s)%60]
        raw=sum(by_tag[phase_tag(c,d)]*rho[(CLASS-u-v)%60]
                for c,u in enumerate(a) for d,v in enumerate(b))/(len(a)*len(b))
        actual=sum(f_value(s,x) for _,_,s,x in labels)/len(labels)
        d_loss=sum(f_value(s,x)*max(0,s-L) for _,_,s,x in labels)/(W*len(labels))
        d_cap=sum(f_value(s,x)*s for _,_,s,x in labels)/(U*len(labels))
        assert d_loss<=d_cap<=parts["physical availability"]
        assert (d_loss==d_cap if L==0 else d_loss<d_cap)
        assert f-raw<=sum(parts[key] for key in ("axis 3 head and cycles","axis 5 head and cycles","product"))
        assert raw-actual<=parts["deleted labels"]
        assert actual-f<=upper
        assert f-actual+d_loss<=sum(parts.values())
    print("Actual finite first-phase expansion and both integer availability cuts PASS",flush=True)


def row_control(score,rows):
    U=2**40+1
    g=label_grid(U)
    fs,ds,_,e,_,tr=features(g)
    q=(U.bit_length()-1).bit_length()-1
    order,_,near=tail_cost(q,rows)
    for typ in TYPES:
        _,surplus,coefficient=loss_parts(typ,CLASS,score,fs,ds,e,tr)
        assert surplus<=order[typ]
        assert coefficient<=near[typ]/(type_info(typ)[2]*typed_harmonic(typ,12,cutoff_power(q)))
    return True


def print_rows(score_names,rows):
    print("Fixed signed row phase order:",",".join(map(str,STATES)),flush=True)
    for name,table in zip(score_names,rows):
        for typ,(phase,heads) in table.items():
            # One directed bracket per exact algebraic row coefficient.
            sums=" ".join(interval(a,8) for a,_ in phase)
            third=" ".join(interval(d,8) for _,d in phase)
            print(f"  {name} {typ}: M_y {sums}; M_y-2L3 {third}; head {interval(heads,8)}",flush=True)


def repeat_allowance(q,score):
    # The same four previous expressions extend once their tiny norm
    # remainder is valid. Each term has degree at most 3 in 1/B.
    # Below q=25 a simple 2^(3(25-q)) cap reuses their pinned block.
    start=max(q,25)
    return 2**(3*(start-q))*sum(repeat_cost(start,score).values())


def weighted_ledger(q,weights,scores,bases,rows,clocks,*,tail_split=None,weighted_prefix=None):
    f,lw,uw,wparts,up=first_cost(q,weights)
    f0,l0,u0,uparts,uup=first_cost(q,(F(1),)*8)
    assert f==f0==F(7,480) and 0<lw<=uw and 0<l0<=u0
    power,reciprocal_cap=tail_split if tail_split is not None else (cutoff_power(q),F(4,2**q))
    errors=[]
    for i,(s,r) in enumerate(zip(scores,rows)):
        _,O,H=tail_cost(q,r,power)
        E=max(abs(x) for row in s for x in row)
        prefix=prefix_charge(q,s,clocks,LINEAR_26 if i==2 else None)
        if i==2 and weighted_prefix is not None:
            prefix=weighted_prefix
        terms={
            "prefix":prefix,
            "physical repeat":repeat_allowance(q,s),
            "phasewise order":sum(O.values()),
            "typed harmonic":sum(H.values()),
            "far reciprocal":F(3,4)*E*reciprocal_cap,
            "unequal-shift analytic":TINY,
        }
        errors.append(terms)
        name=("drop","unweighted","weighted")[i]
        print(f"  {name} phasewise order by (b,i):", " ".join(f"{k}={interval(v)}" for k,v in O.items()),flush=True)
        print(f"  {name} typed harmonic by full type:", " ".join(f"{k}={interval(v)}" for k,v in H.items()),flush=True)
    D,Z,V=bases
    Dlo,Zhi,Vhi=D-sum(errors[0].values()),Z+sum(errors[1].values()),V+sum(errors[2].values())
    relative=Dlo-Zhi*max(F(0),1-(lw/u0)**2)
    norm=60*lw**2/(1+F(1,2**40))
    support=norm/Vhi
    slack=norm/TARGET-Vhi
    assert relative>0
    _,mu_hi=lower_upper_mu()
    assert lw**2/Vhi>(f*mu_hi)**2/(COARSE_CAP-DROP_HI)
    for name,lo,hi,lower_loss,upper_extra in (("weighted",lw,uw,wparts,up),("unweighted",l0,u0,uparts,uup)):
        show(f"  {name} first lower",lo)
        show(f"  {name} first upper",hi)
        for part,value in lower_loss.items():
            show(f"    {name} first lower loss {part}",mu_hi*value)
        show(f"    {name} first upper signed phase allowance",mu_hi*upper_extra)
    for item,value in errors[2].items():
        show(f"  Direct weighted {item}",value)
    show("  Room for weighted errors at 86.8% after the true first moment",norm/TARGET-V)
    show("  Room left at 86.8% after all costs",slack)
    show("  Actual weighted-versus-finite-unweighted quotient margin",relative)
    show("  Certified class-8 support lower bound",support)
    if q==25:
        first_only=norm/OLD_V25
        show("  q=25 first-only control with predecessor weighted second cap",first_only)
        assert first_only>TARGET
    return support,slack


def ledger_inputs(*,geometry_block=23,with_weighted_prefix=False):
    assert __debug__
    geometric_controls(geometry_block)
    f,v,S=frozen_score()
    assert f==F(7,480) and 0<min(v)<=max(v)<2
    Z=tuple(tuple(F(-1) for _ in v) for _ in v)
    V=tuple(tuple(-x*y for y in v) for x in v)
    scores=(S,Z,V)
    finite_first_control(v)
    finite_first_control((F(1),)*8)
    rows=tuple(tail_rows(s) for s in scores)
    assert all(row_control(s,r) for s,r in zip(scores,rows))
    print("Native finite order and harmonic coefficients fit the phase-resolved bounds.",flush=True)
    print_rows(("drop","unweighted","weighted"),rows)
    clocks=prefix_coefficients()
    assert F("0.303438848482974627")<clocks[0]<F("0.303438848482974628")
    tables=kernel_tables(CLASS)
    prefix=prefix_matrix(tables)
    signed_prefix=tuple(contract(prefix,s) for s in scores)
    led=tuple(base-upper_margin(tables,TAIL_ENVELOPES,negated(s),DIRECTED_SCALE)
              for base,s in zip(signed_prefix,scores))
    D,Z0,V0=led
    assert DROP_LO<=D<=DROP_HI
    assert all(abs(x)<=4 for S in scores for row in S for x in row)
    inputs=v,scores,(D,-Z0,-V0),rows,clocks
    return (inputs,-signed_prefix[2]) if with_weighted_prefix else inputs


def main():
    inputs=ledger_inputs()
    results=[]
    for q in (23,24,25):
        print(f"Block q={q} with X>=2^(2^{q}) on both cuts.",flush=True)
        results.append(weighted_ledger(q,*inputs))
    assert results[0][0]<TARGET<results[1][0]<results[2][0]
    assert results[1][0]>F("0.8682621425") and results[2][0]>F("0.8686138903")
    print("The first-only q=25 control and the full phase-resolved ledger are directed.",flush=True)


if __name__=="__main__":
    main()
