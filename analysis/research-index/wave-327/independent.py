"""Exact independent checks. No third-party or producer-module imports."""
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import comb,gcd,isqrt,lcm,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


class Poly:
    """Trivariate polynomials over Q in a sparse monomial basis."""
    def __init__(self,c=0):
        if isinstance(c,dict):
            self.c={k:F(v) for k,v in c.items() if v}
        else:
            self.c={(0,0,0):F(c)} if c else {}

    def __add__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out=self.c.copy()
        for k,v in other.c.items():
            out[k]=out.get(k,0)+v
        return Poly(out)

    __radd__=__add__

    def __neg__(self):
        return Poly({k:-v for k,v in self.c.items()})

    def __sub__(self,other):
        return self+-other

    def __rsub__(self,other):
        return -self+other

    def __mul__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out={}
        for a,x in self.c.items():
            for b,y in other.c.items():
                k=tuple(i+j for i,j in zip(a,b))
                out[k]=out.get(k,0)+x*y
        return Poly(out)

    __rmul__=__mul__

    def __pow__(self,n):
        assert n>=0
        x=Poly(1)
        for _ in range(n):
            x=x*self
        return x


def bernstein():
    # Codes for r, for m*n*d*P/e, and for the reduced negative branch,
    # using v,d=1-m,g=1/(1+m),H=1/2 as slab boundaries.
    slabs=[
        ("v",0,1,"0","g","v/n","v"),
        ("v",0,1,"g","1","1/m","v"),
        ("nm",0,1,"g","1","1/m","r"),
        ("nm",F(1,2),1,"0","H","1/m","rd"),
        ("nm",0,F(1,2),"0","H","1/m","n"),
        ("nm",F(1,2),1,"H","g","1/m","r-v"),
        ("nm",0,F(1,2),"H","d","1/m","n"),
        ("nm",0,F(1,2),"d","g","1/m","r-v"),
        ("vm",0,F(1,2),"0","m","v/mn","rd"),
        ("vm",F(1,2),1,"0","H","v/mn","rd"),
        ("vm",F(1,2),1,"H","m","1/m","rd"),
        ("nd",0,F(1,2),"0","m","1/d","n"),
        ("nd",F(1,2),1,"0","m","1/m","n"),
        ("one",0,F(1,2),"m","d","1/n","n"),
        ("one",0,F(1,2),"d","1","1/m","n"),
        ("one",F(1,2),1,"m","1","1/m","n"),
    ]
    def bounds(m):
        return {"0":m*0,"1":m*0+1,"g":1/(1+m),"H":F(1,2),"d":1-m,"m":m}

    def check_cover(m):
        d=1-m
        values=bounds(m)
        for typ in ("v","nm","vm","nd","one"):
            end=(0,m) if typ in ("vm","nd") else (m,1) if typ=="one" else (0,1)
            pieces=[]
            for t,ml,mh,l,h,pcode,ncode in slabs:
                if typ!=t or not ml<=m<=mh:
                    continue
                lo,hi=values[l],values[h]
                assert end[0]<=lo<=hi<=end[1]
                pieces.append((lo,hi))
                for v in {lo,hi,(lo+hi)/2}:
                    if v==1:
                        continue
                    n=1-v
                    r={"v":v,"nm":n/m,"vm":v/m,"nd":n/d,"one":1}[typ]
                    pp={"v/n":v/n,"1/m":1/m,"v/mn":v/(m*n),"1/d":1/d,"1/n":1/n}
                    assert pp[pcode]==min(r*m,n)/(m*n)
                    for k in (F(0),F(2,3),F(1)):
                        nn={"v":v,"r":r,"rd":v+k*r*d,"n":v+k*n,"r-v":v+k*(r-v)}
                        assert nn[ncode]==min(r,v)+k*min(max(r-v,0),r*d,n)
            edge=end[0]
            for l,h in sorted(pieces):
                assert l<=edge
                edge=max(h,edge)
            assert edge==end[1]
    for m in (F(i,256) for i in range(1,256)):
        check_cover(m)

    m,v,u=(Poly({tuple(int(i==j) for i in range(3)):1}) for j in range(3))
    n,d=1-v,1-m
    h=v+n*u
    e=m*v+h*d
    cpos={"v/n":m*d*v,"1/m":n*d,"v/mn":d*v,"1/d":m*n,"1/n":m*d}
    coeffs=[]
    for typ,ml,mh,vl,vh,pcode,ncode in slabs:
        mr={"v":m*d*v,"nm":d*n,"vm":d*v,"nd":m*n,"one":m*d}[typ]
        # These are m*n*d times the negative capacities at the relevant breakpoints.
        w={"v":m*n*d*v,"r":mr*n,"n":m*n*d*h,
           "rd":m*n*d*v+(h-v)*d*d*(n if typ=="nm" else v),
           "r-v":m*n*d*v+(h-v)*d*(n-m*v)}[ncode]
        clear=h*h*n*d*d+mr*v-e*(e*cpos[pcode]+w)
        t,V,U=m,v,u
        M=ml+(mh-ml)*t
        S=1+M
        # Homogenize in v, so (1+m)^4 clears the two fractional slab boundaries.
        H={"0":Poly(0),"1":S,"g":Poly(1),"H":S*F(1,2),"d":S*(1-M),"m":S*M}
        Num=H[vl]+(H[vh]-H[vl])*V
        p=Poly(0)
        for (i,j,k),a in clear.c.items():
            assert j<=4
            p+=a*M**i*Num**j*S**(4-j)*U**k
        ds=tuple(max(I[i] for I in p.c) for i in range(3))
        bc=[]
        for J in product(*(range(dg+1) for dg in ds)):
            b=sum(a*prod(F(comb(j,i),comb(dg,i)) for j,i,dg in zip(J,I,ds))
                  for I,a in p.c.items() if all(i<=j for j,i in zip(J,I)))
            bc.append(b)
        assert min(bc)==0
        coeffs.append(tuple(bc))
    sizes=tuple(map(len,coeffs))
    assert sum(sizes)==1652 and len(sizes)==16
    print("2529 independent cleared polynomials and Bernstein counts",sizes,sum(sizes))


