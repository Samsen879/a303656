"""Independent onset, reservoir, H91 and RMS arithmetic for Wave 306."""
import argparse
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import runpy
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "sources"
SPECS = {61: (2**59, 27554, 15092), 62: (2**60, 32768, 17947),
         63: (18*2**57, 35000, 1000)}
SCALED = 10**12


def onset_controls():
    lower = sum(F(1, k * 2**k) for k in range(1, 41))
    log2_hi = lower + F(1, 41*2**40)
    assert F(693147,10**6) < lower < log2_hi < F(694,1000)

    n = 2**59
    assert SPECS[61][1:] == (isqrt(isqrt(n)),isqrt(isqrt(9*n//100)))
    table = []
    for s, ell in [(61,2**61), (62,4088*2**50), (62,4089*2**50),
                   (62,2**62), (63,2**63)]:
        z, j3, j5 = SPECS[s]
        a, b = j3*j3, j5*j5
        k = F(167,500)*a*a+F(49,100)*b*b
        c0 = F(693147,10**6)*ell
        c = F(99,100)*c0
        assert c > z/2 and c > 2*52+140 and c*c > 9*z
        assert c >= 2**55 and 0 < k/((z-1)*38) < F(1,100)
        assert F(1098613,10**6)*(F(91,100)*c+4)+F(1386295,10**6)<c
        assert F(1609438,10**6)*(F(621,1000)*c+4)+F(1386295,10**6)<c
        lattice = c0/2-F(1001,1000)*z-k-230*F(694,1000)
        ap = F(ell,2**13)-4*60011-400
        assert lattice>0 and ap>0
        if ell == 4089*2**50:
            assert lattice > 5_571_423_825_228_818
        depths=[]
        for p in (5,17):
            e=0
            while p**(e+1)<=z:
                e+=1
            for base in (3,5):
                if base == p:
                    continue
                assert pow(base,(p-1)//2,p)==p-1
                assert pow(base,p-1,p*p)!=1
            assert (p-1)*p**e>max(a,b)
            depths.append(e)
        assert depths=={61:[25,14],62:[25,14],63:[26,14]}[s]
        table.append((s,ell,lattice.__floor__(),int(ap),depths))
    # Exact floor normalization and shifted windows. The fractional-part
    # identity reduces any real X to the two halves of [0,1).
    for i in range(129):
        x = 1200 + F(i,129)
        denominator = (2*x).__floor__() - x.__floor__()
        assert abs(denominator-x) <= F(1,2)
        for shift in (3,8,28,28,55):
            assert (2*x-shift).__floor__()-(x-shift).__floor__()==denominator
    assert F(9999,10000)*2**60 > log2_hi*2**60
    assert 2**61<4088*2**50<4089*2**50<2**62
    print("guards (s, exponent, lattice slack floor, AP margin, retained depths)",table)


def groups(full):
    engine = runpy.run_path(str(SRC/"wave-305"/"independent.py"))
    script = SRC/"2451"/"replay.py"
    code = script.read_text().split("\nreplay(True)",1)[0]
    sys.argv = [str(script),str(SRC/"updates")]
    namespace = {"__name__":"wave_306"}
    exec(compile(code,str(script),"exec"),namespace)
    budgets = {s: tuple((x**32).bit_length()-1 for x in ((z-1)//2,j3*j3,j5*j5))
               for s,(z,j3,j5) in SPECS.items()}
    assert budgets == {61:(1855,943,888),62:(1887,960,904),63:(1925,966,637)}
    if full:
        p20,p24,p5 = engine["panel"]()
        calc=engine["directed"]
        for t, table in zip(("t20","t24","t5"),(p20,p24,p5)):
            value = calc(table,sorted(namespace[t]))
            assert value == namespace[t]
            namespace[t] = value
    values = {s:(namespace["t24"][a],namespace["t24"][b],namespace["t5"][c])
              for s,(a,b,c) in budgets.items()}
    assert values=={61:(802102096680,798423334454,798285436894),
                    62:(802131219569,798423334454,798364172054),
                    63:(802315982894,798423334454,797075124460)}
    print("terminal budgets",budgets)
    print("terminal factors",values)
    if full:
        for f,r in ((True,0),(False,0),(False,7),(False,8)):
            namespace["replay"](f,r)


def tonelli(a,p):
    a%=p
    assert pow(a,(p-1)//2,p)==1
    q,d=p-1,0
    while q%2==0:
        q//=2
        d+=1
    n=2
    while pow(n,(p-1)//2,p)!=p-1:
        n+=1
    x,t,c=pow(a,(q+1)//2,p),pow(a,q,p),pow(n,q,p)
    while t!=1:
        j=1
        while pow(t,2**j,p)!=1:
            j+=1
        assert j<d
        u=pow(c,2**(d-j-1),p)
        x,t,c,d=x*u%p,t*u*u%p,u*u%p,j
    assert x*x%p==a
    return x


def h91():
    e=int((SRC/"2438"/"E.txt").read_text())
    s=int((SRC/"2438"/"S.txt").read_text())
    g=gcd(e,s)
    c, rem=divmod(s,657*g)
    assert not rem and g==600836544 and gcd(c,657)==1
    p=67763063787851521
    r=29*137*293*1187
    z1,z2=55*43*r,11*43*r
    plist=(2,3,5,11,43,29,137,293,1187)
    assert all(all(q%d for d in range(2,isqrt(q)+1)) for q in plist)
    assert p-1==256*81*z1
    assert pow(14,p-1,p)==1
    assert all(gcd(pow(14,(p-1)//q,p)-1,p)==1 for q in plist)
    assert c%z1==0 and gcd(c,p)==1

    P=p*p
    def trace(u,j,mod):
        return (pow(u,j,mod)+pow(pow(u,-1,mod),j,mod))%mod
    def lift_root(a,t):
        b=(a-p*((a*a-t*a+1)//p)*pow(2*a-t,-1,p))%P
        assert (b*b-t*b+1)%P==0
        return b
    def reciprocal_root(t):
        return (t+tonelli(t*t-4,p))*pow(2,-1,p)%p
    def exact_order(u,k,qs):
        assert pow(u,k,p)==1
        assert all(pow(u,k//q,p)!=1 for q in qs)
    def Fp(t):
        return t*t+356*t+49284
    def ch(t):
        return pow(t%p,(p-1)//2,p)

    half=78960998
    a=reciprocal_root(half)
    aP=lift_root(a,half)
    b=a*a%p
    roots={( -356+i*tonelli(356**2-4*49284,p))*pow(2,-1,p)%p for i in (-1,1)}
    t1,t2=39045915238913418,28717148548937747
    assert roots=={t1,t2}
    assert all(ch(j)==1 for j in (10,23,-11))
    o,v=tonelli(5,p),tonelli(759,p)
    assert all(ch(j)==1 for j in (3+2*o,3-2*o,v-22,-v-22))
    assert all(ch(t-2)==ch(t+2)==1 for t in roots)
    rr1,rr2=reciprocal_root(t1),reciprocal_root(t2)
    factors=[29,137,293,1187]
    exact_order(pow(b,g,p),9*r,[3,*factors])
    exact_order(rr1,9*z1,[3,5,11,43,*factors])
    exact_order(rr2,9*z2,[3,11,43,*factors])
    for exponent, coeff in ((c,35172907743747521),(r,37471149270967435)):
        value=trace(aP,3*g*exponent,P)
        assert value==1+p*coeff and gcd(value+1,p)==1
    for t, rr, order, depth in ((t1,rr1,z1,30467127093683503),(t2,rr2,z2,18826243829447505)):
        assert Fp(t)%p==0
        tP=(t-p*((Fp(t)//p)*pow(2*t+356,-1,p)%p))%P
        assert Fp(tP)%P==0
        assert (trace(lift_root(rr,tP),3*order,P)+1)%P==p*depth
    assert Fp(trace(b,e,p))%p==23928454705157372
    w=trace(b,g*c,p)
    assert e//g%9==4 and trace(pow(b,g*c,p),4,p)==(2-w-w*w)%p
    assert (2-w-w*w)%p==trace(rr2,c,p)!=trace(rr1,c,p)
    v=25*11*43
    u,rem=divmod(c,v)
    assert not rem and gcd(u,v)==1 and u%r==0
    exact_order(pow(b,g*u,p),9,[3])
    for rr, order in ((rr1,z1),(rr2,z2)):
        k=9*order//gcd(9*order,u)
        assert k%11==k%43==0
        assert pow(pow(rr,u,p),k,p)==1
        assert all(pow(pow(rr,u,p),k//q,p)!=1 for q in (11,43))
    target=trace(b,e*u,p)
    assert ((trace(rr1,u,p)-target)*(trace(rr2,u,p)-target))%p==42228749115178320
    print("H91 field roots, exact reciprocal orders, signed period depths, and frozen/linked controls")


def rms_controls():
    r = F(1,40)
    width = 1-r-F(1,5)
    k = F(3,4) + (1-2*r)/2
    for s, gain in [(F(33,40),F(1,160)),(F(5,6),F(1,80))]:
        assert F(2,3)<width<s<1-2*r
        assert min(r,F(3,2)*s-k)/2==gain
    assert F(29,2000)+F(1,5)<F(1,3)
    print("RMS shell and all-Brun size exponents")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--full-groups",action="store_true")
    full=p.parse_args().full_groups
    onset_controls()
    h91()
    rms_controls()
    groups(full)
