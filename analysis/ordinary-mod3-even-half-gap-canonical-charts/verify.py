#!/usr/bin/env python3
"""Finite exact replay for the even-H canonical determinant charts."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import floor, gcd, isqrt

P = 3
CHARTS = ("even","odd")
ODD_SUPPORT = {(1,0,1,0),(0,1,0,1)}


def shift(label):
    c,d = label
    return 3**c+5**d


def points(bound,canonical):
    radius = isqrt(bound)
    buckets = [[] for _ in range(bound+1)]
    candidates = ((a,b) for b in range(radius+1) for a in range(b+1)) if canonical else product(
        range(-radius,radius+1),repeat=2)
    for a,b in candidates:
        if a*a+b*b<=bound:
            buckets[a*a+b*b].append((a,b))
    return buckets


def encode(U,V):
    dx,dy = (a-b for a,b in zip(U,V))
    sx,sy = (a+b for a,b in zip(U,V))
    assert len({v%2 for v in (dx,dy,sx,sy)})==1
    if dx%2==0:
        return "even",(dx//2,dy//2,-sy//2,sx//2)
    return "odd",((dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sx+sy)//2)


def decode(chart,M):
    a,b,c,d = M
    if chart=="even":
        return (d+a,b-c),(d-a,-c-b)
    assert tuple(x%2 for x in M) in ODD_SUPPORT
    dx,dy,sx,sy = a+b,a-b,d-c,d+c
    return ((sx+dx)//2,(sy+dy)//2),((sx-dx)//2,(sy-dy)//2)


def norm(M):
    return sum(a*a for a in M)


def parameter(chart):
    return 1 if chart=="even" else 2


def matrices(chart,J,bound):
    if bound<0:
        return
    radius = isqrt(bound)
    entries = range(-radius,radius+1)
    for a,b,c in product(entries,repeat=3):
        numerator = J+b*c
        if a:
            d,remainder = divmod(numerator,a)
            choices = (d,) if not remainder else ()
        else:
            choices = entries if not numerator else ()
        for d in choices:
            M = a,b,c,d
            if norm(M)<=bound and (chart=="even" or tuple(v%2 for v in M) in ODD_SUPPORT):
                yield M


def pivot_lifts(chart,J,bound,target):
    a0,b0,c0,d0 = target
    for a in range(1+(a0-1)%P,isqrt(bound)+1,P):
        for g in range(1,min(a,J)+1):
            if J%g or a%g or (chart=="odd" and g%2==0):
                continue
            A,h = a//g,J//g
            if A==1:
                if h<a:
                    for c in range(1-a,a):
                        M = a,0,c,h
                        if (chart=="even" or tuple(v%2 for v in M) in ODD_SUPPORT
                            ) and tuple(v%P for v in M)==target and norm(M)<=bound:
                            yield M,(g,"A=1")
                continue

            odd_with_odd_pivot = chart=="odd" and A%2==1
            odd_with_even_pivot = chart=="odd" and A%2==0
            step = 2 if odd_with_odd_pivot else 1
            offset = 1 if odd_with_odd_pivot else 0
            q = 2*A if odd_with_even_pivot else A
            Q = q if A%P else P*q
            numerator = A-h if odd_with_even_pivot else -h
            if A%P==0:
                d_lift = d0+P if odd_with_even_pivot and d0%2==0 else d0
                numerator = A*d_lift-h
            multiplier = numerator*pow(step,-1,Q)%Q
            assert gcd(multiplier,Q) <= 2*P*gcd(A,h)
            w0 = (c0-offset)*pow(step,-1,P)%P
            r_cap = (A-1)//step
            w_min = (1-a-offset+step-1)//step
            w_max = (a-1-offset)//step
            for B0 in range(P):
                if (g*B0-b0)%P or (A*d0-B0*c0-h)%P or not (A%P or B0):
                    continue
                r0 = B0*pow(step,-1,P)%P
                for r in range(-r_cap+(r0+r_cap)%P,r_cap+1,P):
                    if gcd(r,Q)!=1:
                        continue
                    residue = (multiplier*pow(r,-1,Q)-offset)*pow(step,-1,Q)%Q
                    stride = Q
                    if A%P:
                        residue = w0+P*((residue-w0)*pow(P,-1,Q)%Q)
                        stride *= P
                    else:
                        assert residue%P == w0
                    for w in range(w_min+(residue-w_min)%stride,w_max+1,stride):
                        b,c = g*step*r,step*w+offset
                        d,remainder = divmod(J+b*c,a)
                        M = a,b,c,d
                        assert not remainder and gcd(a,b)==g and tuple(v%P for v in M)==target
                        assert chart=="even" or tuple(v%2 for v in M) in ODD_SUPPORT
                        if abs(d)<a and norm(M)<=bound:
                            yield M,(g,"3|A" if A%P==0 else "3∤A")


def rotate(M):
    a,b,c,d = M
    for N in (M,(-c,-d,a,b),(b,-a,d,-c),(d,-c,-b,a)):
        yield N
        yield tuple(-v for v in N)


def valuation3(n):
    assert n>0
    e=0
    while n%3==0:
        e+=1
        n//=3
    return e


@lru_cache(maxsize=None)
def shares(chart,H,s):
    J = H//2 if chart=="even" else H
    e = valuation3(J)
    q=3**(e+1)
    lower=q//3
    totals=Counter()
    for a,b in product(range(q),repeat=2):
        g=gcd(a,b,lower)
        for c,d in product(range(3),repeat=2):
            if (J-a*d+b*c)%(3*g)==0:
                j=(s+H+pow(parameter(chart),-1,3)*norm((a,b,c,d)))%3
                totals[j]+=lower*g
    S=sum(F(1,3**i) for i in range(e+1))
    reduced_common=sum(F(1,3**i) for i in range(e-1))/9 if e>=2 else F(0)
    expected = tuple(
        (F(1,6) if j in (s%3,(s+2*H)%3) else F(2,3)) if e==0
        else (reduced_common if j==s%3 else F(2,3))/S
        for j in range(3)
    )
    assert tuple(F(totals[j],sum(totals.values())) for j in range(3))==expected
    return expected


def compare(x,left,right,lo=None):
    s,t=shift(left),shift(right)
    high=floor(x)
    low=t-1 if lo is None else floor(lo)
    H=(t-s)//2
    assert (t-s)>0 and (t-s)%4==0
    tables={False:points(high-s,False),True:points(high-s,True)}
    result=[]
    for chart in CHARTS:
        scale=parameter(chart)
        J=H//2 if chart=="even" else H
        bound=floor(scale*(x-s-H))
        lower=scale*(low-s-H)
        direct={False:set(),True:set()}
        for canonical,buckets in tables.items():
            for n in range(max(t,low+1),high+1):
                for U,V in product(buckets[n-s],buckets[n-t]):
                    tag,M=encode(U,V)
                    if tag==chart:
                        assert decode(chart,M)==(U,V) and norm(M)==scale*(n-s-H)
                        direct[canonical].add(M)
        full=set(matrices(chart,J,bound))
        expected={M for M in full if norm(M)>lower}
        assert expected==direct[False]
        assert direct[True]=={M for M in expected if all(0<=a<=b for a,b in decode(chart,M))}
        pivot={M for M in full if M[0]>0 and max(map(abs,M[1:]))<M[0]}
        replay,branches=set(),set()
        for target in product(range(P),repeat=4):
            a,b,c,d=target
            if (a*d-b*c-J)%P==0:
                for M,branch in pivot_lifts(chart,J,bound,target):
                    assert M not in replay
                    replay.add(M)
                    branches.add(branch)
        assert replay==pivot
        untied={M for M in full if list(map(abs,M)).count(max(map(abs,M)))==1}
        recovered={N for M in pivot for N in rotate(M)}
        assert recovered==untied and len(recovered)==8*len(pivot)
        assert {M for M in recovered if norm(M)>lower and all(
            0<=a<=b for a,b in decode(chart,M))} == direct[True]&untied
        counts=[sum((s+H+norm(M)//scale)%3==j for M in direct[True]) for j in range(3)]
        result.append((counts,branches))
        print(f"window=({low},{high}] labels={left},{right} shifts={s},{t} H={H} "
              f"chart={chart} canonical={counts} signed={len(expected)} local={list(map(str,shares(chart,H,s)))}")
    return result


def coefficient_check():
    def sigma(n):
        return sum(F(1,d) for d in range(1,n+1) if n%d==0)
    for H in (2,6,10,36):
        odd=H
        while odd%2==0:
            odd//=2
        m=2*H
        power=m//odd
        even_chart=F(3,32)*sigma(H//2)
        odd_chart=F(1,16)*sigma(odd)
        published=F(2*power-3,8*power)*sigma(odd)
        assert even_chart+odd_chart == published
        print(f"H={H} canonical coefficient even={even_chart} odd={odd_chart} total={published}")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute")
    e,o=compare(F(7),(0,0),(0,1))
    assert sum(e[0]) and sum(o[0])
    # At n=19 the canonical pair is solely odd-chart. Its 64 signed images
    # split 32-32 across charts, disproving finite chart-by-chart division.
    U,V=(1,4),(2,3)
    assert 2+sum(v*v for v in U)==6+sum(v*v for v in V)==19
    def orbit(pair):
        a,b=pair
        return {(x*u,y*v) for u,v in (pair,pair[::-1]) for x,y in product((-1,1),repeat=2)}
    signed_charts=Counter(encode(a,b)[0] for a,b in product(orbit(U),orbit(V)))
    assert encode(U,V)[0]=="odd" and signed_charts=={"even":32,"odd":32}
    print("n=19 canonical pair is odd-chart, its signed lifts split 32-32")

    nonsingular=compare(F(180),(0,0),(0,1))
    assert all({(1,"3|A"),(1,"3∤A")} <= tags for _,tags in nonsingular)
    compare(F(300),(0,0),(2,1))  # shifts 2,14, H=6, v3=1
    compare(F(300),(2,0),(4,0))  # shifts 10,82, H=36, v3=2
    assert shares("even",36,10)==shares("odd",36,10)==(F(6,13),F(1,13),F(6,13))

    both=((1,2),(3,0))
    assert shift(both[0])==shift(both[1])==28 and both[0]!=both[1]
    window=F(107,4)
    p,q=[compare(2*window,(1,1),label,lo=window) for label in both]
    assert [r[0] for r in p]==[r[0] for r in q] and sum(sum(r[0]) for r in p)>0
    coefficient_check()
    print("PASS both parity charts, rotated wedges, mod-3 lifts, windows and labelled copies")


if __name__ == "__main__":
    main()
