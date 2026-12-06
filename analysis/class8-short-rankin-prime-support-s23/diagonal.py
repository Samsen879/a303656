"""Directed classwise diagonal bound for the original A303656 labels."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt

from arithmetic import lower_upper_mu
from finite_arithmetic import ceil_root, powers
from pair_input import STATES
from transfer_input import CLASS, phase_tag

CIRCLE_MU=2*lower_upper_mu()[1]  # upper bound for pi/4
BASE=2**16
PRECISION=2**32


@lru_cache(maxsize=None)
def norm_residues(modulus):
    hits=[0]*modulus
    for x,y in product(range(modulus),repeat=2):
        hits[(x*x+y*y)%modulus]+=1
    assert sum(hits)==modulus**2
    return tuple(F(h,modulus**2) for h in hits)


def norm_divisor_sieve(limit):
    """a(n) = r_2(n)/4 for positive n."""
    values=[0]*(limit+1)
    for d in range(1,limit+1,2):
        chi=1 if d%4==1 else -1
        for n in range(d,limit+1,d):
            values[n]+=chi
    assert min(values)>=0
    return values


@lru_cache(maxsize=None)
def short_harmonic(modulus):
    sums=[0]*modulus
    for d,a in enumerate(norm_divisor_sieve(BASE)[1:],1):
        sums[d%modulus]+=(a*PRECISION+d-1)//d
    return tuple(F(a,PRECISION) for a in sums)


def harmonic_upper(U,modulus):
    """Bounds sum_{u<=sqrt(U), u=b mod M} a(u)/u."""
    head=short_harmonic(modulus)
    if U<=BASE**2:
        return head
    rho=norm_residues(modulus)
    log_ratio=F(7,10)*(F((U-1).bit_length(),2)-(BASE.bit_length()-1))
    error=lambda b: (F(12*modulus,isqrt(BASE))+F(2*modulus**2,BASE))*rho[b]+F(b==0,2*BASE)
    return tuple(head[b]+CIRCLE_MU*rho[b]*log_ratio+error(b) for b in range(modulus))


@lru_cache(maxsize=None)
def majorant(U,modulus,residue):
    """Main slope and absolute remainder for any interval within [0,U]."""
    rho=norm_residues(modulus)
    H=harmonic_upper(U,modulus)
    slope=CIRCLE_MU/2*sum(H[b]*rho[d] for b,d in product(range(modulus),repeat=2)
                           if b*d%modulus==residue)
    R=isqrt(U)
    R+=R*R<U
    q=isqrt(isqrt(U**3))
    q+=q**4<U**3
    tau=2**24*ceil_root(U,3)
    error=56*modulus*q+F(7,2)*(2*modulus**2+1)*R+(tau+F(1,2))*R
    return slope,error


def reduce_mark(shift):
    """Factor out forced 2 and inert 3 scales, retaining actual residue."""
    d=4 if shift%4==CLASS%4 else 2
    M=60//d
    mark=((CLASS-shift)//d)%M
    if mark%3==0:
        d*=9
        M//=3
        mark=((mark//3)*pow(3,-1,M))%M
    return d,M,mark


def summaries(a,b,cut):
    """Counts and actual shift sums by (original tag, shift mod 360)."""
    sums=defaultdict(lambda:[0,0])
    rows=[]
    for j in range(1,7):
        entries=b[j::6]
        totals=[0]
        for v in entries:
            totals.append(totals[-1]+v)
        rows.append((j,entries,totals))
    for c,x in enumerate(a):
        if x+1>cut:
            break
        row=sums[phase_tag(c,0),(x+1)%360]
        row[0]+=1
        row[1]+=x+1
        for d,values,totals in rows:
            n=bisect_right(values,cut-x)
            if n:
                key=(phase_tag(c,d),(x+values[0])%360)
                row=sums[key]
                row[0]+=n
                row[1]+=n*x+totals[n]
    return sums


def repeat_labels(a,b,U):
    """Exhaustive distinct labels sharing each actual original shift."""
    offsets={x:i for i,x in enumerate(a)}
    repeat=defaultdict(set)
    for k in range(1,len(b)):
        unit=b[k]-1
        c=0
        while unit%3==0:
            unit//=3
            c+=1
        if c>=len(a):
            continue
        for d0 in range(len(b)-k):
            delta=offsets.get(unit+1)
            if delta is not None and c+delta<len(a):
                s=a[c]+b[d0+k]
                if s<=U:
                    assert s==a[c+delta]+b[d0]
                    repeat[s].update(((c,d0+k),(c+delta,d0)))
            unit*=5
    return dict(repeat)


def floor_sum(count,shift_sum,cut,residue,d):
    assert 360%d==0
    quotient,remainder=divmod(shift_sum-residue*count,d)
    assert remainder==0
    return count*((cut-residue)//d)-quotient


def weight(kind,values):
    if kind=="drop":
        return len(values)**2-sum(values)**2
    if kind=="unweighted":
        return -len(values)**2
    assert kind=="weighted"
    return -sum(values)**2


def diagonal_budget(L,U,weights,kind,grid=None):
    """Return (adverse normalized cap, main, remainder, exact zero)."""
    if grid is None:
        grid=label_data(L,U)
    up,low,repeats,N=grid
    by_tag=dict(zip(STATES,weights))
    adverse=Counter()
    lengths=Counter()
    zero=F(0)
    for (tag,s),(n,b) in up.items():
        below,k=low.get((tag,s),(0,0))
        d,M,res=reduce_mark(s)
        entry=weight(kind,(by_tag[tag],))
        bad=max(F(0),-entry)
        width=floor_sum(n,b,U,s,d)-floor_sum(below,k,L,s,d)
        assert width>=0
        lengths[M,res]+=bad*width
        adverse[M,res]+=bad*n
        if s%60==CLASS:
            zero+=entry*(n-below)
    for s,labels in repeats.items():
        values=tuple(by_tag[phase_tag(c,e)] for c,e in labels)
        entry=weight(kind,values)
        base=sum(weight(kind,(v,)) for v in values)
        bad=max(F(0),-entry)-sum(max(F(0),-weight(kind,(v,))) for v in values)
        d,M,res=reduce_mark(s)
        width=(U-s)//d-max(0,(L-s)//d)
        lengths[M,res]+=bad*width
        adverse[M,res]+=bad
        if L<s<=U and s%60==CLASS:
            zero+=entry-base
    assert min(lengths.values())>=0 and min(adverse.values())>=0
    total_main=total_error=F(0)
    for (M,res),n in adverse.items():
        slope,error=majorant(U,M,res)
        total_main+=slope*lengths[M,res]
        total_error+=error*n
    scale=(U-L)*N**2
    return ((total_main+total_error-zero)/scale,
            total_main/scale,total_error/scale,zero/scale)


def label_data(L,U):
    a,b=powers(3,U),powers(5,U)
    up,low=summaries(a,b,U),summaries(a,b,L)
    N=sum(n for n,_ in up.values())
    assert N>0
    return up,low,repeat_labels(a,b,U),N
