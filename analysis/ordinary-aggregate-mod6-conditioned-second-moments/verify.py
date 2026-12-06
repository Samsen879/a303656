#!/usr/bin/env python3
"""Exact replay of the mod-6 parity/valuation collision budgets."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor, isqrt
from struct import iter_unpack

from order_input import MODULUS_CUTOFF, cycle, order_envelopes, weights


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


def fixed(n):
    scale=10**12
    lo,rem=divmod(n.numerator*scale,n.denominator)
    hi=lo+bool(rem)
    return f"[{lo//scale}.{lo%scale:012d}, {hi//scale}.{hi%scale:012d}]"


def cores(modulus):
    if modulus%3:
        k1,k2,mixed=joint_base(modulus)
        b=(F(2,3)*(k1+k2+mixed),mixed/6+F(2,3)*k2,mixed/6+F(2,3)*k1)
        # Upper mass of the paired even summand, before dividing by q.
        paired=(F(3,64)*b[0],mixed/96+k2/32,mixed/96+k1/32)
    else:
        assert modulus%9==0
        counts=folded_counts(cycle(3,modulus),cycle(5,modulus),modulus)
        n=sum(counts)
        assert not any(counts[0::3])
        b=(F(0),F(sum(v*v for v in counts[1::3]),n*n),
           F(sum(v*v for v in counts[2::3]),n*n))
        paired=tuple(F(3,64)*v for v in b)
    return b,paired


def budgets():
    M=MODULUS_CUTOFF
    data={}
    pos_prefix={k:[F(0)]*3 for k in (1,2)}
    base_envelope=[F(0)]*3
    deep_envelope=[F(0)]*3
    for q in range(1,M+1):
        w=weights(q)  # positive even envelope, odd, unrestricted
        if not any(w) or (q%3==0 and q%9!=0):
            continue
        b,paired=cores(q)
        data[q]=(b,paired)
        u=q
        while u%3==0:
            u//=3
        ell=len(cycle(3,u))
        envelope=[F(2,3*ell),F(1,3*ell),F(1,3*ell)] if q%3 else [
            F(0),F(1,2*ell),F(1,2*ell)]
        assert all(x<=y for x,y in zip(b,envelope))
        assert all(x<=F(3,64)*y for x,y in zip(paired,envelope))
        for k in range(3):
            if k:
                for j in range(3):
                    pos_prefix[k][j]+=w[k]*b[j]/q
            if q%3:
                base_envelope[k]+=w[k]/(q*ell)
            else:
                deep_envelope[k]+=w[k]/(q*ell)

    even_lo=[F(0)]*3
    even_hi=[F(0)]*3
    for q,(b,paired) in data.items():
        for j in range(3):
            if q%8==0:
                lo=hi=F(3,8)*b[j]
            elif q%2:
                if 4*q<=M:
                    fine=data[4*q][0][j]
                    lo=hi=b[j]/16-fine/32
                    assert b[j]/32 <= lo <= paired[j]
                else:
                    lo,hi=b[j]/32,paired[j]
            else:
                continue
            even_lo[j]+=lo/q
            even_hi[j]+=hi/q

    global_envelope=order_envelopes()
    tails=[]
    for k in range(3):
        unscaled=F(2,3)*global_envelope[k]  # remove the full 3-power sum
        tb=unscaled-base_envelope[k]
        td=unscaled/6-deep_envelope[k]
        assert tb>0 and td>0
        tails.append([F(2,3)*tb,tb/3+td/2,tb/3+td/2])

    for j in range(3):
        even_hi[j]+=tails[0][j]
    total_lo=pos_prefix[2]
    total_hi=[x+y for x,y in zip(total_lo,tails[2])]
    odd_positive_lo=pos_prefix[1]
    odd_positive_hi=[x+y for x,y in zip(odd_positive_lo,tails[1])]
    odd_lo=[max(odd_positive_lo[j],total_lo[j]-even_hi[j]) for j in range(3)]
    odd_hi=[min(odd_positive_hi[j],total_hi[j]-even_lo[j]) for j in range(3)]
    assert all(lo<hi for lo,hi in zip(even_lo,even_hi))
    assert all(lo<hi for lo,hi in zip(odd_lo,odd_hi))

    rows=[]
    for residue in range(6):
        j=residue%3
        lo,hi=(odd_lo[j],odd_hi[j]) if residue%2 else (even_lo[j],even_hi[j])
        rows.append((lo,hi))
        print(f"n mod 6={residue} lower={fixed(lo)} upper={fixed(hi)}")
    assert sum(lo for lo,_ in rows)<F(184361195934,10**12)
    assert sum(hi for _,hi in rows)>sum(total_lo)
    assert all(even_lo[j]+odd_lo[j]<=total_hi[j] and even_hi[j]+odd_hi[j]>=total_lo[j]
               for j in range(3))
    print("PASS positive tails after coefficientwise subtraction and directed interval intersection")


def label_shift(label):
    c,d=label
    return 3**c+5**d


def norms(bound,canonical):
    radius=isqrt(bound)
    buckets=[[] for _ in range(bound+1)]
    if canonical:
        vectors=((a,b) for b in range(radius+1) for a in range(b+1))
    else:
        vectors=product(range(-radius,radius+1),repeat=2)
    for a,b in vectors:
        z=a*a+b*b
        if z<=bound:
            buckets[z].append((a,b))
    return buckets


def odd_gap_matrix(lo,hi,s,t):
    h=t-s
    assert h%2 and hi>=t
    signed=norms(hi-s,False)
    direct=set()
    for n in range(max(lo+1,t),hi+1):
        for U,V in product(signed[n-s],signed[n-t]):
            a,b=(x-y for x,y in zip(U,V))
            d,neg_c=(x+y for x,y in zip(U,V))
            M=(a,b,-neg_c,d)
            assert a*d+b*neg_c==h
            assert sum(z*z for z in M)==4*(n-t)+2*h
            direct.add(M)

    bound=4*(hi-t)+2*h
    low=4*(lo-t)+2*h
    values=range(-isqrt(bound),isqrt(bound)+1)
    replay=set()
    for a,b,c in product(values,repeat=3):
        num=h+b*c
        if a:
            d,remainder=divmod(num,a)
            ds=(d,) if not remainder else ()
        else:
            ds=values if not num else ()
        for d in ds:
            M=(a,b,c,d)
            if tuple(v%2 for v in M) in ((1,0,0,1),(0,1,1,0)):
                nrm=sum(z*z for z in M)
                if low<nrm<=bound:
                    assert (nrm-2*h)%4==0
                    replay.add(M)
    assert direct==replay
    return len(replay)


def exact_case(x,left,right):
    L,U=floor(x),floor(2*x)
    labels_left=[label_shift(label) for label in left]
    labels_right=[label_shift(label) for label in right]
    assert len(set(labels_left))==len(set(labels_right))==1
    s,t=labels_left[0],labels_right[0]
    assert s<=t and s%2==t%2==0
    r=[len(bucket) for bucket in norms(U,True)]
    mult=len(left)*len(right)
    total,even,odd,half=([0]*3 for _ in range(4))
    for n in range(max(L+1,t),U+1):
        entry=sum(r[n-a]*r[n-b] for a,b in product(labels_left,labels_right))
        total[n%3]+=entry
        (odd if n%2 else even)[n%3]+=entry
    for m in range(max(L//2+1,t//2),U//2+1):
        half[(2*m)%3]+=sum(r[m-a//2]*r[m-b//2] for a,b in product(labels_left,labels_right))
    assert even==half and total==[a+b for a,b in zip(even,odd)]
    availability=max(0,U//2-t//2+1)-max(0,L//2-t//2+1)
    assert availability==sum(m>=t//2 for m in range(L//2+1,U//2+1))
    if (t-s)//2%2:
        assert odd==[0,0,0]
        assert odd_gap_matrix(L//2,U//2,s//2,t//2)>=sum(even)//mult
    print(f"I=({L},{U}] labels={left},{right} shifts={s},{t} "
          f"half-gap={(t-s)//2} even={even} odd={odd}")
    return even,odd


def scalar(h):
    odd=h
    while odd%2==0:
        odd//=2
    power=h//odd
    return F(abs(2*power-3),8*power)*sum(F(1,d) for d in range(1,odd+1) if odd%d==0)


def controls():
    for h in range(2,257,2):
        odd=h
        while odd%2==0:
            odd//=2
        difference=F(1,8)*sum(F(1,d) for d in range(1,odd+1) if odd%d==0) if h%4==0 else F(0)
        assert scalar(h)-scalar(h//2)/2==difference
        assert sum((weights(q)[2]-weights(q)[1])/q for q in range(1,h+1) if h%q==0)==scalar(h//2)/2
    labels=[(1,2),(3,0)]
    assert all(label_shift(label)==28 for label in labels)
    x=F(107,4)
    assert sum(exact_case(x,[(0,2)],labels)[0])>0  # reduced odd gap 1.
    assert sum(exact_case(x,[(2,0)],labels)[0])>0  # reduced odd gap 9.
    assert sum(exact_case(x,[(1,1)],labels)[1])>0  # reduced even gap 10.
    ev,_=exact_case(x,labels,labels)
    assert sum(ev)>=4  # four ordered equal-shift labels, including the zero norm.
    print("PASS physical half-cuts, odd-gap determinant matrices, and labelled equal shifts")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    controls()
    budgets()
