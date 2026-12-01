"""Independent routing, signed branch, and bounded-stock arithmetic controls."""
from collections import Counter
from math import gcd,isqrt,prod
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent


def factors(n):
    out=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            out.append(d)
            while n%d==0:
                n//=d
        if d*d>n:
            break
    if n>1:
        out.append(n)
    return out


def prime(n):
    return n>1 and factors(n)==[n]


def h91():
    text=(ROOT/"sources/2445/replay.cpp").read_text()
    E,S=[int(re.search(r"const Z "+k+r'\("(\d+)"\)',text)[1])
         for k in ("E","S")]
    G=gcd(E,S)
    C=S//(657*G)
    assert G==600836544 and S==657*G*C and C%2 and gcd(C,657)==1
    assert G%128==64
    L=G*C
    x,y=39480499,2496966
    assert x*x-250*y*y==1
    assert 2*x-2==(2*3*1481)**2
    assert 2*x+2==10*(2*5*281)**2

    def pell(n,m):
        def mul(a,b):
            return ((a[0]*b[0]+250*a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)
        v,w=(1,0),(x,y)
        while n:
            if n&1:
                v=mul(v,w)
            w=mul(w,w)
            n//=2
        return v

    def tr(n,m,step=2):
        return 2*pell(step*n,m)[0]%m

    def F(t):
        return t*t+356*t+49284

    def D(n,t,p):
        a,b=2,t
        for x in bin(n)[2:]:
            c=(a*b-t)%p
            if x=="0":
                a,b=(a*a-2)%p,c
            else:
                a,b=c,(b*b-2)%p
        return a

    def qnorm_d(n,p):
        # Independent calculation in the original F(T) ring.
        def mul(a,b):
            z=a[1]*b[1]
            return ((a[0]*b[0]-49284*z)%p,(a[0]*b[1]+a[1]*b[0]-356*z)%p)
        a,b=(2,0),(0,1)
        for j in bin(n)[2:]:
            u,v=mul(a,b)
            mid=(u,(v-1)%p)
            if j=="0":
                u,v=mul(a,a)
                a,b=((u-2)%p,v),mid
            else:
                u,v=mul(b,b)
                a,b=mid,((u-2)%p,v)
        a,b=a[0]+1,a[1]
        return (a*a-356*a*b+49284*b*b)%p

    new={r for r in range(1,11804) if 11803%r==0}|{167}
    old={1,13,4259,55367,5,25,65,325,21295,106475,276835,1384175}
    assert len(new)==9 and new&old=={1} and len(old|new)==20
    assert all(C%r==0 for r in old|new)
    assert len({9*r for r in old|new})==20

    for p,r,side,chi10 in (
        (1378943,1,-1,-1),(5702401,5,-1,1),(1254527,11,-1,-1),
        (1067903,103,-1,-1),(173827,1073,1,1),(189377,167,1,-1),(163,1,1,1),
    ):
        assert prime(p)
        assert pow(10,(p-1)//2,p) in (1,p-1)
        assert pow(10,(p-1)//2,p)==chi10%p
        assert pell(2*G*9*r,p)==(1,0)
        for q in factors(9*r):
            assert pell(2*G*9*r//q,p)!=(1,0)
        assert C%r==0 and (tr(3*L,p,1)+side)%p==0
        if side==-1 and chi10==-1:
            assert p%256==127 and pow(5,(p-1)//2,p)==p-1
        if p in (1254527,1067903):
            assert gcd(tr(3*L,p*p,1)-1,p*p)==p
        if p in (173827,189377):
            assert gcd(F(tr(E,p*p)),p*p)==1
            assert qnorm_d(3*r,p)==0
            for q in factors(r):
                assert qnorm_d(3*r//q,p)!=0

    p=173827
    assert qnorm_d(3*29,p) and qnorm_d(3*37,p)
    assert (tr(3*29*G,p)+1)%p and (tr(3*37*G,p)+1)%p
    O=E+7461*(S//9657)
    copies=[O+j*p*(S//3) for j in range(3)]
    mod=p*p
    assert all(gcd(o,S)==G for o in copies)
    assert len({pell(6*o,mod) for o in copies})==1
    vals=[F(tr(o,mod))%mod for o in copies]
    assert vals[0]==128637*p and [gcd(v,mod) for v in vals]==[p,1,1]

    b=163**2*p
    probe=tr(3*G,b)+1
    assert gcd(tr(3*L,b,1)+1,b)==b and gcd(b,probe)==163
    assert gcd(b,probe**b.bit_length())==163**2
    assert gcd(163**2,tr(3*G*(C//163),163**2)+1)==163
    assert gcd(C,tr(3*L,C)+1)==163
    # Saturated 163 is a period control even across the native conversion.
    roots=[t for t in range(163) if F(t)%163==0]
    assert roots==[146,150] and [D(9,t,163) for t in roots]==[26,130]
    assert F(2)%3==2
    p=189377
    O=E+181*(S//1503)
    assert gcd(O,S)==G and gcd(F(tr(O,p*p)),p*p)==p
    p=1254527
    m=gcd(C,p*p-1)
    assert m==985699 and qnorm_d(3*m,p)==870149
    assert pow(-11,(p-1)//2,p)==p-1
    p,t=1067903,490621
    assert F(t)%p==0
    assert pow(t-2,(p-1)//2,p)==p-1 and pow(t+2,(p-1)//2,p)==1
    assert D(29664,t,p)==2 and all(D(29664//q,t,p)!=2 for q in (2,3,103))
    print("20-label partition, all seven literal period orders, mixed signed join and 163^2 saturation")
    print("inert-minus spectral maximal residue 870149; reciprocal order 29664")


def d13():
    K=22610
    B,C=3**92378,3**K
    A,S=(B-C)//2,(B+C)//2
    Q=169*A*S
    m=2*3**(K+1)
    V=isqrt(2*B*B+25)
    H=isqrt(169*(V*V-B*B))
    start=3*H//5+41
    end=start+8192*m-1
    assert 0<start<end<H
    E=(20748,45220,13260,184756,15708,20020,12540)

    def squares_mask(p,i):
        N=p*p
        data=[pow(3,e,N) for e in E]
        flags=[bool((j&i).bit_count()%2) for j in range(1,8)]
        us=[u for u in range(p) if all(((u*u-t)%p==0)==k for t,k in zip(data,flags))]
        allowed={26*(u+p*t)%N for u in us for t in range(p)
                 if all(((u+p*t)**2-v)%N for v in data)}
        # Brute small residue representatives, lifting via the noncritical
        # derivative or reading the constant critical lift directly.
        mask=set()
        for r in range(1,N):
            if r%p==0:
                continue
            l=(169+(S%N*pow(r,-1,N))**2)%N
            s=(169*r*r+(A%N)**2)%N
            for a in range(1,p):
                z=(l*a*a+s*pow(a*a,-1,N))%N
                if (l*a**4-s)%p:
                    if any((z%p+j*p) in allowed for j in range(p)):
                        mask.add(r)
                        break
                elif z in allowed:
                    mask.add(r)
                    break
        coarse={v%p for v in mask}
        assert len(mask)==p*len(coarse)
        return coarse

    masks={29:squares_mask(29,3),53:squares_mask(53,5)}
    assert list(map(len,masks.values()))==[16,36]
    guards={}
    blocked={}
    for kind,T in (("Y",m),("X",2197*m)):
        R,rem=divmod(Q,T)
        assert rem==0
        # Independent reference enumerates *every* bounded nondivisor,
        # then removes all nonminimal members without prime factoring.
        blocked[kind]=tuple(q for q in range(2,128) if R%q)
        guards[kind]=tuple(q for q in blocked[kind] if all(
            q%d for d in blocked[kind] if d<q))
        assert 16 in guards[kind] and 25 in guards[kind] and (13 in guards[kind])==(kind=="X")

    summary=[]
    effective=set()
    sole=Counter()
    all_witnesses={}
    for sign,kind in ((-1,"Y"),(-1,"X"),(1,"Y"),(1,"X")):
        lo,hi=(start,end) if (sign==1)==(kind=="X") else (-end,-start)
        T=m*(2197 if kind=="X" else 1)
        z=(lo+isqrt(lo*lo+4*Q))//(2*T)
        while T*z*(T*z-lo)<Q:
            z+=1
        assert T*(z-1)*(T*(z-1)-lo)<Q
        last=(hi+isqrt(hi*hi+4*Q))//(2*T)
        assert T*last*(T*last-hi)<=Q<T*(last+1)*(T*(last+1)-hi)
        raw=keep=0
        for j in range(z,last+1):
            if j%13==0 or j%3**(K-1)==0 or j%8 not in (1,3,4,5,7):
                continue
            good=True
            for p,values in masks.items():
                a=T%p*(j%p)%p
                good &= a!=0 and ((a*pow(169,-1,p) if kind=="X" else
                                   (A%p)*(S%p)*pow(a,-1,p))%p in values)
            if not good:
                continue
            raw+=1
            every={q for q in blocked[kind] if j%q==0}
            hits={q for q in guards[kind] if j%q==0}
            assert bool(every)==bool(hits)
            assert all(any(q%b==0 for b in hits) for q in every)
            keep+=not hits
            effective.update(hits)
            if len(hits)==1:
                sole.update(hits)
                g=next(iter(hits))
                all_witnesses.setdefault(g,every)
        summary.append((raw,keep))
    assert summary==[(1346,880),(0,0),(428,283),(2,0)]
    assert (sum(x for x,_ in summary),sum(y for _,y in summary))==(1776,1163)
    assert len(effective)==18 and effective==set(sole) and sole[25]==42
    assert all(effective<=set(g) for g in guards.values())
    assert all(not a&b for i,a in enumerate(all_witnesses.values())
               for j,b in enumerate(all_witnesses.values()) if i<j)
    print("1776 to 1163 by direct bounded composite tests; 18 disjoint sole-witness test sets")
    print("sole-witness counts",sorted(sole.items()))


if __name__=="__main__":
    h91()
    d13()