@cache
def cyclo(j):
    divs={d for d in range(1,isqrt(j)+1) if j%d==0}
    divs|={j//d for d in divs}
    a,b=divmod(3**j-1,prod(cyclo(d) for d in divs-{j}))
    assert not b
    return a


def hexhash(n):
    return sha256(format(n,"x").encode()).hexdigest()


def ceil(n,d):
    return -(-n//d)


def vp(a,p):
    j=0
    while a%p==0:
        j+=1
        a//=p
    return j


def sturm_variations(raw,num,den):
    def reduce(l):
        while l and l[-1]==0:
            l.pop()
        scale=lcm(*(a.denominator for a in l))
        l=[int(a*scale) for a in l]
        c=gcd(*l)
        return tuple(a//c for a in l) if c else ()
    def rem(A,B):
        a=list(map(F,A))
        for k in range(len(A)-len(B),-1,-1):
            c=a[k+len(B)-1]/B[-1]
            for j,b in enumerate(B):
                a[k+j]-=c*b
        return reduce([-v for v in a[:len(B)-1]])
    A=raw
    B=tuple(j*a for j,a in enumerate(A) if j)
    signs=[]
    while A:
        value=sum(a*num**j*den**(len(A)-j-1) for j,a in enumerate(A))
        assert value
        signs.append(value>0)
        A,B=B,rem(A,B) if B else ()
    return sum(i!=j for i,j in zip(signs,signs[1:]))


def bridge():
    deep=ROOT/"sources/2527"
    shallow=ROOT/"sources/2532"
    assert (deep/"bridge_case.json").read_bytes()==(shallow/"bridge_case.json").read_bytes()
    assert (deep/"axes.json").read_bytes()==(shallow/"axes.json").read_bytes()
    case=json.loads((deep/"bridge_case.json").read_bytes())
    certs=json.loads((deep/"deep.json").read_bytes())
    f=json.loads((deep/"axes.json").read_bytes())[0]
    B,g,H=3**92378,3**22610,3**34884
    A,S=(B-g)//2,(B+g)//2
    N0=(H*H+1)//2
    assert S==N0*g
    a=int(f["a_hex"],16)
    d=f["q"]*3**f["ell"]*prod(cyclo(j) for j in f["J"])
    assert A%a==S%d==0
    b,t=A//a,S//d
    L,R=b-13*a,t-13*d
    sigma=L*L+R*R
    U=B+sigma//26
    assert sigma%26==0 and U%2**32==1694572635
    assert hexhash(U)==f["expected_U_hex_sha256"]
    x,y=(int(z,16) for z in case["bridge"])
    assert x<y<0
    def bound(L):
        rad=sigma-L*L
        assert rad>0
        k=(isqrt(rad)+isqrt(rad+52*S))//(2*g)
        def cmp(k):
            delta=g*k*k-13*N0
            assert delta>0
            return delta*delta-rad*k*k
        k+=int(cmp(k+1)<=0)
        assert cmp(k)<=0<cmp(k+1)
        return k,k+int(cmp(k)<0)
    lo,hi=bound(x)[1],bound(y)[0]
    assert (hi-lo+1).bit_length()==37369
    K=int(case["k_hex"],16)+985*81*11*23*29*31
    assert lo<K<K+2**7627<hi and N0%K and K%96==73
    assert vp(52*A,3)==22610 and (52*A//3**22610)%3==1
    assert sigma%3==1 and gcd(N0,3)==1
    def rad(k):
        return sigma*k*k-(g*k*k-13*N0)**2
    assert vp(rad(K),3)==2
    # Newton doubling reconstructs the positive residue without the producer's digit lift.
    e,root=1,1
    while e<20000:
        e=min(2*e,20000)
        mod=3**e
        root=(root-(root*root-sigma)*pow(2*root,-1,mod))%mod
        assert (root*root-sigma)%mod==0
    Q=3**20000
    root=13*N0*pow(root,-1,Q)%Q
    assert all(gcd(k,3)==1 for k in (root,Q-root))
    signs=[]
    for residue,(p,ps) in zip(sorted((root,Q-root)),certs):
        start=lo+(residue-lo)%Q
        end=hi-(hi-residue)%Q
        span=(end-start)//Q
        midpoint=start+(span//2)*Q
        left,right=-(span//2),ceil(span,2)
        assert right.bit_length()==5669 and (span+1).bit_length()==5670
        assert 128*N0*right**6<start**4
        assert len(ps)==1 and p in (2,3)
        raw=tuple(int(v,16) for v in ps[0])
        theta=midpoint*pow(Q,-1,N0)%N0
        assert sum(a*pow(-theta,j,N0) for j,a in enumerate(raw))%N0==0
        assert sum(abs(a)*right**j for j,a in enumerate(raw))<start
        primitive=tuple(a//gcd(*raw) for a in raw)
        residues=tuple(sum(a*z**j for j,a in enumerate(primitive))%p for z in range(p))
        assert all(residues)
        st=tuple(sturm_variations(primitive,k,2) for k in (2*left-1,2*right+1))
        assert st[0]==st[1]
        signs.append((p,residues,st))
    def norm_gate(r):
        radius=ceil((hi-lo)//3**(2*r),2)
        return 128*N0*radius**6<lo**4
    assert not norm_gate(9742) and norm_gate(9743)
    print("2527 independent two lanes and rational Sturm",tuple(signs),"width 37369 and extraction threshold 9743")
    assert tuple(i for i in range(27) if rad(i)%27==9)==(8,19)
    c=[(3**(8*17*19*3**i)+1)//2 for i in range(4)]
    assert c[3]==N0 and all(c[i+1]%c[i]==0 for i in range(3))
    D3=N0//c[2]
    assert gcd(c[2],D3)==1 and N0%17**3==289
    D_B=gcd(d,D3)
    D=289*D_B
    assert N0%D==0 and D_B.bit_length()==7760 and ceil(lo,c[2]).bit_length()==516
    Ns=N0//D
    assert gcd(D,Ns)==1 and D<lo and D%864==289
    P=27*32*13*11*23*29*31
    j=(19*pow(D,-1,27))%27
    def crt_add(x,M,y,N):
        return (y+N*((x-y)*pow(N,-1,M)%M))%(M*N),M*N
    j,P0=crt_add(j,27,pow(D,-1,32),32)
    E=13*11*23*29*31
    j,P0=crt_add(j,P0,K*pow(D,-1,E)%E,E)
    assert P0==P
    roots17={j*j%17 for j in range(1,17)}
    pick=next(i for i in range(1,17) if (sigma-169*i*i)%17 in roots17
              and (sigma+52*A-169*i*i)%17 in roots17)
    assert pick==2
    j,P=crt_add(j,P,(-13*Ns*pow(t,-1,D_B))%D_B,D_B)
    j,P=crt_add(j,P,(Ns*pow(2,-1,17))%17,17)
    assert gcd(Ns,P)==1 and gcd(L*(b+13*a),D_B)==1
    W=(hi-D*j)//(D*P)-ceil(lo-D*j,D*P)+1
    assert W.bit_length()==21805 and vp(D*P,3)==3
    den=prod(16*i+1 for i in range(1,6731))
    assert den<=Ns<den*(16*6731+1)
    assert 2*prod(16*i for i in range(1,6731))>den
    assert ceil(W,3**8946)<=2**7627+1<ceil(W,3**8945)
    lower=W//2-2**6730
    lower_each=(W//3**8946)//2-2**6730
    assert (lower.bit_length(),lower_each.bit_length())==(21804,7625)
    print("2532 independent progression",hexhash(W),"order-layer bits",D_B.bit_length(),"refinement 8946, lower bits 21804 / 7625")


def common29():
    p=29
    for a,h in ((1,1),(3,7),(13,22),(28,28)):
        for lam,target in ((12,p-1),(-12,p-1),(1,-1)):
            b=a*lam%p
            # Orthogonality in the reflected frequency forces a*x+b*y=0 mod p.
            residues=[0]*p
            for x in range(1,p):
                y=-a*x*pow(b,-1,p)%p
                c=(-4*h*a*pow(x,-1,p)+4*h*b*pow(y,-1,p))%p
                residues[c]+=1
            assert len(set(residues[1:]))==1 and residues[0]-residues[1]==target
    for u,v,M,H in ((35,121,13,7),(9,25,7,15),(49,143,5,11)):
        Q=u*v
        ainv=pow(29*M,-1,Q)
        A=ainv*(v-u)%Q
        B=ainv*u%Q
        D=-4*H*ainv*(v+u)%Q
        assert gcd(A,Q)==1 and gcd(D,Q)==gcd(H,Q)
        for x in range(1,Q):
            if gcd(x,Q)!=1:
                continue
            for n,J in ((0,29),(1,7),(-31,52)):
                a=(A*n+B*J)*x+D*pow(x,-1,Q)
                f=ainv*(n*x-4*H*pow(x,-1,u))*v
                f+=ainv*((J-n)*x-4*H*pow(x,-1,v))*u
                t=A*x%Q
                assert (a-f)%Q==0
                assert (a-n*t-B*J*pow(A,-1,Q)*t-D*A*pow(t,-1,Q))%Q==0
    print("2531 independent orthogonality means 28/29, 28/29, -1/29 and composite CRT completion")


if __name__=="__main__":
    bernstein()
    bridge()

    common29()
