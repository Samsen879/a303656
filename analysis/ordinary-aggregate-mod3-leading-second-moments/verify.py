#!/usr/bin/env python3
"""Exact mod-3 aggregate second-moment intervals and mod-60 support certificate."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import floor, isqrt
from struct import iter_unpack

from order_input import MODULUS_CUTOFF, by_order, cycle, weight


def residue_weight(q):
    return weight(q)/q


def folded_counts(left,right,q):
    def pack(seq):
        digits=bytearray(2*q)
        for v in seq:
            digits[2*v]=1
        return int.from_bytes(digits,"little")
    assert min(len(left),len(right))<2**16
    integer=pack(left)*pack(right)
    digits=[v for v, in iter_unpack("<H",integer.to_bytes(4*q,"little"))]
    ans=[digits[i]+digits[i+q] for i in range(q)]
    assert sum(ans)==len(left)*len(right)
    return ans


def joint_base(q):
    # For q prime to 3 retain d parity from the same exponent as 5**d mod q.
    # Eventual shifts are 1 mod 3 for even d and 2 mod 3 for odd d.
    assert q%3
    left=cycle(3,q)
    seen, v={},1%q
    while v not in seen:
        seen[v]=len(seen)
        v=5*v%q
    offset=seen[v]
    right=list(seen)[offset:]
    if len(right)%2:
        p1=p2=folded_counts(left,right,q)
        denominator=2*len(left)*len(right)
    else:
        p1=folded_counts(left,right[offset%2::2],q)
        p2=folded_counts(left,right[1-offset%2::2],q)
        denominator=len(left)*len(right)
    assert 2*sum(p1)==2*sum(p2)==denominator
    sq=denominator**2
    result=(F(sum(v*v for v in p1),sq),F(sum(v*v for v in p2),sq),
            F(2*sum(a*b for a,b in zip(p1,p2)),sq))
    if q<=31:
        direct1,direct2=Counter(),Counter()
        length=len(right) if len(right)%2==0 else 2*len(right)
        for a,d in product(left,range(offset,offset+length)):
            (direct1 if d%2==0 else direct2)[(a+pow(5,d,q))%q]+=1
        assert p1==[direct1[r] for r in range(q)] and p2==[direct2[r] for r in range(q)]
    return result


def intervals():
    lower=[F(0)]*3
    envelope_base=envelope_deep=F(0)
    for q in range(1,MODULUS_CUTOFF+1):
        a=residue_weight(q)
        if not a:
            continue
        u=q
        while u%3==0:
            u//=3
        bound=F(1,len(cycle(3,u)))
        if q%3:
            k1,k2,mixed=joint_base(q)
            assert k1+k2+mixed<=bound
            lower[0]+=a*F(2,3)*(k1+k2+mixed)
            lower[1]+=a*(mixed/6+F(2,3)*k2)
            lower[2]+=a*(mixed/6+F(2,3)*k1)
            assert mixed/6+F(2,3)*max(k1,k2)<=bound/3
            envelope_base+=a*bound
        if q%9==0:
            counts=folded_counts(cycle(3,q),cycle(5,q),q)
            denominator=sum(counts)
            assert all(v==0 for v in counts[0::3])
            for j in (1,2):
                assert 2*sum(counts[j::3])==denominator
                mass=F(sum(v*v for v in counts[j::3]),denominator**2)
                assert mass<=bound/2
                lower[j]+=a*mass
            envelope_deep+=a*bound

    smooth,residual=by_order()
    envelope_upper=smooth[1]+residual[1]+F(3773,8*122880)
    tail_base=envelope_upper-envelope_base
    tail_deep=envelope_upper/6-envelope_deep
    assert tail_base>0 and tail_deep>0
    upper=[lower[0]+F(2,3)*tail_base]+[lower[j]+tail_base/3+tail_deep/2 for j in (1,2)]
    rounded=(F(99537873191,10**12),F(42208741467,10**12),F(42315221375,10**12))
    assert all(a<b for a,b in zip(upper,rounded))
    assert all(a>b for a,b in zip(lower,[F(x,10**12) for x in (95293024798,39024695549,39131175457)]))
    print("base envelope tail " + fixed(tail_base))
    print("deep envelope tail " + fixed(tail_deep))
    for j,(a,b) in enumerate(zip(lower,upper)):
        print(f"n mod 3={j} prefix={fixed(a)} upper={fixed(b)}")
    return rounded


def fixed(n):
    scale=10**12
    lo,rem=divmod(n.numerator*scale,n.denominator)
    hi=lo+bool(rem)
    return f"[{lo//scale}.{lo%scale:012d}, {hi//scale}.{hi%scale:012d}]"


def support(caps):
    f=[]
    rho4=(F(1,4),F(1,2),F(1,4),F(0))
    for n in range(60):
        a3=F(4,9) if n%3==0 else F(5,18)
        e5=F(4,25)+F(1,10)*(n%5 in (1,4))
        o5=F(4,25)+F(1,10)*(n%5 in (2,3))
        f.append(a3*(rho4[(n-2)%4]*e5+rho4[n%4]*o5)/2)
    assert sum(f)==1
    norm=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    shifts=[(a+b)%60 for a in cycle(3,60) for b in cycle(5,60)]
    assert f==[F(sum(norm[(j-s)%60] for s in shifts),3600*len(shifts)) for j in range(60)]

    pi_lo=4*sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for d in (2,3) for k in range(24))
    pi_hi=pi_lo+4*sum(F(1,49*d**49) for d in (2,3))
    mu_lo,mu_hi=(pi_lo/8)**2,(pi_hi/8)**2
    total=F(0)
    for j,cap in enumerate(caps):
        group=f[j::3]
        cut=F(7,300) if j==0 else F(13,720)
        active=[v for v in group if v>=cut]
        free=[v for v in group if v<cut]
        K=60*sum(v*v for v in active)
        b=sum(free)
        assert 60*max(free) < (cap/mu_hi-K)/b <= (cap/mu_lo-K)/b < 60*min(active)
        val=F(len(active),60)+mu_lo*b*b/(cap-mu_lo*K)
        total+=val
        print(f"group={j}, active={len(active)}, remaining mass={b}, floor coefficient={K}, support={fixed(val)}")
    assert F(87494055,10**8)<total<F(87494056,10**8)
    print("mod-60 support lower certificate with separate mod-3 budgets "+fixed(total))
    print("support lower certificate exceeds 87.494055%")


def sigma(n):
    return sum(F(1,d) for d in range(1,n+1) if n%d==0)


def pair_terms(s,t):
    h=abs(s-t)
    assert h>0 and h%2==0
    odd=h
    while odd%2==0:
        odd//=2
    twopart=h//odd
    scalar=F(2*twopart-3,8*twopart)*sigma(odd)
    if h%3:
        return [scalar*(F(1,6) if j in (s%3,t%3) else F(2,3)) for j in range(3)]
    unit=odd
    while unit%3==0:
        unit//=3
    threepart=odd//unit
    p=F(2,3)/sigma(threepart)
    common=sigma(threepart//9)/(9*sigma(threepart)) if threepart>=9 else F(0)
    assert 2*p+common==1
    return [scalar*(common if j==s%3 else p) for j in range(3)]


def grouped_terms(labels):
    multiplicity=Counter(value for _,_,value in labels)
    equal=[sum(k*k for s,k in multiplicity.items() if s%3==j) for j in range(3)]
    out=[F(0)]*3
    end=max(multiplicity)-min(multiplicity) if multiplicity else 0
    for q in range(1,end+1):
        a=residue_weight(q)
        if not a or (q%3==0 and q%9):
            continue
        mod=defaultdict(Counter)
        for s,k in multiplicity.items():
            mod[s%q][s%3]+=k
        if q%3:
            for j in range(3):
                same=sum(sum(d[i]**2 for i in range(3) if i!=j) for d in mod.values())
                same-=sum(equal[i] for i in range(3) if i!=j)
                mixed=sum(
                    sum(d[k]*d[l]*(4 if j not in (k,l) else 1)
                        for k,l in product(range(3),repeat=2) if k!=l)
                    for d in mod.values())
                out[j]+=a*(F(2,3)*same+F(mixed,6))
        else:
            for j in range(3):
                out[j]+=a*(sum(d[j]**2 for d in mod.values())-equal[j])
    return out


def endpoints():
    X=F(107,4)
    lo,hi=floor(X),floor(2*X)
    labels=[(c,d,3**c+5**d) for c,d in product(range(5),range(4)) if 3**c+5**d<=hi]
    assert [(c,d) for c,d,s in labels if s==28]==[(1,2),(3,0)]
    avail=[F(0)]*3
    for (_,_,s),(_,_,t) in product(labels,repeat=2):
        if s==t:
            continue
        length=hi-max(lo,max(s,t)-1)
        assert length==sum(n>=max(s,t) for n in range(lo+1,hi+1))
        avail=[x+length*y for x,y in zip(avail,pair_terms(s,t))]
    prefix=[F(0)]*3
    for n in range(lo+1,hi+1):
        prefix=[x+y for x,y in zip(prefix,grouped_terms([row for row in labels if row[2]<=n]))]
    assert avail==prefix

    r=[0]*(hi+1)
    for b in range(isqrt(hi)+1):
        for a in range(b+1):
            if a*a+b*b<=hi:
                r[a*a+b*b]+=1
    mult=Counter(s for _,_,s in labels)
    assert r[0]==1 and mult[28]**2*r[0]**2==4
    equal=[sum(k*k*r[n-s]**2 for n in range(lo+1,hi+1) if n%3==j
               for s,k in mult.items() if s<=n) for j in range(3)]
    direct=[sum(r[n-s]**2 for n in range(lo+1,hi+1) if n%3==j
                for (_,_,s),(_,_,t) in product(labels,repeat=2) if s==t and s<=n)
            for j in range(3)]
    assert equal==direct
    print(f"physical integer window=({lo},{hi}] labels={len(labels)} equal-shift square contributions={equal}")
    print("PASS exact availability lengths, finite grouped coefficients and both labels for shift 28")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    endpoints()
    support(intervals())
    print("PASS joint local weights, directed moment bounds and classwise allocation")


if __name__=="__main__":
    main()
