"""Independent exact finite controls for the Wave 328 analytic transfers."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
Z=2**26
PANEL=(3,5,7,11,13,17,19,23,29,31,37,41,43,47)


def orbit(b,m):
    seen={}
    x=1
    while x not in seen:
        seen[x]=len(seen)
        x=b*x%m
    seq=tuple(seen)
    return seq[seen[x]:]


def direct(m):
    a,b=orbit(3,m),orbit(5,m)
    return len(a),len(b),Counter((x+y)%m for x in a for y in b)


def hh(n):
    return sha256(format(n,"x").encode()).hexdigest()


def fibers_and_smooth():
    answers=[]
    for m,n in ((8,13),(13,41),(56,13),(728,11)):
        am,bm=orbit(3,m),orbit(5,m)
        an,bn=orbit(3,n),orbit(5,n)
        g,h=gcd(len(am),len(an)),gcd(len(bm),len(bn))
        # Count matching *pairs* directly, before multiplying multiplicities.
        out=Counter()
        for i,j,k,l in product(range(len(am)),range(len(bm)),range(len(an)),range(len(bn))):
            if (i-k)%g or (j-l)%h:
                continue
            out[(am[i]+bm[j])%m,(an[k]+bn[l])%n]+=1
        A,B,full=direct(m*n)
        assert out==Counter({(t%m,t%n):v for t,v in full.items()})
        answers.append((m*n,A,B,max(out.values())))
    assert answers==[(104,6,4,2),(533,24,20,5),(728,6,12,2),(8008,30,60,6)]
    assert [(m,*direct(m)[:2],max(direct(m)[2].values())) for m in (8,11,13)]==[
        (8,2,2,1),(11,5,5,3),(13,3,4,2)]
    # With each prefix a singleton on 8, summing the four disjoint full masses gives 3/4.
    assert (1-F(1,4))**2+3*F(1,4)**2==F(3,4)
    for g,K in ((F(1,2),F(3,4)),(F(2,3),F(8,9)),(F(1,4),F(5,8)),(F(1,5),F(3,5))):
        s0=4*(K/g-1)
        assert s0>=1 and K>=F(9,8)*g
        assert (K-F(1,2))*s0>=F(1,2)
        A=K-F(1,2)
        vertex=(1+g-2*A)/(2*A)
        s=max(vertex,s0)
        assert (A*s-(1+g))*(s+2)+4>=0
    # Joint geometric local factors and the separately corrected pure 5 tower.
    T13,T41=F(1,13),F(1,41)
    theta=1-(T13*(1-T41))/9-(1-F(5,8))*T13*T41
    assert theta==F(38029,38376)
    assert sum(F(4,2**e) for e in range(3,27))/(1+sum(F(4,2**e) for e in range(2,27)))==F(16777215,50331647)
    assert F(8,5)+F(17,8)==F(149,40)
    q,eta=F(1,5),F(1,10001)
    finite=[q**e for e in range(12)]
    truncated=sum((e+eta*e*e)*v for e,v in enumerate(finite))/sum(finite)
    geo1=q/(1-q)**2
    geo2=q*(1+q)/(1-q)**3
    tail=q**12*(144/(1-q)+24*geo1+geo2)
    assert tail==F(1203,1562500000)
    A=(1-q)*(geo1+eta*geo2+(F(1,4)-eta)*tail)
    assert A-truncated>0 and truncated==F(1816976273,7266816609)
    assert A==F(20005,80008)+F(12026391,78132812500000)
    d=17**7
    order=16*17**6
    assert d>Z and order>27225
    for b in (3,5):
        assert pow(b,order,d)==1 and all(pow(b,order//p,d)!=1 for p in (2,17))
    assert lcm(order,24,20)>670681107 and lcm(order,20)>457811078-2
    assert (len(orbit(5,533)),pow(3,4*5**11,5**12))==(20,1)
    assert all(pow(3,4*5**11//p,5**12)!=1 for p in (2,5))
    assert 5**11<=Z<5**12 and 4*5**11>27225
    print("2540 direct/conditioned fibers",answers,"weighted smooth mean",theta,"deep moment",tail)


def projection_counts():
    N=1<<len(PANEL)
    values=[prod(p for i,p in enumerate(PANEL) if z>>i&1) for z in range(N)]
    c=F(99,100)*F(693147,10**6)*2**30
    a0,b0=F(91,100)*c,F(621,1000)*c
    zz=52*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(70))
    eps=F(27,10000)
    def kind(k):
        return 0 if k%2 else 1 if k%8==4 else 2 if k%8==0 else -1
    def marked(k,j):
        return 8 if j==2 else 11 if k%11==0 else 13 if k%13==0 else 0
    def tag(k,b):
        return int(k%b==0),min(2,sum(k%p==0 for p in PANEL))
    def sum_parity(k,j):
        return ((k+1)//2,(k//4+1)//2,k//8)[j]
    gam={8:F(1,2),11:F(3,5),13:F(2,3)}
    small={8:Z//2,11:0,13:0}
    for j,w in ((0,1),(1,4)):
        small[11]+=w*sum_parity(Z//11,j)
        small[13]+=w*(sum_parity(Z//13,j)-sum_parity(Z//143,j))
    assert small=={8:33554432,11:6100807,13:4692928}
    packs={}
    for p in PANEL:
        row=[]
        u=p
        while u<=Z:
            row.append(u)
            u*=p
        packs[p]=(row,u)

    R,withdraw,allcounts=[],[],[]
    for b,len0 in ((3,a0),(5,b0)):
        B=1<<PANEL.index(b)
        labels=[(int(m&B!=0),min(2,m.bit_count()),
                 11 if m>>(PANEL.index(11))&1 else 13 if m>>(PANEL.index(13))&1 else 0)
                for m in range(N)]
        maxd=32*F(b,2)*(len0-38)//1
        exc=defaultdict(list)
        def flag(n,t,first):
            for e2 in range(first,27):
                if e2==1:
                    continue
                k=n*2**e2
                if not Z<k<=maxd:
                    continue
                j=kind(k)
                p=marked(k,j)
                if p:
                    exc[j,int(k%b==0),t,p].append(k)
        for i,p in enumerate(PANEL):
            for u in packs[p][0]:
                flag(u,1,2)
                for q in PANEL[i+1:]:
                    for v in packs[q][0]:
                        flag(u*v,2,0)
        smallk=[(k,kind(k),*tag(k,b),marked(k,kind(k))) for k in range(1,maxd//Z+1)]
        saved=sum(F(v,2)*(1-F(17,16)*gam[p]) for p,v in small.items())
        rewind=F()
        counts=defaultdict(lambda:[0,0])
        for g,t in ((0,0),(0,1),(0,2),(1,1),(1,2)):
            for p in (8,11,13):
                # Independent Boolean Möbius transform, carried out on the incidence cube.
                terms=[int(q[:2]==(g,t) and (p==8 or q[2]==p)) for q in labels]
                for i in range(len(PANEL)):
                    step=1<<i
                    for k in range(0,N,2*step):
                        for l in range(k,k+step):
                            terms[l+step]-=terms[l]
                divs=[(n,v) for n,v in zip(values,terms) if v]
                if not divs:
                    continue
                for j in ((2,) if p==8 else (0,1)):
                    speed=((2,2,4),(4,8,16),(8,16,32))[j][t]
                    s=speed*(F(b,2) if g else 1)
                    end=(s*(len0-38)//1,speed*(min(a0,b0)-38)//1)
                    def count(D):
                        raw=sum(v*(sum_parity(D//n,j)-sum_parity(Z//n,j)) for n,v in divs)
                        removed=sum(sum_parity(D//u,j) for _,u in packs.values())
                        for k,jj,gg,tt,pp in smallk:
                            if k*Z>D:
                                break
                            y=D//k
                            if (jj,gg,tt,pp)==(j,g,t,p):
                                removed+=isqrt(y)
                                if y>Z:
                                    removed+=((1+eps)*y-(1-eps)*Z)//zz
                            if j==2 and k*2*Z<=D and (gg,tt)==(g,t):
                                removed+=1
                        removed+=sum(n<=D for n in exc[j,g,t,p])
                        return (1 if j==0 else 4)*max(0,raw-removed)
                    C1,C2=map(count,end)
                    counts[p][0]+=C1
                    counts[p][1]+=C2
                    saved+=((1-F(9,8)*gam[p])*C1+(gam[p]/16)*C2)/(2*s)
                    if p==8:
                        rewind+=F(C1)/(8*s)
        allcounts.append(tuple(tuple(counts[p]) for p in (8,11,13)))
        R.append(saved)
        withdraw.append(rewind)
    assert allcounts==[
        ((7017141184,4027949116),(581234744,341777984),(444477400,261335505)),
        ((5646866868,4027949116),(461946974,341777984),(356270970,261335505))]
    assert R==[F(693579014219,7680),F(430811770107,6400)]
    assert withdraw==[F(852951533,24),F(3973558421,160)]
    after=[a-b for a,b in zip(R,withdraw)]
    assert after==[F(420634523659,7680),F(271869433267,6400)]
    print("2535 independently transformed retained ranks",allcounts,"2540 overlap removed",withdraw,"new net",after)


@cache
def phi_base3(j):
    divs={d for d in range(1,isqrt(j)+1) if j%d==0}
    divs|={j//d for d in divs}
    n,r=divmod(3**j-1,prod(phi_base3(d) for d in divs-{j}))
    assert not r
    return n


def ceil(a,b):
    return -(-a//b)


def top_complement():
    src=ROOT/"sources/2537"
    a0=json.loads((src/"axes.json").read_bytes())[0]
    data=json.loads((src/"bridge_case.json").read_bytes())
    ref=json.loads((src/"shallow_case.json").read_bytes())
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    N=S//g
    X=3**23256
    C,D=(X+1)//2,X*X-X+1
    assert C*D==N and gcd(C,D)==1
    a=int(a0["a_hex"],16)
    d=a0["q"]*3**a0["ell"]*prod(phi_base3(j) for j in a0["J"])
    assert A%a==0 and S%d==0
    sigma=(A//a-13*a)**2+(S//d-13*d)**2
    assert ((B+sigma//26)%2**32,sigma%26)==(1694572635,0)
    assert hh(B+sigma//26)==a0["expected_U_hex_sha256"]
    assert tuple(i for i in range(864) if i%96 in (1,17)
                 and (sigma*i*i-(13*N)**2)%27==9)==(289,305)
    assert C%289==0 and C%305!=0
    def band_margin(k,L):
        return (sigma-L*L)*k*k-(g*k*k-13*N)**2
    def roots_at(L):
        rr=sigma-L*L
        k=(isqrt(rr)+isqrt(rr+52*S))//(2*g)
        if band_margin(k+1,L)>=0:
            k+=1
        assert g*k*k>13*N and band_margin(k,L)>=0>band_margin(k+1,L)
        return k,k+int(band_margin(k,L)>0)
    L,R=map(lambda z:int(z,16),data["bridge"])
    lo,hi=roots_at(L)[1],roots_at(R)[0]
    Bstar=gcd(d,D)
    hmin=ceil(lo,289)
    assert (Bstar.bit_length(),hmin.bit_length(),ceil(hmin,Bstar).bit_length())==(7760,37366,29606)
    ctl=int(ref["rk"],16)
    assert lo<ctl<hi and gcd(ctl,C)==289 and gcd(ctl,D)==Bstar and N%ctl
    q=(72*(isqrt(X*ctl//(289*D))//72))**2
    J=1+63*864
    assert q%864==0 and D%864==1
    def disc(j):
        return (q*(2*X-1)+j)**2-4*q*q*D
    Jroot=isqrt(disc(J))
    zz=(ceil(q*(2*X-1)+J-Jroot,2*q*q),(q*(2*X-1)+J+Jroot)//(2*q*q))
    def delta(z):
        x=X-q*z
        return x*x-x+1-J*z
    assert delta(zz[0])<=0<delta(zz[0]-1) and delta(zz[1])<=0<delta(zz[1]+1)
    kk=(ceil(289*D,zz[1]),289*D//zz[0])
    K=int(data["k_hex"],16)+985*81*11*23*29*31
    assert lo<K<K+2**7627<kk[0]<kk[1]<hi
    lead=[]
    for j in range(1,J+1,864):
        ds=disc(j)
        z=isqrt(ds)
        assert z*z<ds<(z+1)**2
        if isqrt(j)**2==j:
            s=2*isqrt(X)*isqrt(q)*isqrt(j)
            assert z==s-1 and 0<(3*q-j)*(q+j)<2*s-1
            lead.append(j)
    assert len(lead)==2
    def Lclock(k):
        sq=sigma*k*k-(g*k*k-13*N)**2
        z=isqrt(sq)//k
        return -z-int((k*z)**2!=sq),-z
    ll=(Lclock(kk[0])[1],Lclock(kk[1])[0])
    widths=tuple((v-u).bit_length() for u,v in (zz,kk,ll))
    assert widths==(17680,18700,54538)
    assert tuple(map(hh,kk))==(
        "219647441bccda1773b840f57182216bea5f6766113dd5cf58ed589bc215cb26",
        "03d44c8ed6e3047c71160879c678a2018d440de2394490ab779d93eb9b70ae58")
    print("2537 independent complement band: c=289, 62 nonsquare and leading j",lead,"widths",widths,"whole-bridge support threshold 29606 bits")


def optional_controls():
    # Direct cyclotomic coefficient cancellation in small odd-prime controls.
    for p in (3,7):
        periods=[]
        for e in (2,3):
            q=p**e
            units=[x for x in range(q) if x%p]
            inverse={x:pow(x,-1,q) for x in units}
            row=[]
            for n in range(p):
                hist=Counter((n*x-4*inverse[x])%q for x in units)
                row.append(any(len({hist[i+k*(q//p)] for k in range(p)})>1 for i in range(q//p)))
            periods.append(row)
        assert all(not periods[1][n] or not periods[0][(-n)%p] for n in range(p))
    for n in range(59):
        sq={x*x%59 for x in range(1,59)}
        assert (-4*n%59 not in sq) or (4*n%59 not in sq)
    print("2534 independent shared-prime cyclotomic cancellation, mixed exponents 3,2")

    W=145136801226917022041956472894336429954
    co=(812631197371,-3224504217296,1221894193504,3974918284800,
        1342345691025,6000380000,1590050000,19580000000,3025000000)
    res=0
    for a in reversed(co):
        res=res*W+a
    R,rem=divmod(64000000*res,2**12*3**2*5**6*43*9438893953)
    assert rem==0 and R.bit_length()==1004
    def value(n,m):
        a,b=1,0
        for p,q,t in ((7969,504,7),(39480499,2496966,n)):
            for _ in range(t):
                a,b=(a*p+250*b*q)%m,(a*q+b*p)%m
        d=(a*a-250*b*b)%m
        u=(a*b+W*d)%m
        return (11*u*u+(200*b*b+36*d)*u-16*d*d)%m
    def jacobi(a,b):
        s=1
        while a:
            odd=a//(a&-a)
            e=(a//odd).bit_length()-1
            if (e*(b*b-1)//8+((odd-1)//2)*((b-1)//2))%2:
                s=-s
            a,b=b%odd,odd
        return s if b==1 else 0
    assert [jacobi(value(n,R),R) for n in (44,50044)]==[1,-1]
    for n,p in product((44,50044),(2,5,7,31,59,103)):
        v=value(n,p**12)
        e=0
        assert v
        while v%p==0:
            e+=1
            v//=p
        assert e%2==0
        assert v%8==1 if p==2 else pow(v,(p-1)//2,p)==1
    print("2539 independent literal R and direct two-endpoint Jacobi +1,-1; local six reads pass")


if __name__=="__main__":
    fibers_and_smooth()
    projection_counts()
    top_complement()

    optional_controls()
