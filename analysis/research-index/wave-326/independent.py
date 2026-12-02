from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parent


def cycles():
    def err(m,n,r):
        eta=1-m*n
        return eta*eta*min(1/m,r/n)+eta*min(1,r,r*(1-m)+1-n)-(1-m)/m-r*(1-n)/n
    grid=sorted({F(i,j) for j in range(2,22) for i in range(1,j)})
    checked=0
    for m in grid:
        for n in grid:
            if m<n:
                continue
            r=n/m
            a=m*err(m,n,r)
            if n<=F(1,2):
                assert a==(m-1)*(m*n*n-2*n+1)<=0
            else:
                assert a==(3*n*n-n)*m*m+(2-4*n-n*n)*m+2*n-1<=0
            for r in (F(1),n/m,(1-n)/m,n/(1-m)):
                assert err(m,n,r)<=0
                checked+=1
    assert checked>30000
    for pn in range(2,35):
        for res in range(pn):
            u=F(res,pn)
            assert u*(1-u)/(1+u)**2<=F(1,8)
    # CRT projection count by subgroup generation, then use both actual fibers.
    p=349
    assert all(p%a for a in range(2,isqrt(p)+1))
    A={pow(3,j,p) for j in range(p-1)}
    B={pow(5,j,p) for j in range(p-1)}
    sums=Counter((a+b)%p for a in A for b in B)
    assert len(A)==len(B)==174 and sums[0]==174 and max(sums[j] for j in range(1,p))==87
    reduction=1-F(1,2)*(1-F(6,174))
    assert reduction==F(15,29) and F(9,8)*reduction<1
    for d in (349,3*349,7*349):
        for base,proj in ((3,A),(5,B)):
            e=int(d%base==0)
            x=pow(base,e,d)
            s={x}
            y=x*base%d
            while y not in s:
                s.add(y)
                y=y*base%d
            assert y==x and len(s)==174 and {t%349 for t in s}==proj
    print("2526 exact breakpoint grid",checked,"post-first-cycle 1/8, projection 15/29",sums[0],max(sums[j] for j in range(1,p)))


@cache
def log(x):
    x=F(x)
    assert x>=1
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e-=1
    def lower_upper(y):
        r=(y-1)/(y+1)
        v=sum(2*r**(2*j+1)/(2*j+1) for j in range(66))
        return v,v+2*r**133/(133*(1-r*r))
    l,u=lower_upper(x/F(2)**e)
    a,b=lower_upper(F(2))
    return l+e*a,u+e*b


