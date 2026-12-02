"""Exact directed signed prefix remainders, with shared residue classes."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from operator import add
from struct import iter_unpack

from finite_arithmetic import axis_clock
from pair_input import STATES, compatible, divisor_weight, joint_counts, kernel_numerator, valuations
from transfer_input import CLASS, phase_tag

SCORE_SCALE=2**32
REMAINDER_SCALE=2**44
PREFIX_LIMIT=4096
TAG=tuple(tuple(STATES.index(phase_tag(c,d)) for d in range(2)) for c in range(4))


def powers_at(base,modulus,n):
    power=1
    out=[]
    for _ in range(n):
        out.append(power)
        power=power*base%modulus
    return out


def circulant(row,weights):
    """Return sum_v row[(u+v)%r]*weights[v] at every u, by exact packing."""
    r=len(row)
    assert r==len(weights) and r and min(weights)>=0
    minimum=min(row)
    a=[v-minimum for v in row]
    b=[weights[-i%r] for i in range(r)]
    mass=sum(weights)
    ceiling=max(a)*mass
    if not ceiling:
        return [minimum*mass]*r
    width=max(1,(ceiling.bit_length()+7)//8)
    if width<=8:
        width=8
    x=int.from_bytes(b"".join(t.to_bytes(width,"little") for t in a),"little")
    y=int.from_bytes(b"".join(t.to_bytes(width,"little") for t in b),"little")
    raw=(x*y).to_bytes(2*r*width,"little")
    if width==8:
        digits=[t[0] for t in iter_unpack("<Q",raw)]
    else:
        digits=[int.from_bytes(raw[j:j+width],"little") for j in range(0,len(raw),width)]
    offset=minimum*mass
    return [digits[i]+digits[i+r]+offset for i in range(r)]


def projected_bins(powers,head,period,r,phases):
    bins=[[0]*r for _ in range(phases)]
    for i in range(head,head+period):
        bins[i%phases][powers[i]%r]+=1
    return bins


def signed_kernel(typ,z,t):
    return kernel_numerator(*typ,CLASS,z,t) if compatible(*typ,z,t) else 0


def conditions(r,typ,rounded,counts,den):
    """Integer conditional rows for F=rounded score * true local kernel."""
    M=lcm(120,r)
    h,p=axis_clock(3,M)
    j,k=axis_clock(5,M)
    assert (p%4,k%2)==(0,0) and h>=1 and j>=1 and p*k==den
    u=powers_at(3,M,h+p)
    v=powers_at(5,M,j+k)
    bins_u=projected_bins(u,h,p,r,4)
    bins_v=projected_bins(v,j,k,r,2)

    def row(c,d):
        x=TAG[c%4][d%2]
        z=(u[c]+v[d])%120
        line=[0]*r
        for y,t in enumerate(STATES):
            coefficient=rounded[x][y]*signed_kernel(typ,z,t)
            if coefficient:
                line=list(map(add,line,map(coefficient.__mul__,counts[t])))
        return line

    def circ_for_c(c):
        return [circulant(row(c,d),bins_v[d%2]) for d in range(1,3)]

    def circ_for_d(d):
        return [circulant(row(c,d),bins_u[c%4]) for c in range(1,5)]

    by_c={}
    G3=[]
    for c in range(h+p):
        shape=(c%4,u[c]%120)
        if shape not in by_c:
            by_c[shape]=circ_for_c(c)
        G3.append(sum(line[u[c]%r] for line in by_c[shape]))

    by_d={}
    G5=[]
    for d in range(j+k):
        shape=(d%2,v[d]%120)
        if shape not in by_d:
            by_d[shape]=circ_for_d(d)
        G5.append(sum(line[v[d]%r] for line in by_d[shape]))
    return (h,p,G3,720*k*den),(j,k,G5,720*p*den)


def upper_row(axis,weight):
    """Loss by n mod p, with directed rounding compensating the head and remainder."""
    h,p,row,base_den=axis
    denominator=weight.denominator*p*SCORE_SCALE*base_den
    multiplier=REMAINDER_SCALE*weight.numerator
    cyc=sum(row[h:])
    partial=sum(row[:h])
    result=[0]*p
    for j in range(p):
        # The exact signed rounded numerator uses p times the common denominator.
        # The true score is above the floor by <1/SCORE_SCALE, and K<=2.
        a=(h+j)*(cyc+2*p*base_den)-p*partial
        result[(h+j)%p]=-((-multiplier*a)//denominator)
        partial+=row[h+j]
    return result


def combine(groups,shared):
    """Maximize with one common residue n mod shared, relaxing only other alignments."""
    classes=[0]*shared
    for p,row in groups.items():
        factor=gcd(p,shared)
        peaks=[max(row[j::factor]) for j in range(factor)]
        for j in range(shared):
            classes[j]+=peaks[j%factor]
    return max(classes)


def coefficients(score,shared=120):
    rounded=tuple(tuple((SCORE_SCALE*x).__floor__() for x in row) for row in score)
    assert all(0<=x-F(y,SCORE_SCALE)<F(1,SCORE_SCALE)
               for row,floor in zip(score,rounded) for x,y in zip(row,floor))
    groups=(defaultdict(list),defaultdict(list))
    independent=[0,0]
    by_period_controls=({}, {})
    for r in range(2,PREFIX_LIMIT+1):
        b,i,k=valuations(r)
        weight=divisor_weight(r,b)
        if not weight or i==1 or k==1:
            continue
        typ=min(b,4),min(i,2),min(k,2)
        counts,den=joint_counts(r)
        for axis,data in enumerate(conditions(r,typ,rounded,counts,den)):
            p=data[1]
            values=upper_row(data,weight)
            independent[axis]+=max(values)
            if p not in groups[axis]:
                groups[axis][p]=[0]*p
            groups[axis][p]=list(map(add,groups[axis][p],values))
            if r<=64:
                by_period_controls[axis][r]=(p,values)
    merged=[sum(max(row) for row in gs.values()) for gs in groups]
    shared_caps=[combine(gs,shared) for gs in groups]
    assert all(a>=b>=c for a,b,c in zip(independent,merged,shared_caps))
    # A negative cap is valid. Discard that gain before using n_b >= const * B.
    independent,merged,shared_caps=([max(0,c) for c in caps]
                                     for caps in (independent,merged,shared_caps))
    conflict=small_conflict(by_period_controls[0],by_period_controls[1])
    scale=lambda values: (F(10,3)*values[0]+5*values[1])/REMAINDER_SCALE
    return tuple(map(scale,(independent,merged,shared_caps))),conflict


def small_conflict(*cases):
    for axis,data in enumerate(cases):
        for r,(p,row) in data.items():
            for s,(q,other) in data.items():
                if s<=r or p!=q:
                    continue
                separate=max(row)+max(other)
                aligned=max(a+b for a,b in zip(row,other))
                if aligned<separate:
                    return axis,r,s,p,separate-aligned
    raise AssertionError("No small typed alignment conflict")


def native_controls(score):
    from finite_arithmetic import integer_availability, powers
    # Signed cyclic orientation control for the packing.
    assert circulant([-1,4,-3],[2,1,3])==[-7,2,5]
    rounded=tuple(tuple((SCORE_SCALE*x).__floor__() for x in row) for row in score)
    X=F(723,4)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        assert (L,U) in ((0,180),(180,361))
        assert integer_availability(L,U,U)==1
        assert integer_availability(L,U,U+1)==0
        for r in (7,9,13,16,25):
            b,i,k=valuations(r)
            typ=min(b,4),min(i,2),min(k,2)
            counts,den=joint_counts(r)
            M=lcm(120,r)
            h,p=axis_clock(3,M)
            j,q=axis_clock(5,M)
            u=powers_at(3,M,h+p)
            v=powers_at(5,M,j+q)
            for axis,info in enumerate(conditions(r,typ,rounded,counts,den)):
                head,period,row,base_den=info

                def entry(c,d):
                    z=(u[c]+v[d])%120
                    target=(u[c]+v[d])%r
                    x=TAG[c%4][d%2]
                    return sum(rounded[x][y]*signed_kernel(typ,z,t)*counts[t][target]
                               for y,t in enumerate(STATES))

                for e in range(head+period):
                    direct=sum(entry(e,d) for d in range(j,j+q)) if axis==0 else sum(
                        entry(c,e) for c in range(h,h+p))
                    assert row[e]==direct
                n=len(powers(3 if axis==0 else 5,U))
                # For a small cut the complete-head formula is used only where valid.
                assert n>=head
                cycle=F(sum(row[head:]),period)
                partial=n-head
                actual=sum(row[:head])+sum(row[head+e%period] for e in range(partial))
                exact=F(n*cycle-actual,SCORE_SCALE*base_den)*divisor_weight(r,b)
                assert exact<=F(upper_row(info,divisor_weight(r,b))[n%period],REMAINDER_SCALE)
    assert phase_tag(0,1)==86 and signed_kernel((0,0,0),6,8)==18
    assert combine({4:[4,0,0,0],8:[0,5,0,0,0,0,0,0]},4)==5


def exact_conflict(score, conflict):
    axis,r,s,p,_=conflict

    def exact_row(modulus):
        b,i,k=valuations(modulus)
        typ=min(b,4),min(i,2),min(k,2)
        M=lcm(120,modulus)
        h,p3=axis_clock(3,M)
        j,p5=axis_clock(5,M)
        u=powers_at(3,M,h+p3)
        v=powers_at(5,M,j+p5)
        counts,den=joint_counts(modulus)
        weight=divisor_weight(modulus,b)

        def entry(c,d):
            z=(u[c]+v[d])%120
            a=(u[c]+v[d])%modulus
            x=TAG[c%4][d%2]
            return sum(score[x][y]*signed_kernel(typ,z,t)*counts[t][a]
                       for y,t in enumerate(STATES))

        if axis==0:
            row=[sum(entry(c,d) for d in range(j,j+p5))/(720*p5*den) for c in range(h,h+p3)]
            head=sum(entry(c,d) for c in range(h) for d in range(j,j+p5))/(720*p5*den)
            h0=h
        else:
            row=[sum(entry(c,d) for c in range(h,h+p3))/(720*p3*den) for d in range(j,j+p5)]
            head=sum(entry(c,d) for c in range(h,h+p3) for d in range(j))/(720*p3*den)
            h0=j
        assert len(row)==p
        mean=sum(row)/p
        out=[F(0)]*p
        for j0 in range(p):
            out[(h0+j0)%p]=weight*((h0+j0)*mean-head-sum(row[:j0]))
        return out

    a,b=exact_row(r),exact_row(s)
    saving=max(a)+max(b)-max(x+y for x,y in zip(a,b))
    assert saving>0
    return saving
