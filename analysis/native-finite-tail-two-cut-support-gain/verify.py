"""Exact replay of the native signed-tail and true support comparisons."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt

from arithmetic import lower_upper_mu
from finite_arithmetic import RHO_MAX, axis_clock, integer_availability
from frozen_input import frozen_score, small_labels
from native_tail import Native, T, TAIL_POWER, bounds, far_product, special_product, type_info, typed_harmonic
from pair_input import STATES, divisor_weight, valuations
from phase_model import PREFIX_CUTOFF
from prefix_arithmetic import GROUPS, Grid
from signed_tail import TYPES, features, finite_tail_budget, loss_parts, loss_value
from tail_reference import TAIL_ENVELOPES
from transfer_input import CLASS

MU_LO,MU_HI=lower_upper_mu()
Z_SCORE=tuple(tuple(F(-1) for _ in STATES) for _ in STATES)
COARSE=F("0.002315202")
DROP_LO=F("0.000031255556441")
# Directed inputs from the three cold replay pins.
PRIOR=(
    (F("0.0000772008772964"),F("-0.0020845900838042"),
     F("0.00000034671696387"),F("0.00000243606086924"),F("0.00000267619406488"),
     F("1.333108930e-14")),
    (F("0.0000783825118848"),F("-0.0020955185463012"),
     F("0.00000034776312793"),F("0.00000244390598766"),F("0.00000268458198015"),
     F("5.261015298e-14")),
)


def interval(lo,hi,places=17):
    scale=10**places
    def decimal(n):
        q,r=divmod(abs(n),scale)
        return f"{'-' if n<0 else ''}{q}.{r:0{places}d}"
    return f"[{decimal((lo*scale).__floor__())}, {decimal((hi*scale).__ceil__())}]"


def report(name,value,places=17):
    print(name,interval(value,value,places),flush=True)


def first_bracket(grid,weights):
    root=isqrt(grid.U)
    lattice=2*60**2*RHO_MAX*(F(root+(root*root<grid.U),3)+12)*max(weights)/grid.W
    rho={s:F(sum((x*x+y*y+s-CLASS)%60==0 for x,y in product(range(60),repeat=2)),3600)
         for _,s in GROUPS}
    length=F(0)
    for i,(tag,s) in enumerate(GROUPS):
        value=grid.U*grid.full_count[i]-grid.full_sum[i]
        value-=grid.L*grid.low_count[i]-grid.low_sum[i]
        length+=weights[tag]*rho[s]*value/(grid.W*grid.N)
    return length*MU_LO-lattice,length*MU_HI+lattice


def typ_of(r):
    b,i,k=valuations(r)
    if i==1 or k==1 or 0<b<4:
        return None
    return min(4,b),min(2,i),min(2,k)


def get_divisors(n):
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d!=n:
                yield n//d


def native_far(data,score,L,U):
    """Brute unequal tail on a small cut and compare with the finite envelope."""
    low=64
    labels=small_labels(U)
    stored={}
    exact=F(0)
    for (_,_,s,x),(_,_,t,y) in product(labels,repeat=2):
        gap=abs(s-t)
        if not gap:
            continue
        if gap not in stored:
            stored[gap]=tuple((r,typ_of(r)) for r in get_divisors(gap) if r>low)
        availability=integer_availability(L,U,max(s,t))
        for r,typ in stored[gap]:
            if typ is not None:
                exact+=availability*divisor_weight(r,typ[0])*loss_value(
                    typ,CLASS,score,(STATES[x],s%120),(STATES[y],t%120))
    envelope=F(0)
    for typ in TYPES:
        marked=data.near_and_marked_far(score,typ)[1]
        envelope+=type_info(typ)[2]*marked*special_product(typ)
    envelope*=far_product(U)[0]/isqrt(low)
    assert F(exact,(U-L)*data.N**2)<=envelope
    return exact>0


def controls(score):
    for low,high in ((6,10),(12,14)):
        direct=defaultdict(F)
        for r in range(2**low+1,2**high+1):
            typ=typ_of(r)
            if typ is not None:
                direct[typ]+=F(1,r)
        assert all(direct[typ]<=typed_harmonic(typ,low,high) for typ in TYPES)
    # Same phase and actual mod-120 residue can have different mod-16 marks.
    assert 3+5**2==28 and 3+5**4==628 and 3**5+5**2==268
    assert (628-28)%120==0 and (628-28)%16!=0 and (268-28)%16==0
    assert loss_value((4,0,0),CLASS,score,(28,28),(28,28))>0
    assert [STATES[x] for _,_,s,x in small_labels(628) if s==28]==[28,52]
    # Previous adverse native collision, beyond the prefix.
    s,t,r=8,567772,141941
    assert 3**11+5**8==t and t-s==4*r
    X=F(2*t)+F(3,4)
    seen=False
    for L,U in ((0,X//1),(X//1,2*X//1)):
        n=Native(U)
        p,per_d,_,e,_,tr=features(n.grid)
        labels=small_labels(U)
        assert n.N==len(labels)
        typ=typ_of(r)
        old,extra,_=loss_parts(typ,CLASS,score,p,per_d,e,tr)
        H,_=n.near_and_marked_far(score,typ)
        val=F(0)
        for (_,_,a,x),(_,_,b,y) in product(labels,repeat=2):
            if a==b or (a-b)%r:
                continue
            val+=F(integer_availability(L,U,max(a,b)),U-L)*loss_value(
                typ,CLASS,score,(STATES[x],a%120),(STATES[y],b%120))
        assert val>0 and val/n.N**2<=(old+extra)/axis_clock(3,r)[1]+H
    assert 3+5**6==15628 and (15628-28)%208==0 and typ_of(208)==(4,0,0)
    for L,U in ((0,16000),(16000,32001)):
        seen|=native_far(Native(U),score,L,U)
    assert seen
    # Positive drop alone can lose the comparison when the first moments differ.
    z,d,mv,m0=F(1,10),F(1,100),F(9,100),F(1,10)
    assert d>0 and mv**2/(z-d)<m0**2/z and d<z*(1-(mv/m0)**2)
    print("Native mod-16 mark separation, mod-141941 positive collision, typed harmonics, and brute far tail PASS",flush=True)
    print("Exact unequal-first-moment comparator negative control PASS",flush=True)


def compute(i,L,U,f,v,S,V):
    g=Grid(L,U)
    mlo,mhi=first_bracket(g,v)
    unlo,unhi=first_bracket(g,(F(1),)*8)
    Dp,Zp,Dr,Zr,Vr,Da=PRIOR[i]
    Z_a,V_a=3*Da,3*max(v)**2*Da
    native=Native(U)
    assert native.N==g.N
    D,Z,Wt=(bounds(native,score) for score in (S,Z_SCORE,V))
    old_D=sum(finite_tail_budget(native.grid,CLASS,S,PREFIX_CUTOFF,isqrt(U)+1,4,TAIL_ENVELOPES))
    old_Z=sum(finite_tail_budget(native.grid,CLASS,Z_SCORE,PREFIX_CUTOFF,isqrt(U)+1,4,TAIL_ENVELOPES))
    old_V=sum(finite_tail_budget(native.grid,CLASS,V,PREFIX_CUTOFF,isqrt(U)+1,4,TAIL_ENVELOPES))
    assert old_D>90*sum(D[1:]) and old_Z>90*sum(Z[1:]) and old_V>90*sum(Wt[1:])
    Dlo=Dp-sum(D)-Dr-Da
    Zhi=-Zp+sum(Z)+Zr+Z_a
    Vbase=-(Dp+Zp)+Wt[0]+Vr+V_a
    Vhi=Vbase+sum(Wt[1:])
    direct_comparison=Dlo-Zhi*max(F(0),1-(mlo/unhi)**2)
    reference=COARSE*(mlo/(f*MU_HI))**2
    strong_reference=(COARSE-DROP_LO)*(mlo/(f*MU_HI))**2
    margin=reference-Vbase
    remainder=reference-Vhi
    strong_remainder=strong_reference-Vhi
    assert (COARSE-DROP_LO)*(mlo/(f*MU_LO))**2<Vhi
    certified=mlo**2/Vhi
    coarse_last=(f*MU_HI)**2/COARSE
    j_count=(U-CLASS)//60-(L-CLASS)//60
    print(f"{'Initial' if i==0 else 'Dyadic'} cut, exact N={g.N}, W=2^2048+{i}",flush=True)
    print("  weighted first moment",interval(mlo,mhi),flush=True)
    print("  unweighted first moment",interval(unlo,unhi),flush=True)
    for name,part,prior in (("square drop",D,old_D),("negative unweighted",Z,old_Z),("negative weighted",Wt,old_V)):
        print(f"  {name} tail",flush=True)
        report("    pinned limiting order term",part[0])
        report("    finite order correction",part[1])
        report("    typed marked harmonic charge",part[2])
        report("    far reciprocal-divisor charge",part[3])
        report("    extra finite tail",sum(part[1:]))
        report("    prior extra finite tail",prior)
    report("  weighted signed prefix lower",Dp+Zp)
    report("  direct weighted repeat allowance",Vr)
    report("  weighted unequal-shift analytic allowance",V_a)
    report("  directed square drop lower",Dlo)
    report("  finite unweighted moment upper",Zhi)
    report("  margin over the actual finite unweighted quotient (drop units)",direct_comparison)
    report("  weighted second moment upper",Vhi)
    report("  room for extra tail against the coarse floor",margin)
    report("  remaining room after the extra tail",remainder)
    report("  remaining room against the prior square-drop floor",strong_remainder)
    report("  certified full-denominator support",certified)
    report("  coarse reference full-denominator support upper",coarse_last)
    report("  certified support fraction within class 8",certified*grid_ratio(U-L,j_count))
    assert direct_comparison>0 and remainder>0 and strong_remainder<0
    assert certified>coarse_last


def grid_ratio(W,j_count):
    return F(W,j_count)


def main():
    assert __debug__ and PREFIX_CUTOFF==4096 and TAIL_POWER==62 and T==2**62
    f,v,S=frozen_score()
    V=tuple(tuple(-a*b for b in v) for a in v)
    assert all(V[i][j]==S[i][j]+Z_SCORE[i][j] for i,j in product(range(8),repeat=2))
    controls(S)
    P,k,next_p=far_product(2**2049)
    assert k==230 and next_p==1481 and P<715000
    print(f"Far-product bound < 715000 from {k} primes outside 2, 3, 5, next prime {next_p}",flush=True)
    X=F(2**2048)+F(3,4)
    cuts=((0,X//1),(X//1,2*X//1))
    assert tuple(U-L for L,U in cuts)==(2**2048,2**2048+1)
    for i,(L,U) in enumerate(cuts):
        compute(i,L,U,f,v,S,V)


if __name__=="__main__":
    main()