def rank():
    ps=(3,5,7,11,13,17,19,23,29,31,37,41,43,47)
    D=1<<len(ps)
    prods=[prod(p for j,p in enumerate(ps) if m>>j&1) for m in range(D)]
    Z=2**26
    eps=F(27,10000)
    z=log(Z)[0]
    c=F(99,100)*F(693147,10**6)*2**30
    rows,masses=[],[]
    # Build exact inventories of retained exceptions by their individual prime powers.
    pp={p:[] for p in ps}
    first={}
    for p in ps:
        x=p
        while x<=Z:
            pp[p].append(x)
            x*=p
        first[p]=x
    Jmax=ceil_fraction(F(4*F(621,1000)*c*80,Z))
    def weight(k,j):
        return (k&1,4*int(k%8==4),4*int(k%8==0))[j]
    ls=[None]+[(F(log(k)[0]*10**18//1,10**18),F(ceil_fraction(log(k)[1]*10**18),10**18))
               for k in range(1,Jmax+1)]
    for base,A in ((3,F(91,100)*c),(5,F(621,1000)*c)):
        B=1<<ps.index(base)
        classes=[(0,0),(0,1),(0,2),(1,1),(1,2)]
        dt={}
        for g,t in classes:
            co=[int((int(bool(m&B)),min(2,m.bit_count()))==(g,t)) for m in range(D)]
            # Boolean-cube Mobius transform of the exact rank indicator.
            for j in range(len(ps)):
                mask=1<<j
                for m in range(D):
                    if m&mask:
                        co[m]-=co[m^mask]
            den=sum(F(v,prods[m]) for m,v in enumerate(co) if v)
            dt[g,t]=(den,sum(map(abs,co)))
        assert [dt[g,t][1] for g,t in classes]==[16384,106496,90114,8192,8191]
        maxk=(4*A*32*F(base,2))//Z
        assert maxk< len(ls) and maxk*Z<2**38 and A>38
        state={k:(int(k%base==0),min(2,sum(k%p==0 for p in ps))) for k in range(1,maxk+1)}
        ex=defaultdict(F)
        def register(n,t,elo):
            g=int(n%base==0)
            for e in range(elo,27):
                if e==1:
                    continue
                d=n<<e
                if Z<d<=maxk*Z:
                    j=0 if e==0 else 1 if e==2 else 2
                    ex[j,g,t,(d+Z-1)//Z]+=F(weight(d,j),d)
        for i,p in enumerate(ps):
            for x in pp[p]:
                register(x,1,2)
                for q in ps[i+1:]:
                    for y in pp[q]:
                        register(x*y,2,0)
        M=T=M8=F(0)
        for j in range(3):
            total=[F(0)]
            for k in range(1,maxk+1):
                total.append(total[-1]+F(weight(k,j),k))
            for g,t in classes:
                s=F(((2,2,4),(4,8,16),(8,16,32))[j][t])*(F(base,2) if g else 1)
                stop=(4*A*s)//Z
                assert stop<=maxk
                den,norm=dt[g,t]
                L=[F(0)]
                W=V=Q=ex0=F(0)
                for K in range(1,stop+1):
                    if K>=2:
                        low,high=ls[K]
                        prime=(2*eps*W+(1+eps)*(high*W-V))/z
                        if state[K]==(g,t):
                            W+=F(weight(K,j),K)
                            V+=F(weight(K,j),K)*low
                        if j==2 and K%2==0 and state[K//2]==(g,t):
                            Q+=F(2,Z*(K//2))
                        pow0=F(isqrt(K*Z),Z)*W+sum(total[K*Z//q]/q for q in first.values())+Q
                        ex0+=ex[j,g,t,K]
                        bound=den*low/2-F((1,4,4)[j]*norm,Z)-prime-pow0-ex0
                        L.append(max(L[-1],F(bound*10**12//1,10**12)))
                    else:
                        if state[1]==(g,t):
                            W+=weight(1,j)
                        L.append(F(0))
                M+=L[-1]
                M8+=L[8]
                T+=F(Z,s)*(stop*L[-1]-sum(L[1:stop]))
        rows.append((M,T))
        masses.append(M8)
    assert tuple(rows)==(
        (F(3688536843463,500000000000),F(718793376172725248,244140625)),
        (F(3522272822259,500000000000),F(2527639970168500224,1220703125)))
    assert tuple(masses)==(F(290762843399,10**11),F(2907628433989,10**12))
    print("2522 independent Mobius coefficient norm ranks, and right-end Abel",tuple(rows),tuple(masses))


def ceil_fraction(x):
    return -((-x)//1)


@cache
def phi(j):
    d={k for k in range(1,isqrt(j)+1) if j%k==0}
    d|={j//k for k in d}
    v,r=divmod(3**j-1,prod(phi(k) for k in sorted(d-{j})))
    assert not r
    return v


def annulus():
    src=ROOT/"sources/2524"
    p,polys=json.loads((src/"annulus.json").read_bytes())
    assert p==7 and len(polys)==1
    a=tuple(int(x,16) for x in polys[0])
    b=tuple(x//gcd(*a) for x in a)
    assert tuple(x%7 for x in b)==(5,5,0,5,0)
    residues=tuple(sum(x*k**j for j,x in enumerate(b))%7 for k in range(7))
    assert all(residues)
    case=json.loads((src/"bridge_case.json").read_bytes())
    K=int(case["k_hex"],16)+985*81*11*23*29*31
    g,H,B=3**22610,3**34884,3**92378
    N=(H*H+1)//2
    A,S=(B-g)//2,(B+g)//2
    assert S==g*N
    p0,old_polys=json.loads((ROOT/"sources/2521/cubic.json").read_bytes())
    assert p0==13 and len(old_polys)==1
    cubic=tuple(int(x,16) for x in old_polys[0])
    c0=tuple(x//gcd(*cubic) for x in cubic)
    assert sum(x*pow(-K,j,N) for j,x in enumerate(cubic))%N==0
    assert sum(abs(x)*2**(5500*j) for j,x in enumerate(cubic))<K
    assert all(sum(x*k**j for j,x in enumerate(c0))%13 for k in range(13))
    low,high=K+2**5500+1,K+2**7627
    center=(low+high)//2
    r=high-center
    assert sum(x*pow(-center,j,N) for j,x in enumerate(a))%N==0
    assert sum(abs(x)*r**j for j,x in enumerate(a))<low
    assert 20**5*(N*r**10)**2<low**10
    assert 3*(N**8*r**20).bit_length()==3111450
    assert 1+8*(high-low).bit_length()==61017

    def prim(p):
        while p and p[-1]==0:
            p=p[:-1]
        L=lcm(*(c.denominator for c in p))
        q=[int(c*L) for c in p]
        G=gcd(*q)
        return tuple(c//G for c in q) if G else ()
    def rem(a,b):
        out=list(map(F,a))
        for i in range(len(a)-len(b),-1,-1):
            x=out[i+len(b)-1]/b[-1]
            for j,v in enumerate(b):
                out[i+j]-=x*v
        return prim([-c for c in out[:len(b)-1]])
    seq=[b,tuple(j*x for j,x in enumerate(b) if j)]
    while nxt:=rem(seq[-2],seq[-1]):
        seq.append(nxt)
    def change(x):
        Y,D=x.numerator,x.denominator
        vals=[sum(c*Y**j*D**(len(p)-1-j) for j,c in enumerate(p)) for p in seq]
        assert all(vals)
        return sum(a*b<0 for a,b in zip(vals,vals[1:]))
    sides=change(F(low-center)-F(1,2)),change(F(high-center)+F(1,2))
    assert sides[0]==sides[1]

    f=json.loads((src/"axes.json").read_bytes())[0]
    alpha=int(f["a_hex"],16)
    d=f["q"]*3**f["ell"]*prod(phi(j) for j in f["J"])
    t,b0=S//d,A//alpha
    assert t*d==S and b0*alpha==A
    sigma=(b0-13*alpha)**2+(t-13*d)**2
    U=B+sigma//26
    assert sigma%26==0 and U%2**32==1694572635
    assert sha256(format(U,"x").encode()).hexdigest()==f["expected_U_hex_sha256"]
    assert (g*K-t)%(256*13)==(S-d*g*K)%(256*13)==0 and N%K
    q=H//K+int(2*(H%K)>K)
    assert all(2*q-1<F(2*H,k)<2*q+1 for k in (low,high))
    er=[H-q*k for k in (low,high)]
    assert er[0]*er[1]>0 and ((min(map(abs,er))**2+1)//high).bit_length()==37371
    rounds=[]
    for k in (low,high):
        R=F(g*k)-F(13*N,k)
        rad=sigma-R*R
        assert R>0 and rad>0
        z=isqrt(rad.numerator//rad.denominator)
        assert z*z<=rad<(z+1)**2
        rounds.append((-z-int(z*z<rad),-z))
    ll,uu=rounds[0][1],rounds[1][0]
    xr,yr=map(lambda x:int(x,16),case["bridge"])
    assert xr<ll<uu<yr and (uu-ll).bit_length()==43465
    print("2524 quartic mod-7 residues",residues,"rational Sturm endpoint variations",sides,
          "width bits 43465, nearest-quotient lower bits 37371")


if __name__=="__main__":
    cycles()
    annulus()
    rank()

