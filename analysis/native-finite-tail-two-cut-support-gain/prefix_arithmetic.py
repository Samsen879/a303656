"""Exact cyclic phase histograms and directed finite-prefix contractions."""
from array import array
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import lcm
from operator import mul
from struct import iter_unpack
from sys import byteorder

from finite_arithmetic import powers, integer_availability
from pair_input import STATES, divisor_weight, kernel_numerator, valuations
from phase_model import PREFIX_CUTOFF
from transfer_input import CLASS, phase_tag

H=2**32
ETA=F(1,2**14)
GROUPS=tuple((STATES.index(phase_tag(c,d)),(3**c+5**d)%120)
             for c in range(5) for d in range(3))
ROW=tuple(range(len(GROUPS)))


def group(c,d):
    a=(c%4 or 4) if c else 0
    b=(d%2 or 2) if d else 0
    return 3*a+b


def moduli(cutoff=PREFIX_CUTOFF):
    for r in range(1,cutoff+1):
        b,i,k=valuations(r)
        weight=divisor_weight(r,b)
        if weight and i!=1 and k!=1:
            yield r,(min(4,b),min(2,i),min(2,k)),weight


def summary(a,b,cut):
    """Exact label counts and sums up to the given original shift cutoff."""
    prefix=[[0],[0]]
    for d,y in enumerate(b):
        prefix[d%2].append(prefix[d%2][-1]+y)
    counts=[0]*len(GROUPS)
    sums=[0]*len(GROUPS)
    for c,x in enumerate(a):
        size=bisect_right(b,cut-x)
        if not size:
            continue
        i=group(c,0)
        counts[i]+=1
        sums[i]+=x+1
        ns=((size-1)//2,size//2)
        for parity,count in enumerate(ns):
            j=group(c,2 if parity==0 else 1)
            counts[j]+=count
            sums[j]+=count*x+prefix[parity][count+(parity==0)]-(parity==0)
    return counts,sums


class Grid:
    def __init__(self,L,U):
        assert 0<=L<U and U>=2
        self.L,self.U,self.W=L,U,U-L
        self.a,self.b=powers(3,U),powers(5,U)
        self.full_count,self.full_sum=summary(self.a,self.b,U)
        self.low_count,self.low_sum=summary(self.a,self.b,L)
        self.N=sum(self.full_count)
        self.nrows=len(self.a)
        self.ncols=len(self.b)
        assert 2*H*self.nrows*self.ncols<2**64
        self.deleted=[]
        self.edge=[]
        self.eta=F(0) if L else ETA
        threshold=L+1+(self.eta*self.W).__floor__()
        assert threshold<=U
        for c,x in enumerate(self.a):
            size=bisect_right(self.b,U-x)
            self.deleted.extend((c,d,group(c,d)) for d in range(size,self.ncols))
            start=bisect_right(self.b,(L+1 if L else threshold)-x)
            for d in range(start,size):
                s=x+self.b[d]
                w=(H*(s-L-1))//self.W if L else 0
                self.edge.append((c,d,group(c,d),w,s>threshold))
        self.wa=[H*x//U if L==0 else 0 for x in self.a]
        self.wb=[H*y//U if L==0 else 0 for y in self.b]
        self.round_error=F(1,H) if L else F(2,H)+F(1,self.W)


def encode(line):
    out=array("Q",line)
    assert out.itemsize==8
    if byteorder!="little":
        out.byteswap()
    return int.from_bytes(out.tobytes(),"little")


def folded(packed,r):
    raw=list(x for x, in iter_unpack("<Q",packed.to_bytes(16*r,"little")))
    return [a+b for a,b in zip(raw[:r],raw[r:])]


def axis_rows(powers_r,weights,r,period):
    """Count exponent groups before convolution, including all cycle repeats."""
    rows=[[0]*r for _ in range(period+1)]
    weighted=[[0]*r for _ in rows]
    for e,(x,w) in enumerate(zip(powers_r,weights)):
        i=(e%period or period) if e else 0
        rows[i][x]+=1
        weighted[i][x]+=w
    return tuple(map(encode,rows)),tuple(map(encode,weighted))


def histograms(grid,r):
    a=[x%r for x in grid.a]
    b=[x%r for x in grid.b]
    ax,aw=axis_rows(a,grid.wa,r,4)
    bx,bw=axis_rows(b,grid.wb,r,2)
    base=[folded(u*v,r) for u in ax for v in bx]
    incidence=[folded(aw[i]*v+u*bw[j],r)
               for i,u in enumerate(ax) for j,v in enumerate(bx)]
    terminal=[[0]*r for _ in GROUPS]
    for c,d,g in grid.deleted:
        z=(a[c]+b[d])%r
        base[g][z]-=1
        incidence[g][z]-=grid.wa[c]+grid.wb[d]
    for c,d,g,w,in_terminal in grid.edge:
        z=(a[c]+b[d])%r
        terminal[g][z]+=in_terminal
        incidence[g][z]+=w
    return base,incidence,terminal


def kernel_rows(typ):
    active=[]
    for i,(x,s) in enumerate(GROUPS):
        for j in range(i,len(GROUPS)):
            y,t=GROUPS[j]
            b,v3,v5=typ
            # Collision at r implies these compatibilities. Pruning here is exact.
            if (b and (s-t)%8) or (v3 and (s-t)%3) or (v5 and (s-t)%5):
                continue
            k=kernel_numerator(*typ,CLASS,s,t)
            if k:
                active.append((i,j,x,y,k))
    return active


def dot(a,b):
    return sum(map(mul,a,b))


def matrices(grid,cutoff=PREFIX_CUTOFF):
    mods=tuple(moduli(cutoff))
    common=lcm(*(m for m,_,_ in mods))
    tables={typ:kernel_rows(typ) for typ in {t for _,t,_ in mods}}
    result=[[0]*64 for _ in range(3)]
    for r,typ,coeff in mods:
        a,b,c=histograms(grid,r)
        if r==1:
            assert tuple(map(sum,a))==tuple(grid.full_count)
        weight=16*common*coeff
        assert weight.denominator==1
        w=weight.numerator
        row=[[0]*64 for _ in range(3)]
        for i,j,x,y,k in tables[typ]:
            # Each off-diagonal endpoint pair is charged in both orders.
            factor=1 if i==j else 2
            m=8*min(x,y)+max(x,y)
            row[0][m]+=factor*k*dot(a[i],a[j])
            row[1][m]+=k*(dot(b[i],a[j])+(dot(b[j],a[i]) if i!=j else 0))
            row[2][m]+=factor*k*dot(c[i],c[j])
        for dst,src in zip(result,row):
            for m,count in enumerate(src):
                dst[m]+=w*count
    den=16*720*common*grid.N**2
    return [tuple(F(value,den*(H if i==1 else 1)) for value in row)
            for i,row in enumerate(result)]


def actual_repeats(grid):
    """Unordered pairs of distinct labels with the same actual numeric shift."""
    lookup={power:i for i,power in enumerate(grid.a)}
    for k in range(1,grid.ncols):
        unit=grid.b[k]-1
        c=0
        while unit%3==0:
            c+=1
            unit//=3
        if c>=grid.nrows:
            continue
        for d in range(grid.ncols-k):
            diff=lookup.get(unit+1)
            if diff is not None and c+diff<grid.nrows:
                shift=grid.a[c]+grid.b[d+k]
                if shift<=grid.U:
                    assert shift==grid.a[c+diff]+grid.b[d]
                    yield c,d+k,c+diff,d,shift
            unit*=5


def repeat_matrices(grid,repeats,cutoff=PREFIX_CUTOFF):
    """A diagonal extension correction for the main term, and physical counts."""
    weighted=[[0]*len(GROUPS) for _ in GROUPS]
    counts=[[0]*len(GROUPS) for _ in GROUPS]
    for g in ROW:
        weighted[g][g]=(grid.U+1)*grid.full_count[g]-grid.full_sum[g]
        weighted[g][g]-=(grid.L+1)*grid.low_count[g]-grid.low_sum[g]
        counts[g][g]=grid.full_count[g]
    for c,d,cp,dp,s in repeats:
        i,j=group(c,d),group(cp,dp)
        val=integer_availability(grid.L,grid.U,s)
        weighted[i][j]+=val
        weighted[j][i]+=val
        counts[i][j]+=1
        counts[j][i]+=1
    coefficients=Counter()
    for _,typ,coeff in moduli(cutoff):
        coefficients[typ]+=coeff
    equal=[F(0)]*64
    physical=[0]*64
    for i,(x,s) in enumerate(GROUPS):
        for j,(y,t) in enumerate(GROUPS):
            if not counts[i][j]:
                continue
            assert s==t
            m=8*min(x,y)+max(x,y)
            # h=0 is an artificial collision for every r in this finite prefix.
            kernel=sum(coeff*kernel_numerator(*typ,CLASS,s,t)
                       for typ,coeff in coefficients.items())/720
            equal[m]+=weighted[i][j]*kernel/(grid.W*grid.N**2)
            physical[m]+=counts[i][j]
    return equal,physical


def flatten(score):
    assert all(score[i][j]==score[j][i] for i in range(8) for j in range(8))
    return tuple(score[i][j] for i in range(8) for j in range(8))


def contraction(row,weights):
    return dot(row,weights)


def prefix_bracket(grid,blocks,equal,score):
    base,one,terminal=blocks
    score=flatten(score)
    plus=tuple(max(0,x) for x in score)
    minus=tuple(max(0,-x) for x in score)
    raw=contraction(base,score)
    center=raw-2*contraction(one,score)-contraction(equal,score)
    uncertainty=2*grid.round_error*contraction(base,tuple(map(abs,score)))
    terminal_low=grid.eta*contraction(base,minus)+contraction(terminal,minus)
    terminal_high=grid.eta*contraction(base,plus)+contraction(terminal,plus)
    return center-uncertainty-terminal_low,center+uncertainty+terminal_high,raw,center
