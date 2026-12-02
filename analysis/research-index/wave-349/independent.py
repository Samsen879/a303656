"""Independent exact mod-4, depth, and mod-60 arithmetic for Wave 349."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from math import lcm
from operator import mul
from pathlib import Path
from runpy import run_path
from struct import iter_unpack
import re

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources/2792"
states=tuple(sorted({(3**c+5**d)%120 for c,d in product(range(1,5),(1,2))}))
assert len(states)==len({s%15 for s in states})==8
pairs=tuple(combinations_with_replacement(range(8),2))


def small_controls():
    for H in (1,3):
        c=Counter()
        for a,b,d,e in product(range(4),repeat=4):
            if (a*e-b*d-H)%4:
                continue
            diagonal=a%2==e%2==1 and b%2==d%2==0
            anti=a%2==e%2==0 and b%2==d%2==1
            if not (diagonal or anti):
                continue
            k=((a*a+b*b+d*d+e*e)//2-H)%4
            c[a%2,k]+=1
        assert c=={(i,j):4 for i in (0,1) for j in (0,2)}
    def fibers(m,k):
        n=Counter((a*a+b*b)%m for a,b in product(range(m),repeat=2))
        return F(sum(n[r]*n[(r+4)%m] for r in range(m) if r%4==k),m**3)
    assert fibers(4,2)==F(1,4) and fibers(8,2)==0
    assert 4==3+1 and 8==3+5
    print("independent v2=1 pivot split: 4+4 in each parity pattern; native gap 4 residue 2 has no mod-8 lift")

    depth3=[2,3,4]; depth5=[0,2,3]
    S=lambda p,e:sum(F(1,p**i) for i in range(e+1))
    A=sum(F(1,3**i) for i in depth3)
    B=F(2,3)+sum(F(1,5**i) for i in depth5 if i)
    legal=list(product([0,*depth3],depth5))
    terms=[(F(1,16*3**i) if i else F(0))*(F(2,3) if k==0 else F(1,5**k)) for i,k in legal]
    assert len(legal)==len(set(legal))==12 and sum(t>0 for t in terms)==9
    assert 20250==2*3**4*5**3
    assert (A/S(3,4),B/S(5,3))==(F(13,121),F(67,117))
    assert sum(terms)==A*B/16==F(871,121500)
    assert (A+F(1,3))*B/16!=sum(terms)
    print("independent ordered 12 depth pairs, 9 positive terms; fixture coefficient 871/121500")


def cycle(b,m):
    seq=[]; seen=set(); x=1%m
    while x not in seen:
        seq.append(x);seen.add(x);x=x*b%m
    return seq[seq.index(x):]


def hist(M):
    buffers=[]; N=1
    for b in (3,5):
        orbit=cycle(b,M)
        assert len(orbit)<=M<65536
        N*=len(orbit)
        a=bytearray(2*M)
        for x in orbit:
            a[2*x]=1
        buffers.append(int.from_bytes(a,"little"))
    z=(buffers[0]*buffers[1]).to_bytes(4*M,"little")
    w=list(x for x, in iter_unpack("<H",z))
    out=[a+b for a,b in zip(w[:M],w[M:])]
    assert sum(out)==N
    return out,N


def odd(p,deep,j,x,y):
    D=x%p==y%p==j%p
    if deep:
        return F(int(D))
    M=(1 if p==3 else 9)
    X=M if (j-x)%p==0 else 4
    Y=M if (j-y)%p==0 else 4
    return F(X*Y-int(D),p*(p*p-1))


def dyadic(deep,j,x,y):
    if deep:
        return F(int(x%4==y%4==j%4))
    if x%4!=y%4:
        return F(1,2)*(j%2==0)
    if (x-y)%8:
        return (F(1,2),F(2),F(0),F(0))[(j-x)%4]
    return (F(1,4),F(2),F(1),F(0))[(j-x)%4]


def ker(b,a,c,j,x,y):
    if b and (x-y)%8 or a and (x-y)%3 or c and (x-y)%5:
        return F(0)
    return dyadic(b,j,x,y)*odd(3,a,j,x,y)*odd(5,c,j,x,y)


@cache
def table(b,a,c):
    exact=[[ker(b,a,c,j,states[i],states[k])*720 for j in range(60)] for i,k in pairs]
    assert all(z.denominator==1 for row in exact for z in row)
    return [[int(z) for z in row] for row in exact]


def phase():
    for unequal,want in ((True,(F(4,315),F(19,840))),(False,(F(1,60),F(11,384)))):
        rows=[(dyadic(False,1,x,y),odd(3,False,1,x,y)*odd(5,False,1,x,y))
               for x,y in product(states,repeat=2) if not unequal or x!=y]
        n=len(rows)
        a,b=sum(x for x,_ in rows)/n,sum(y for _,y in rows)/n
        assert (sum(x*y for x,y in rows)/n,a*b)==want
    print("joint phase control 4/315 versus decoupled 19/840 on 56 ordered unequal pairs")


def v(n,p):
    e=0
    while n%p==0:
        e+=1;n//=p
    return e,n


def order_input():
    oracle=run_path(str(SRC/"order_input.py"))
    A,c,_=oracle["masses"]()
    U,P,R=(16384,177147,10**24)
    # Divisors and Moebius computed independently of the authored recurrence.
    divs=[[] for _ in range(U+1)]
    for d in range(1,U+1):
        for n in range(d,U+1,d):
            divs[n].append(d)
    m=[0]*(U+1);m[1]=1
    for n in range(2,U+1):
        m[n]=-sum(m[i] for i in divs[n][:-1])
    total=[[],[]]
    for a,s in zip(A,c,strict=True):
        two=a&-a
        odd=s/(2-F(1,two))
        total[0].append(odd/16)
        total[1].append(odd*F(3,8)*max(F(0),F(1,8)-F(1,two)))
    powers=[1]
    while powers[-1]<3**U:
        powers.append(powers[-1]*(P+1))
    z=1
    ticks=[0,0]
    bound=lambda f:(f*R).__ceil__()
    for n in range(1,U+1):
        z*=3
        r,d=divmod(z-1,A[n])
        assert d==0
        k=bisect_right(powers,r)-1
        assert 0<=k<P
        for i,cum in enumerate(total):
            a=sum(m[n//q]*cum[q] for q in divs[n])
            assert a>=0
            ticks[i]+=bound(a/n)+bound(cum[n]*F(k,n*(P-k)))
    return [F(x,R)+F(3773,122880)*p for x,p in zip(ticks,(F(4096,131071),F(3,128)),strict=True)]


def prefix():
    lo=[F(0)]*60
    sub={(a,b):F(0) for a,b in product(range(2),repeat=2)}
    for m in range(1,4097):
        d,_=v(m,2);a,u=v(m,3);c,_=v(m,5)
        if d in (1,2,3) or a==1:
            continue
        w=F(3,8*m) if d else F(1,16*m)
        typ=bool(d),bool(a)
        sub[typ]+=w/len(cycle(3,u))
        if c==1:
            continue
        M=lcm(m,15)
        h,N=hist(M)
        groups=[]
        for x in states:
            row=[0]*m
            for t in range(x%15,M,15):
                row[t%m]=h[t]
            assert 8*sum(row)==N
            groups.append(row)
        num=[0]*60
        for (p,q),C in zip(pairs,table(*typ,bool(c)),strict=True):
            t=sum(map(mul,groups[p],groups[q]))*(2 if p!=q else 1)
            if t:
                num=[x+t*y for x,y in zip(num,C,strict=True)]
        k=w/(720*N*N)
        lo=[x+k*y for x,y in zip(lo,num,strict=True)]
    full=order_input()
    tail={(b,a):full[b]/(6 if a else 1)-sub[(b,a)] for b,a in sub}
    def assign(b,a,j):
        return max(sum(max(ker(b,a,c,j,x,y)+ker(b,a,c,j,z,y)
                           for x,z in combinations(states,2)) for y in states)/16 for c in range(2))
    hi=[x+sum(assign(b,a,j)*s for (b,a),s in tail.items()) for j,x in enumerate(lo)]
    low=[(x*10**9).__floor__() for x in lo]
    upper=[(x*10**9).__ceil__() for x in hi]
    text=(SRC/"ROOT_REPLAY.txt").read_text()
    pinned=re.findall(r"mod-60 class +\d+: \[0\.(\d{9}), 0\.(\d{9})\]",text)
    assert [(int(a),int(b)) for a,b in pinned]==list(zip(low,upper,strict=True)) and len(pinned)==60
    print("all 60 exact directed mod-60 cap brackets matched by full-joint convolution and Moebius arithmetic")
    return [F(x,10**9) for x in upper]


def support(Q):
    h,n=hist(60)
    norm=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    f=[F(sum(h[j]*norm[(r-j)%60] for j in range(60)),n*3600) for r in range(60)]
    g=lambda d:sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(26))
    mu=((g(2)+g(3))/2)**2
    a=[mu*x*x for x in f]
    result=sum(x/u for x,u in zip(a,Q,strict=True))
    assert F("0.8837297891")<result<F("0.8837297892")
    I=run_path(str(SRC/"allocation_input.py"))
    totals=[sum(Q[r::6]) for r in range(6)]
    slope=[min(a[j]/Q[j]**2 for j in range(r,60,6)) for r in range(6)]
    for r in range(3):
        t=r+3
        A=max(F(0),totals[r]-I["SIX_HIGH"][r])
        B=max(F(0),totals[t]-I["SIX_HIGH"][t])
        C=totals[r]+totals[t]-I["THREE_HIGH"][r]
        # Compare the two intersections with the total-deficit line.
        candidates=((max(A,C-B),B),(A,max(B,C-A)))
        result+=min(slope[r]*x+slope[t]*y for x,y in candidates)
    assert F("0.8958281042")<result<F("0.8958281043")
    print("independent rational tangent certificate in [0.8958281042, 0.8958281043]")


if __name__=="__main__":
    small_controls()
    phase()
    support(prefix())
