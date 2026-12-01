"""Independent log guards, exact raw-square controls, and four literal D13 fixtures."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
FIX=HERE/"sources"/"2457"


def ln_unit(x, terms=40):
    y=F(x-1,x+1)
    low=2*sum(y**(2*j+1)/(2*j+1) for j in range(terms))
    return low, low+2*y**(2*terms+1)/((2*terms+1)*(1-y*y))


def ln_int(z):
    e=z.bit_length()-1
    a,b=ln_unit(2)
    c,d=ln_unit(F(z,2**e))
    return e*a+c,e*b+d


def guard():
    ln2low,ln2up=ln_unit(2)
    assert F(693147,10**6)<ln2low<ln2up<F(694,1000)
    for multiplier,k,j,latslack,budget in (
        (3650,28,13000,15370015092836698,(1881,960,874)),
        (3550,27,13500,10133643147407415,(1880,960,878)),
    ):
        ell=multiplier*2**50
        z,h3,h5=k*2**55,2**30,j*j
        cap=F(693147,10**6)*ell
        c=F(99,100)*cap
        a,b=F(91,100)*c,F(621,1000)*c
        K=F(167,500)*h3*h3+F(49,100)*h5*h5
        L,U=ln_int(z)
        assert 41<L<U<42
        ratio=K/((z-1)*L)
        assert ratio<F(1,100)<K/((z-1)*38)
        assert (cap/2-F(1001,1000)*z-K-230*F(694,1000)).__floor__()==latslack
        assert F(ell,2**13)>4*60011+400 and a>b>z and c*c>9*z
        assert F(1098613,10**6)*(a+4)+F(1386295,10**6)<c
        assert F(1609438,10**6)*(b+4)+F(1386295,10**6)<c
        assert tuple((v**32).bit_length()-1 for v in ((z-1)//2,h3,h5))==budget
        depths=[]
        for p in (5,17):
            e=0
            while p**(e+1)<=z:
                e+=1
            for base in (3,5):
                if base==p:continue
                assert pow(base,(p-1)//2,p)==p-1 and pow(base,p-1,p*p)!=1
            assert (p-1)*p**e>max(h3,h5)
            depths.append(e)
        print(multiplier,"inflation upper / 10^12",(-(-ratio*10**12).__floor__()),
              "log slack",latslack,"depths",depths)

    for x in (F(1_901,4),F(1_903,4),F(1735,3),F(1100)):
        N=(2*x).__floor__()-x.__floor__()
        assert abs(N-x)<=F(1,2)
        assert all((2*x-s).__floor__()-(x-s).__floor__()==N for s in (0,3,28,28,121))


def sqrt_up(x):
    scale=10**15
    m=isqrt(x.numerator*scale*scale//x.denominator)
    return F(m+(F(m*m,scale*scale)<x),scale)


def raw_controls():
    # Full Euler mass includes rough powers. Smooth part at 2, rough part
    # at 101 and 103, and take the full geometric upper envelope.
    T=F(2)
    rough=(101,103)
    x=sum(F(1,p) for p in rough)
    measured=T*sum(F(1,101**a*103**b) for a,b in product(range(4),repeat=2) if a+b)
    assert measured<=T*(prod(F(p,p-1) for p in rough)-1)<=T*x/(1-x)

    def hist(base,L,d):
        return {j:F(n,L) for j,n in Counter(pow(base,i,d) for i in range(L)).items()}

    def pval(d,p):
        e=0
        while d%p==0:
            e+=1
            d//=p
        return e

    def stationary(base,d):
        e=pval(d,base)
        u=pow(base,e,d)
        v=u*base%d
        k=1
        while v!=u:
            k+=1
            v=v*base%d
        return e,{pow(base,i+e,d):F(1,k) for i in range(k)}

    def convolve(x,y,d):
        z=Counter()
        for a,b in product(x,y):
            z[(a+b)%d]+=x[a]*y[b]
        return z
    def error(x,y):
        return sum((x.get(i,0)-y.get(i,0))**2 for i in x.keys()|y.keys())

    for n,sizes in ((5**4*7,(2,3)),(3**3*5**2,(2,2)),(16*7,(11,7))):
        e,p=stationary(3,n)
        f,q=stationary(5,n)
        h,k=sizes
        a,b=hist(3,h,n),hist(5,k,n)
        da,db=error(a,p),error(b,q)
        assert da<=F(1,h)+F(e*e,h*h) and db<=F(1,k)+F(f*f,k*k)
        err=error(convolve(a,b,n),convolve(p,q,n))
        limit=sqrt_up(F(3,2)*(da+db))+sqrt_up(F(2))*(F(e,h)+F(f,k))
        assert err<=limit**2
    assert sum(F(j*j*4,5**(j+1)) for j in range(40))<F(3,8)
    assert sum(F(j*j*2,3**(j+1)) for j in range(40))<1
    print("exact rough and preperiod controls, including axes shorter than the transient")


def fixtures():
    # Use the published factor construction solely as an authenticated input
    # builder. The witness-level program below does not import its verifier.
    prefix=(FIX/"compact_origin_certificate.py").read_text().split(
        "# h,k,b73,b956353,b5301533;",1)[0]
    assert prefix.count("atoms.sort()")==1
    facts={}
    exec(compile(prefix,str(FIX/"compact_origin_certificate.py"),"exec"),facts)
    atoms=facts["atoms"]
    plus=[(int(x,16),k) for x,k in literal_eval((FIX/"compact_stock.txt").read_text())]
    stock=loads((FIX/"axes.json").read_bytes())
    reference=int(stock[0]["a_hex"],16)
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    P,Q=956353,5301533
    little=16*13*73*P*Q
    assert little*C*prod(v**c for v,c in atoms)==A
    assert C*prod(v**c for v,c in plus)==S

    def limb(code, factors):
        place=1
        t=1
        for prime,cap in factors:
            t *= prime**((code//place) % (cap+1))
            place *= cap+1
        assert 0<=code<place
        return t

    E=(20748,45220,13260,184756,15708,20020,12540)
    Fp=(73,1181,29,5501,53,P,Q)
    I=(7,11,19,23,31,101399)
    assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in Fp+I)
    stock_height=25+B*B
    cases=[
        (0,(587364,139218),17,(84681,1057),None,2248739291,(307867,1),[Q],
         1084720398823896034,"eaab07dea06bdba2479f7d63cca35756fd1905f50e633ebaee35fa15e0b9da10"),
        (22610,(667361,110812),8,(117915,4678),None,1555109659,(120886,1),[Q],
         1110222034229750514,"d5c0cfe47502d1d1087b422756a7eeb6476a655eaa694546e04bab152f5cbf2a"),
        (0,(587364,139218),8,(815214,3496811),(3,1,0,0),3846546331,(-1,-1),[P,Q],
         1040598790522031531,"2129e6c1bad565c72b89f010ce2d792b0f813b743ba27a71cc34c60f1ec3a938"),
        (22610,(667361,110812),24,(1253513,1025819),(3,0,0,0),1006844955,(1,1),[P,Q],
         1403819739635149586,"67be07884aa431ab4e0b55d9c81f82af624fa910f79b4764cf8404374d53ba91"),
    ]
    anchors={}
    ns=set()
    for ell,(da,db),k,(u,v),mark,tag,(r1,r2),wanted,height,digest in cases:
        d=3**ell*limb(da,plus[:19])*limb(db,plus[19:])
        t,rem=divmod(S,d)
        assert not rem and (d//3**ell)%3!=0
        if ell in anchors:
            assert anchors[ell]==(d,t)
        anchors[ell]=(d,t)
        sub=atoms[:(34 if mark is None else 44)]
        strip=prod(v**c for v,c in sub)
        if mark is None:
            a0=reference//gcd(reference,strip)
        else:
            h,e,f,g=mark
            a0=reference//gcd(reference,strip*little)*13*2**h*73**e*P**f*Q**g
        mid=len(sub)//2
        a=a0*3**k*limb(u,sub[:mid])*limb(v,sub[mid:])
        s,rem=divmod(A,a)
        assert not rem and (a//3**k)%3 and s%13==8*t%13 and a%13==0
        assert pow(d,76,Q)==pow(S*pow(13,-1,Q),38,Q)
        x,xr=divmod(3*(s-13*a)+2*(t-13*d),26)
        y,yr=divmod(3*(t-13*d)-2*(s-13*a),26)
        assert not xr and not yr and (6*x-4*y,4*x+6*y)==(s-13*a,t-13*d)
        legs=((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
        z,za,zd,zad=(2*(u*u+v*v) for u,v in legs)
        U=B+z
        assert (za,zd,zad)==(U-C,U+C,U+B)
        assert U==(169*(a*a+d*d)+s*s+t*t)//26
        left=(2*(legs[0][0]*legs[3][0]-legs[0][1]*legs[3][1]),
              2*(legs[0][0]*legs[3][1]+legs[0][1]*legs[3][0]))
        right=(2*(legs[1][0]*legs[2][0]-legs[1][1]*legs[2][1]),
               2*(legs[1][0]*legs[2][1]+legs[1][1]*legs[2][0]))
        n=25+U*U
        assert n==stock_height+sum(x*x for x in left)==25+C*C+sum(x*x for x in right)
        assert tuple(x-y for x,y in zip(right,left))==(24*a*d,10*a*d)
        assert B<U<=isqrt(2*B*B+25) and stock_height<n<=2*stock_height
        assert (U%64,U%3,U%P,U%Q,U%2**32)==(27,2,r1%P,r2%Q,tag)
        assert 10**18*n//stock_height==height and sha256(f"{U:x}".encode()).hexdigest()==digest
        passed=[]
        for j,p in enumerate(Fp,1):
            U2=(U%p**2)**2%p**2
            residues=[(U2-pow(3,e,p**2))%p**2 for e in E]
            zeros=sum(1<<i for i,diff in enumerate(residues) if diff%p==0)
            target=sum(1<<(i-1) for i in range(1,8) if (i&j).bit_count()%2)
            if zeros==target and all(residues):
                passed.append(p)
        assert passed==wanted
        for p,e in product(I,E):
            assert (U%p)**2%p!=pow(3,e,p)
        ns.add(n)
        print("fixture",tag,ell,k,tuple(passed),height,digest)
    assert len(ns)==4


if __name__=="__main__":
    guard()
    raw_controls()
    fixtures()
