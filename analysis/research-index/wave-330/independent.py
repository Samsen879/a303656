"""Independent rational quadrature, phase and fixed-bridge controls."""
from ast import literal_eval
from bisect import bisect_left,bisect_right
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from zipfile import ZipFile
import json

ROOT=Path(__file__).resolve().parent
Z,H=2**26,27225


def ceil(x,d=1):
    return -((-x)//d)


def root_floor(x,k):
    x=int(x)
    u=1<<((x.bit_length()+k-1)//k)
    l=0
    while u-l>1:
        m=(u+l)//2
        if m**k>x:
            u=m
        else:
            l=m
    return u if u**k<=x else l


PLOG=10**44


def atanh_series(v):
    # Bounds 2*atanh(v), 0<=v<=1/3, on a directed integer scale.
    lo,hi=v*PLOG//1,ceil(v*PLOG)
    r2lo=lo*lo//PLOG
    r2hi=ceil(hi*hi,PLOG)
    pl,ph=lo,hi
    y,z=0,0
    for k in range(56):
        y+=2*pl//(2*k+1)
        z+=ceil(2*ph,2*k+1)
        pl=pl*r2lo//PLOG
        ph=ceil(ph*r2hi,PLOG)
    assert 2*PLOG*F(1,3)**113/(113*(1-F(1,9)))<1
    return y,z+1


L2=atanh_series(F(1,3))


@cache
def ln_exact(x):
    q=F(x)
    assert q>=1
    e=q.numerator.bit_length()-q.denominator.bit_length()
    if q<2**e:
        e-=1
    y=q/F(2)**e
    a,b=atanh_series((y-1)/(y+1))
    return F(a+e*L2[0],PLOG),F(b+e*L2[1],PLOG)


def quad(B,jmax):
    alpha,eps=F(17,50),F(27,10000)
    E=(1-eps)*Z
    assert B**4*alpha**3<512 and H>(B/alpha)**2
    C=F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+eps)
    T=Z*2**20
    s=F(7,9)
    rem=F(2,root_floor(T**7,9))*((ln_exact(T/alpha)[1]/2+3)/s+F(1,2)/s**2)
    accum=0
    last=F(0)
    scale=10**38
    for k in range(-8,20):
        base=Z*F(2)**k
        for j in range(1,129):
            end=base*(1+F(j,128))
            a=max(H,isqrt(last//alpha))
            h=max(a,root_floor((last/B)**2,3))
            w=(end-last)/(E+last)
            inc=(ln_exact(a)[1]+3)*(w-w*w/2+w**3/3)/root_floor((a*h)**2,3)
            accum+=ceil(inc*scale)
            last=end
    assert last==T and alpha*H**2<T
    off=ceil(C*(F(accum,scale)+rem)*10**24/ln_exact(Z)[0])

    def bounds(x,n):
        grid=10**13
        t=F(root_floor(x*grid**n,n),grid)
        return t,t+F(1,grid)
    def gg(x,upper):
        return (ln_exact(x)[upper]+3)/bounds(x*x,3)[1-upper]
    credits=[]
    scale=10**42
    for j in range(1,jmax+1):
        inside=0
        bnd=(j+1)*H
        cap=bounds(F(bnd*bnd),3)[0]
        for k in range(128):
            l=F((128*j+k)*H,128)
            r=l+F(H,128)
            lower,upper=(B*r*q for q in bounds(r,2))
            Ahi=max(F(H),bounds(upper/alpha,2)[1])
            if Ahi>=l/j:
                continue
            slope=max(F(),lower-B*l*bounds(l,2)[1])
            lead=max(F(),gg(Ahi,0)-gg(l/j,1))
            tail=max(F(),1/bounds(r*r,3)[1]-1/cap)
            inside+=int(scale*slope*lead*tail/(E+upper))
        credits.append(int(C*F(inside,scale)*10**24/ln_exact(Z)[1]))
    return off,tuple(credits)


def four_ledgers():
    data=[
        (F(391,100),6,673005679032534044,4577281910045286,700506688793933886),
        (F(251,125),9,523512576950895598,2989750005787583,552601118616553143),
        (F(1967,1000),9,519331355844550462,2946847237837954,548462800278157636),
        (F(909,500),10,503610246420658671,2783566399380387,532904971692723412),
    ]
    for b,j,prior,rebate,total in data:
        off,credit=quad(b,j)
        assert off==prior and sum(credit)==rebate
        assert off-rebate+2801378708131500+6874886269932490+22402026693381137+1==total
        if j>=9:
            assert (b/F(17,50))**2*(j+1)**4>=(j+2)*H
        print("capacity",b,"gross",off,"credits",credit,"complete",total)


def hex_geometry():
    poly=[(F(a),F(b)) for a,b in [(-1,0),(0,-1),(1,-1),(1,0),(0,1),(-1,1)]]
    def clip(vertices,axis,c,sign):
        out=[]
        if not vertices:
            return out
        for a,b in zip(vertices,vertices[1:]+vertices[:1]):
            x,y=sign*(a[axis]-c),sign*(b[axis]-c)
            if x>=0:
                out.append(a)
            if (x<0<y) or (y<0<x):
                t=x/(x-y)
                out.append(tuple(u+t*(v-u) for u,v in zip(a,b)))
        return out
    def area(v):
        return abs(sum(x*z-y*w for (x,y),(w,z) in zip(v,v[1:]+v[:1])))/2 if v else F()
    A,B=F(1,2),F(1,3)
    for a,b in ((F(0),F(0)),(F(1,7),F(1,11)),(F(6,13),F(2,7))):
        cells=[]
        for i in range((-1-a)//A,(1-a)//A+1):
            for j in range((-1-b)//B,(1-b)//B+1):
                v=clip(poly,0,a+i*A,1)
                v=clip(v,0,a+(i+1)*A,-1)
                v=clip(v,1,b+j*B,1)
                v=clip(v,1,b+(j+1)*B,-1)
                if v:
                    w=area(v)/(A*B)
                    if w:
                        cells.append((i,j,w))
        W=sum(w for _,_,w in cells)
        s=F(1,A*B)
        assert W==3*s and all(F(0)<w<=1 for _,_,w in cells)
        i0=min(i for i,_,_ in cells)
        j0=min(j for _,j,_ in cells)
        for p in (5,7):
            L=[(2**(i-i0)*3**(j-j0),w) for i,j,w in cells]
            mass=defaultdict(F)
            for x,w in L:
                mass[x%p]+=w
            co=sum(x*x for x in mass.values())-sum(w*w for _,w in L)
            val=F(0)
            for x,w in L:
                for y,u in L:
                    d=abs(x-y)
                    if d:
                        e=0
                        while d%p==0:
                            e+=1
                            d//=p
                        val+=e*w*u
            assert val>=co>=W*W/s-W
            assert W*W/(W*W/s-W)==F(3,2)*s

    def shift(x,y,D):
        # Breakpoint cells for floor((point+shift)/D).
        pts=sorted({F(0),D,*[(-z)%D for z in (x,y)]})
        vals=[]
        for a,b in zip(pts,pts[1:]):
            t=(a+b)/2
            q=D*(((x+t)//D)-((y+t)//D))
            vals.append((q,(b-a)/D))
        assert sum(w for _,w in vals)==1
        assert sum(q*w for q,w in vals)==x-y
        assert sum(abs(q)*w for q,w in vals)==abs(x-y)
        assert all(abs(q-(x-y))<D for q,_ in vals)
        return vals
    for (x,y),(u,v) in product(((F(1,11),F(3,7)),(F(2),F(-1,3)),(F(1,4),F(1,4)),
                                (F(-3,5),F(1,23)),(F(1,49),F(-1,79))),repeat=2):
        d=abs(x+u-y-v)
        paid=sum(abs(q+r)*w*z for q,w in shift(x,y,A) for r,z in shift(u,v,B))-d
        assert 0<=paid<=max(0,A+B-d)
    m=1-4*(F(16,3)-2+F(1,5))/36
    assert m==F(82,135) and F(3,2)*m==F(41,45)
    mx=1-(F(4,3)-1+F(1,5))
    assert (F(2,3)+mx)/2==F(17,30)
    L3,L5=ln_exact(3),ln_exact(5)
    for B,loss in ((F(251,125),F(3)),(F(1967,1000),F(1,2))):
        d=B-loss*(L3[1]+L5[1])/isqrt(H)
        assert d>0 and d*d>F(17,20)**2*3*L3[1]*L5[1]
    d=F(909,500)-(L3[1]+L5[1])**2/(2*H)
    assert d>0 and min(L3[0],L5[0])>1 and d*d>F(41,30)**2*L3[1]*L5[1]
    print("weighted collision ratio 3s/2; common shift exact in both coordinates; hex mean",F(41,45),
          "rectangle mean",F(17,30),"; guards 2.008, 1.967, 1.818")


@cache
def cyclo(n):
    ds={i for i in range(1,isqrt(n)+1) if n%i==0}
    ds|={n//i for i in ds}
    q,r=divmod(3**n-1,prod(cyclo(i) for i in ds if i!=n))
    assert not r
    return q


def complement_audit():
    from io import BytesIO
    stack=(ROOT/"sources/2559/D13_fixed_U_192bit_order_factors.zip").read_bytes()
    for s in ("D13_fixed_U_primitive_divisor_gap.zip","D13_fixed_U_common_order_bridge.zip"):
        with ZipFile(BytesIO(stack)) as z:
            stack=z.read(s)
    with ZipFile(BytesIO(stack)) as z:
        stock=z.read("D13_fixed_U_linked_slopes_13adic.zip")
        geom=z.read("D13_fixed_U_shallow_top_complement.zip")
    with ZipFile(BytesIO(stock)) as z:
        q=[(int(x,16),e) for x,e in literal_eval(z.read("compact_stock.txt").decode())]
    with ZipFile(BytesIO(geom)) as z:
        fix=json.loads(z.read("axes.json"))[0]
        bridge=json.loads(z.read("bridge_case.json"))
    f=[p**e for p,e in q]
    B,g=3**92378,3**22610
    A,S=(B-g)//2,(B+g)//2
    assert S%g==0 and S//g==prod(f)
    HH=f[34]*f[36]
    N=S//g//HH
    aa=int(fix["a_hex"],16)
    d=fix["q"]*3**fix["ell"]*prod(cyclo(j) for j in fix["J"])
    assert A%aa==S%d==0
    sigma=(A//aa-13*aa)**2+(S//d-13*d)**2
    assert sigma%26==0 and (B+sigma//26)%2**32==1694572635
    def k_bound(L):
        u=sigma-L**2
        k=(isqrt(u)+isqrt(u+52*S))//(2*g)
        def delta(x):
            R=g*x*x-13*S//g
            assert R>0
            return R*R-u*x*x
        k+=int(delta(k+1)<=0)
        assert delta(k)<=0<delta(k+1)
        return k,k+int(delta(k)<0)
    x,y=[int(x,16) for x in bridge["bridge"]]
    lo,hi=k_bound(x)[1],k_bound(y)[0]
    EL,EU=ceil(N,hi),N//lo
    cut=EU//2**160
    assert cut==4230241392 and EL<=EU<f[28]
    extra={29:(1326817,689735055169),32:(1069228162081,),
           33:(2084833,),35:(3650447809,)}
    order={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
    known=q[:28]+[(p,1) for vals in extra.values() for p in vals]
    P=prod(p**a for p,a in known)
    red={}
    for i,o in order.items():
        e=prod(extra.get(i,()))
        assert f[i]%e==0 and cyclo(o)%f[i]==0 and gcd(o,f[i])==1
        red[i]=f[i]//e
    assert N==P*f[28]*prod(red.values()) and gcd(P,prod(red.values()))==1

    def balanced_gcd(i,l,u,mod,r):
        # Different partition from the supplied binary product-tree replay.
        left=ceil(l-r,mod)
        right=(u-r)//mod+1
        blocks=0
        for k in range(left,right,2048):
            end=min(k+2048,right)
            top=prod(prod(r+mod*j for j in range(i0,min(i0+32,end)))
                     for i0 in range(k,end,32))
            assert gcd(top,red[i])==1
            blocks+=1
        return right-left,blocks

    lane=[balanced_gcd(i,2,cut,o,1)[0] for i,o in order.items()]
    assert lane==[1728039,1546140,818545,576013,515380,90949]
    mins={i:1+o*(1+(cut-1)//o) for i,o in order.items()}
    Smax=EU//min(mins.values())
    assert f[25]>Smax and all(f[i]*f[j]>Smax for i,j in ((22,23),(22,24),(23,24)))
    print("2559 independent six complete progression gcd lanes",lane,"cutoff",cut)

    mods=(9,27,17,19)
    sq={p:{a*a%p for a in range(p)} for p in mods}
    roles=[{i for i,o in order.items() if o%p} for p in mods]
    assert roles==[{31},{29,30,31,35},{30,33},{29,32}]
    def gate(p,R):
        y=(sigma-R**2)%p
        return y in sq[p] and (y+52*A)%p in sq[p]
    @cache
    def support_cost(v):
        out=set(v)
        I=list(order)
        costs=[]
        for bit in range(1,1<<6):
            s={i for j,i in enumerate(I) if bit>>j&1}
            if all(s&roles[j] for j in out):
                costs.append(prod(mins[i] for i in s))
        return min(costs)
    def fail(s):
        R=13*HH*s%27
        j=2 if s%289==0 else int(s%17==0)
        z=s//17**j
        t=(g*(N//289)*pow(z,-1,17))%17
        d=13*HH*z%17
        ok17=gate(17,d) if j==0 else gate(17,t) if j==2 else (1-(t-d)**2)%17 in sq[17]
        R19=(g*N*pow(s,-1,19)-13*HH*s)%19
        return tuple(i for i,ok in enumerate((gate(9,R),gate(27,R),ok17,gate(19,R19))) if not ok)
    def products(items, cap):
        val=[1]
        for p,e in items:
            out=[]
            for k in range(e+1):
                u=p**k
                if u<=cap:
                    out.extend(x*u for x in val if x*u<=cap)
            val=out
        return sorted(val)
    from bisect import bisect_right
    ans=[]
    for i in (22,23,24):
        cap=Smax//f[i]
        L=products([y for j,y in enumerate(known[:17]) if i!=j],cap)
        R=products([y for j,y in enumerate(known[17:],17) if i!=j],cap)
        tot=bad=0
        for a in L:
            for b in R[:bisect_right(R,cap//a)]:
                s=f[i]*a*b
                tot+=1
                bad+=s*support_cost(fail(s))>EU
        ans.append((tot,bad))
    assert ans==[(8301,3239),(8279,3172),(7582,2886)]
    s=17*f[21]*f[23]
    assert set(fail(s))=={0,1}
    l,u=ceil(EL,s),EU//s
    step=lcm(27,96,order[31])
    lanes=[r for r in range(1,step,order[31]) if r%96 in (1,17) and gate(27,13*HH*s*r%27)]
    assert lanes==[31009,56849,124033,242897] and cut<l<=u<(cut+1)**2
    assert [balanced_gcd(31,l,u,step,r)[0] for r in lanes]==[5185]*4
    print("2559 independent support joins",ans,"four fixed-s lanes",lanes,"5185 each")


if __name__=="__main__":
    hex_geometry()
    four_ledgers()
    complement_audit()
