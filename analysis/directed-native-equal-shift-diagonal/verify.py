"""Cold replay of the directed physical equal-shift bound."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt

from diagonal import (
    BASE, PRECISION, diagonal_budget, floor_sum, harmonic_upper, label_data,
    majorant, norm_divisor_sieve, reduce_mark, weight,
)
from finite_arithmetic import label_grid
from frozen_input import frozen_score, small_labels
from pair_input import STATES
from transfer_input import CLASS, norm_count

KINDS=("drop","unweighted","weighted")
MARGIN=F("0.000031255556441")


def interval(lo,hi,places=17):
    scale=10**places
    def decimal(n):
        whole,rest=divmod(abs(n),scale)
        sign="-" if n<0 else ""
        return f"{sign}{whole}.{rest:0{places}d}"
    a,b=(lo*scale).__floor__(),(hi*scale).__ceil__()
    return f"[{decimal(a)}, {decimal(b)}]"


def display(label,q,places=17):
    print(label,interval(q,q,places),flush=True)


def square(x):
    return x>=0 and isqrt(x)**2==x


def small_convolution():
    a=norm_divisor_sieve(512)
    convolution=[0]*len(a)
    for n in range(1,len(a)):
        for d in range(1,len(a)):
            if n*d>=len(a):
                break
            convolution[n*d]+=a[n]*a[d]
    for n in range(1,len(a)):
        canonical=norm_count(n)
        boundary=square(n) or (n%2==0 and square(n//2))
        assert 2*canonical==a[n]+boundary
        assert a[n]**2<=convolution[n]
    assert norm_count(1)**2>F(convolution[1],4)
    print("Gaussian divisor and convolution controls PASS, including axis correction",flush=True)

    T,M=2*BASE,30
    by_residue=[0]*M
    for q,value in enumerate(norm_divisor_sieve(T)[1:],1):
        by_residue[q%M]+=(PRECISION*value+q-1)//q
    assert all(F(a,PRECISION)<=b for a,b in zip(by_residue,harmonic_upper(T*T,M)))
    print("Direct mod-30 harmonic tail check PASS through 131072",flush=True)


def native(weights):
    for X in (F(188)+F(3,4),F(94)+F(1,4)):
        for L,U in ((0,X//1),(X//1,2*X//1)):
            up,low,repeats,N=label_data(L,U)
            labels=small_labels(U)
            assert N==len(labels)
            reference=Counter((STATES[x],s%360) for _,_,s,x in labels)
            assert dict(reference)=={key:n for key,(n,_) in up.items()}
            for data,C in ((up,U),(low,L)):
                for (tag,r),(n,b) in data.items():
                    s=[s for _,_,s,x in labels if STATES[x]==tag and s%360==r and s<=C]
                    d,_,_=reduce_mark(r)
                    assert (n,b)==(len(s),sum(s))
                    assert floor_sum(n,b,C,r,d)==sum((C-t)//d for t in s)
            true_repeats=defaultdict(set)
            values=defaultdict(list)
            for c,d,s,x in labels:
                true_repeats[s].add((c,d))
                values[s].append(weights[x])
            assert repeats=={s:x for s,x in true_repeats.items() if len(x)>1}
            assert repeats[28]=={(1,2),(3,0)}
            assert [STATES[x] for _,_,s,x in labels if s==28]==[28,52]
            for s in values:
                d,M,r=reduce_mark(s)
                count=sum(norm_count(n-s)**2 for n in range(L+1,U+1)
                          if n%60==CLASS and n>s)
                a,b=max(0,(L-s)//d),(U-s)//d
                reduced=sum(norm_count(k)**2 for k in range(a+1,b+1) if k%M==r)
                assert count==reduced
                slope,error=majorant(U,M,r)
                assert reduced<=slope*(b-a)+error
            for kind in KINDS:
                direct=F(0)
                zero=F(0)
                for s,v in values.items():
                    coeff=weight(kind,v)
                    direct+=coeff*sum(norm_count(n-s)**2 for n in range(L+1,U+1)
                                      if n%60==CLASS)
                    if L<s<=U and s%60==CLASS:
                        zero+=coeff
                scale=(U-L)*N**2
                cap,_,_,atom=diagonal_budget(L,U,weights,kind,(up,low,repeats,N))
                assert atom==zero/scale and direct/scale>=-cap
            print(f"Native ({L},{U}] exact diagonal, ordered repeats, residues and zero atom PASS",
                  flush=True)
    assert reduce_mark(6)==(2,30,1) and norm_count(8-6)==norm_count(1)==1
    assert reduce_mark(8)==(36,5,0) and norm_count(188-8)==norm_count(5)==1
    assert reduce_mark(28)==(4,15,10) and norm_count(68-28)==norm_count(10)==1
    assert norm_count(6)==0 and norm_count(0)==1


def main():
    assert __debug__
    small_convolution()
    _,weights,_=frozen_score()
    native(weights)
    X=F(2**2048)+F(3,4)
    cuts=((0,X//1),(X//1,(2*X)//1))
    assert tuple(U-L for L,U in cuts)==(2**2048,2**2048+1)
    for i,(L,U) in enumerate(cuts):
        grid=label_data(L,U)
        _,_,repeats,N=grid
        assert repeats=={28:{(1,2),(3,0)}}
        assert N==label_grid(U).size
        print(f"{'Initial' if i==0 else 'Dyadic'} cut, N={N}, W=2^2048+{i}, "
              "one distinct-label coincidence at 28.",flush=True)
        bounds={}
        for kind in KINDS:
            total,main,error,atom=diagonal_budget(L,U,weights,kind,grid)
            bounds[kind]=total
            assert total==main+error-atom
            display(f"  {kind} diagonal allowance",total)
            display("    diagonal remainder",error,25)
            print("    exact zero atom sign", (atom>0)-(atom<0),flush=True)
        old=(F("0.0027437073490151"),F("0.0054927416359450"))[i]
        assert bounds["drop"]<old/(7900 if i==0 else 15000)
        assert bounds["drop"]<(F("3.468e-7"),F("3.478e-7"))[i]
        assert bounds["weighted"]<(F("2.677e-6"),F("2.685e-6"))[i]
        assert bounds["drop"]<MARGIN
        assert bounds["weighted"]<bounds["drop"]+bounds["unweighted"]
        display("  direct weighted saving over two separate diagonal allowances",
                bounds["drop"]+bounds["unweighted"]-bounds["weighted"])


if __name__=="__main__":
    main()
