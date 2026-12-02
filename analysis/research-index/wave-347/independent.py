"""Independent CRT prefixes and convex allocation arithmetic for Wave 347."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent
UNIT=10**12
LOW6=[46535166084,19114746826,19963747605,48751486545,19905955366,19163401468]
HIGH6=[48967503332,20651139111,21806506462,50799377600,21748697709,20699793753]
LOW3=[95293024798,39024695549,39131175457]
HIGH3=[99537873191,42208741467,42315221375]


def bracket(a,b,scale=UNIT):
    return int((a*scale).__floor__()),int((b*scale).__ceil__())


def cycle(base,q):
    table=[]; used=set(); a=1%q
    while a not in used:
        used.add(a); table.append(a)
        a=a*base%q
    return table[table.index(a):]


def hist(q):
    bins=[]
    for base in (3,5):
        d=bytearray(3*q)
        for a in cycle(base,q):
            d[3*a]=1
        bins.append(int.from_bytes(d,"little"))
    z=(bins[0]*bins[1]).to_bytes(6*q,"little")
    H=[int.from_bytes(z[3*i:3*i+3],"little")+int.from_bytes(z[3*(i+q):3*(i+q)+3],"little")
       for i in range(q)]
    D=sum(H)
    if q<=70:
        direct=Counter((a+b)%q for a,b in product(cycle(3,q),cycle(5,q)))
        assert H==[direct[i] for i in range(q)]
    return H,D


def find_cores(q):
    if q%3:
        H,N=hist(3*q)
        a,b=[[],[]]
        for r in range(q):
            fiber={t%3:H[t] for t in range(r,3*q,q)}
            assert fiber[0]==0
            a.append(fiber[1]);b.append(fiber[2])
        assert sum(a)==sum(b)==N//2
        aa=sum(x*x for x in a); bb=sum(y*y for y in b); ab=sum(x*y for x,y in zip(a,b))
        return ((F(2*(aa+bb+2*ab),3*N*N),F(ab+2*bb,3*N*N),F(ab+2*aa,3*N*N)),
                (F(aa+bb+2*ab,32*N*N),F(ab,48*N*N)+F(bb,32*N*N),
                 F(ab,48*N*N)+F(aa,32*N*N)))
    H,N=hist(q)
    assert q%9==0 and set(H[0::3])=={0}
    b=(F(0),*[F(sum(x*x for x in H[j::3]),N*N) for j in (1,2)])
    return b,tuple(3*x/64 for x in b)


def valuations(h,p):
    v=0
    while h%p==0:
        v+=1
        h//=p
    return v,h


def divisor_weights(q):
    v,_=valuations(q,2)
    if v==0:
        return F(3,64),F(0),F(1,16),F(1,16)
    if v==1:
        return (F(0),)*4
    if v==2:
        return F(0),F(1,2),F(3,8),F(-1,8)
    return F(3,8),F(0),F(3,8),F(3,8)


def pair_weights():
    for h in range(2,1025,2):
        e,d=valuations(h,2)
        sigma=sum(F(1,a) for a in range(1,d+1) if d%a==0)
        def Fgap(v):
            return F(abs(2**(v+1)-3),8*2**v)*sigma
        divs=[q for q in range(1,h+1) if h%q==0]
        assert sum(divisor_weights(q)[2]/q for q in divs)==Fgap(e)
        assert sum(divisor_weights(q)[3]/q for q in divs)==Fgap(e-1)/2
        assert sum(divisor_weights(q)[1]/q for q in divs)==Fgap(e)-Fgap(e-1)/2==(
            sigma/8 if h%4==0 else 0)
    print("physical norm halving and signed weight table verified over 512 unequal gaps")


def residue_budgets():
    input_=run_path(str(ROOT/"sources/2778/order_input.py"))
    M=4096
    D={}
    prefix_base=[F(0)]*3
    prefix_deep=[F(0)]*3
    lo=[[F(0)]*3 for _ in range(3)]
    hi=[[F(0)]*3 for _ in range(3)]
    for q in range(1,M+1):
        w=divisor_weights(q)
        if not any(w) or q%3==0 and q%9:
            continue
        data=find_cores(q)
        D[q]=data
        ev,unit=valuations(q,3)
        envelope=F(1,q*len(cycle(3,unit)))
        head=prefix_deep if ev else prefix_base
        for i in range(3):
            head[i]+=w[i]*envelope
        for i in (1,2):
            for j,a in enumerate(data[0]):
                term=w[i]*a/q
                lo[i][j]+=term;hi[i][j]+=term
    for q,(b,B) in D.items():
        for j in range(3):
            if q%2:
                if q*4<=M:
                    l=u=(2*b[j]-D[q*4][0][j])/(32*q)
                    assert b[j]/(32*q)<=l<=B[j]/q
                else:
                    l,u=b[j]/(32*q),B[j]/q
            elif q%8==0:
                l=u=F(3,8)*b[j]/q
            else:
                continue
            lo[0][j]+=l;hi[0][j]+=u
    for i,m in enumerate(input_["order_envelopes"]()):
        b=2*m/3-prefix_base[i]
        d=m/9-prefix_deep[i]
        assert b>0 and d>0
        for j,e in enumerate((2*b/3,b/3+d/2,b/3+d/2)):
            hi[i][j]+=e
    bounds=[]
    for k in range(6):
        j=k%3
        if k%2:
            L=max(lo[1][j],lo[2][j]-hi[0][j]);U=min(hi[1][j],hi[2][j]-lo[0][j])
        else:
            L,U=lo[0][j],hi[0][j]
        assert L<U
        bounds.append(bracket(L,U))
    assert bounds==list(zip(LOW6,HIGH6))
    print("independently projected mod6 brackets (scale 10^12)",bounds)


def profiles():
    h,n=hist(60)
    square=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    f=[F(sum(h[x]*square[(r-x)%60] for x in range(60)),3600*n) for r in range(60)]
    assert min(f)>0 and sum(f)==1
    return f


def mu():
    g=lambda d,k:sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(k))
    return tuple(((g(2,k)+g(3,k))/2)**2 for k in (26,27))


def box_solver(f,b,m):
    panel=sorted(f,reverse=True)
    assert b>60*m[1]*sum(t*t for t in panel)
    found=[]
    for n in range(len(panel)):
        active=panel[:n];free=panel[n:]
        K=60*sum(x*x for x in active);B=sum(free)
        slopes=tuple((b/y-K)/B for y in reversed(m))
        if slopes[0]>=60*free[0] and (not active or 60*active[-1]>=slopes[1]):
            found.append((n,B,K,slopes,[F(n,60)+y*B*B/(b-y*K) for y in m]))
    assert len(found)==1
    return found[0]


def allocation():
    f=profiles();m=mu();caps=[F(i,UNIT) for i in HIGH6]
    low=[F(i,UNIT) for i in LOW6]
    B=[F(0)]*6;A=[None]*6
    active_caps=[]
    for j in range(3):
        top=F(HIGH3[j],UNIT)
        feasible=[]
        for c,d in [(j,j+3),(j+3,j)]:
            b1,b2=caps[c],top-caps[c]
            if not (low[d]<=b2<=caps[d]):
                continue
            s1=box_solver(f[c::6],b1,m);s2=box_solver(f[d::6],b2,m)
            if s1[3][1]<s2[3][0]:
                feasible.append((c,d,b1,b2,s1,s2))
        assert len(feasible)==1
        c,d,Bc,Bd,Ac,Ad=feasible[0]
        active_caps.append(c)
        B[c],B[d],A[c],A[d]=Bc,Bd,Ac,Ad
        assert F(LOW3[j],UNIT)<B[c]+B[d]==top
    assert active_caps==[3,1,5] and [x[0] for x in A]==[0,4,0,4,0,4]
    assert sum(caps)>F("0.184361195934")>sum(B)==F("0.184061836033")
    assert all(caps[j]+caps[j+3]>F(HIGH3[j],UNIT) for j in range(3))
    p=list(map(sum,(B[::2],B[1::2])))
    assert p==[F("0.091911525569"),F("0.092150310464")]
    assert F("0.086383029271")<p[0]<F("0.092701431602")
    assert F("0.087016801503")<p[1]<F("0.092299749332")
    old=[box_solver(f[j::3],F(HIGH3[j],UNIT),m) for j in range(3)]
    v1=tuple(sum(x[-1][i] for x in A) for i in (0,1))
    v0=tuple(sum(x[-1][i] for x in old) for i in (0,1))
    assert bracket(*v1)==(879200648842,879200648843)
    assert bracket(*v0)==(874940550065,874940550066)
    assert bracket(100*(v1[0]-v0[1]),100*(v1[1]-v0[0]),10**13)==(4260098776681,4260098776682)
    print("supporting-slope search selects individual caps",active_caps,"with floor counts",[x[0] for x in A])
    print("coupled relaxed support bracket (scale 10^12)",bracket(*v1))


def exact_halving():
    def r(k):
        return 0 if k<0 else sum(isqrt(k-x*x)**2==k-x*x for x in range(isqrt(k//2)+1))
    labels=[(c,d) for c,d in product(range(5),range(4)) if 3**c+5**d==28]
    assert labels==[(1,2),(3,0)]
    for s,t,even,odd in ((26,28,[4,4,2],[0,0,0]),(10,28,[4,4,2],[0,0,0]),
                          (8,28,[2,2,2],[6,2,4]),(28,28,[12,8,12],[8,4,24])):
        nlabels=4 if s==t else 2
        a=[0]*3;b=[0]*3;half=[0]*3
        for n in range(27,54):
            (b if n%2 else a)[n%3]+=nlabels*r(n-s)*r(n-t)
        for m in range(14,27):
            half[(2*m)%3]+=nlabels*r(m-s//2)*r(m-t//2)
        assert a==half==even and b==odd
    print("exact original window (26,53], both shift-28 labels and four equal-shift pairs")


if __name__=="__main__":
    exact_halving()
    pair_weights()
    residue_budgets()
    allocation()
