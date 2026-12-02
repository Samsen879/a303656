"""Independent arithmetic controls for the Wave 341 proofs and finite ledgers."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parent
M=4096
U=16384
P=177147
SCALE=10**24


def cycles(base,q):
    history=[]
    seen=set()
    while (r:=pow(base,len(history),q)) not in seen:
        history.append(r)
        seen.add(r)
    return history[history.index(r):]


def weights(q):
    return F(1,16) if q%2 else F(3,8) if not q%4 else F()


def cyc_counts(a,q):
    """Count circular differences, by autocorrelation rather than shift convolution."""
    f=sum(1<<(32*r) for r in a)
    g=sum(1<<(32*(q-1-r)) for r in a)
    vals=memoryview((f*g).to_bytes(8*q,"little")).cast("I")
    # Read native integers only after selecting the declared little-endian encoding.
    if sys.byteorder!="little":
        buf=(f*g).to_bytes(8*q,"little")
        vals=[int.from_bytes(buf[i:i+4],"little") for i in range(0,len(buf),4)]
    return [vals[q-1+r]+(vals[r-1] if r else 0) for r in range(q)]


def joint(q):
    a,b=(cycles(k,q) for k in (3,5))
    x,y=(cyc_counts(c,q) for c in (a,b))
    return F(sum(i*j for i,j in zip(x,y)),(len(a)*len(b))**2)


def moment_controls():
    # The right and left exponents are still counted independently as exponents,
    # with duplicate integer shifts preserved in this multiset.
    x=100
    shifts=Counter(3**c+5**d for c,d in product(range(x.bit_length()),repeat=2) if 3**c+5**d<=x)
    assert sum(shifts.values())==14 and shifts[28]==2
    equal=sum(k*k for k in shifts.values())
    assert equal==16
    def coefficient(h):
        out=F()
        for d in range(1,h+1):
            if h%d==0:
                out+=F(1 if d%2 else 3 if d%4==0 else -1,8*d)
        return out
    direct=sum(2*ms*mt*coefficient(t-s) for s,ms in shifts.items()
               for t,mt in shifts.items() if t>s)
    grouped=F()
    for q in range(1,x+1):
        c=Counter()
        for s,m in shifts.items():
            c[s%q]+=m
        grouped+=weights(q)*F(sum(v*v for v in c.values())-equal,q)
    assert direct==grouped==F(240097624679586631,9421943644713600)
    for h in range(1,128):
        d=h
        while d%2==0:
            d//=2
        assert coefficient(h)==F(abs(2*h//d-3)*d,8*h)*sum(F(1,v) for v in range(1,d+1) if d%v==0)
    for q in range(1,52):
        hist=Counter((a+b)%q for a,b in product(cycles(3,q),cycles(5,q)))
        assert joint(q)==F(sum(v*v for v in hist.values()),sum(hist.values())**2)
    assert joint(21)==F(2,27) and joint(3)*joint(7)==F(31,432)
    assert F(1,2)+F(39,128)*F(64,89)==F(64,89)
    assert F(7,96)+F(2,3)==F(13,32)+F(1,3)==F(71,96)
    print("Original repeated labels, 2-adic coefficient, independent joint residues and four-case exponents",flush=True)


def prime_list(n):
    flags=bytearray(b"\1")*(n+1)
    flags[:2]=b"\0\0"
    for p in range(2,isqrt(n)+1):
        if flags[p]:
            flags[p*p::p]=b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if flags[p]]


def prime_divisors(n,primes):
    out=[]
    for p in primes:
        if p*p>n:
            break
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
    if n>1:
        out.append(n)
    return out


def section_masses():
    primes=prime_list(P)
    flags=[1]*(U+1)
    smooth=[1]*(U+1)
    # Keep the odd part separate to apply a single two-primary factor.
    odds=[F(1)]*(U+1)
    for p in primes:
        if p in (2,3):
            continue
        o=p-1
        for d in prime_divisors(o,primes):
            while o%d==0 and pow(3,o//d,p)==1:
                o//=d
        if o>U:
            continue
        initial=p
        while pow(3,o,initial*p)==1:
            initial*=p
        for multiple in range(1,U//o+1):
            lift=multiple
            power=initial
            while lift%p==0:
                lift//=p
                power*=p
            n=o*multiple
            smooth[n]*=power
            odds[n]*=F(p*power-1,(p-1)*power)
    for p in primes:
        if p>U:
            break
        for d in range(p,U+1,p):
            flags[d]=-flags[d]
        for d in range(p*p,U+1,p*p):
            flags[d]=0
    moebius=[F()]
    for d in range(1,U+1):
        moebius.append(moebius[-1]+F(flags[d],d))
    # Only floor(U/n) is needed. Signed Möbius terms are rounded upward as whole rationals.
    pow_bound=[1]
    limit=3**U
    while pow_bound[-1]<limit:
        pow_bound.append(pow_bound[-1]*(P+1))
    smooth_bill=residual_bill=0
    for n in range(1,U+1):
        two=2 if n%2 else 4*(n & -n)
        w=odds[n]*(F(1,4)-F(3,8*two))
        r,rem=divmod(3**n-1,two*smooth[n])
        assert r>=1 and not rem
        k=bisect_right(pow_bound,r)-1
        assert 0<=k<P
        for item,tag in ((w*moebius[U//n]/n,"smooth"),(w*F(k,n*(P-k)),"residual")):
            top=-(-(item*SCALE).numerator//(item*SCALE).denominator)
            if tag=="smooth":
                smooth_bill+=top
            else:
                residual_bill+=top
    return F(smooth_bill,SCALE),F(residual_bill,SCALE)


def enclosure():
    prefix=envelope=F()
    for q in range(1,M+1):
        if not (wt:=weights(q)):
            continue
        u=q
        while u%3==0:
            u//=3
        envelope+=wt/F(q*len(cycles(3,u)))
        prefix+=wt*joint(q)/q
    smooth,residual=section_masses()
    high=F(77,24*U)*(14+F(21,5)*(2*(U.bit_length()-1)+6))/8
    assert high==F(3773,983040)
    upper=prefix+F(3,2)*(smooth+residual+high)-envelope
    lo=F("0.173417618558")
    hi=F("0.184361195934")
    pi0=4*sum(F((-1)**i,(2*i+1)*v**(2*i+1)) for i in range(14) for v in (2,3))
    pi1=pi0+4*sum(F(1,29*v**29) for v in (2,3))
    assert lo<prefix<upper<hi
    assert pi0*pi0/(64*upper)>F("0.83646977")
    assert pi1*pi1/(64*prefix)<F("0.88925549")
    dL=pi0*pi0/(64*upper)
    dU=pi1*pi1/(64*prefix)
    explicit=[1-F(v,10**18) for v in (152272181617279058,108749336011003550,87961927757742130)]
    assert dL<explicit[0]<dU<min(explicit[1:])
    print("Independent autocorrelation prefix and signed Möbius-sum enclosure reproduce both directed intervals",flush=True)


def native():
    # Frozen window receipt, plus a second contraction of the nested signed intervals.
    packet=json.loads((ROOT/"sources/2751/full_receipt.json").read_bytes())
    fixture=json.loads((ROOT/"sources/wave-339/fixtures-qp3.json").read_bytes())
    n,g,h,a,sigma,el,eu,lo,hi,q,r1=(int(fixture[k],0) for k in
        ("N","g","H","A","sigma","EL","EU","lo","hi","q","R1"))
    p3,p2=55432752090077377,18989666581892763852612577
    factor=q*p3
    size=1<<34
    assert packet["s"]==1 and packet["j"]==13 and packet["width"]==size
    assert not packet["actual_full_square_hits"]
    for phase,window,terminal in zip((1,17),packet["windows"],(3837367,3838845)):
        start,stride,length=window["native"]
        lower,upper=window["physical"]
        assert (lower,upper)==(-(-el//factor),eu//factor)
        assert window["key"]==[1,phase] and (factor*start)%96==phase
        end=start+stride*(length-1)
        assert start-stride<lower<=start<=end<=upper<end+stride
        assert stride==32*3**27 and length==12066264297880
        assert -(-length//size)==window["blocks"]==703
        assert window["count"]==terminal and window["visited"]==85984210657
        assert gcd(int(window["product"],16),r1)==1
    e=6065816916062199861209125813070686788456503315399162885777
    assert n%e==e%q==0 and el<=e<=eu and lo<=n//e<=hi
    t=g*(n//e)-13*h*e
    k=sigma-t*t
    assert t>0 and 0<k<k+52*a
    assert all(isqrt(v)**2!=v for v in (k,k+52*a))
    assert gcd(e//q,r1*p2*p3)==p3
    print("Native j13 s=1 sign endpoints, signed stock product units and original nonsquare control",flush=True)


if __name__=="__main__":
    moment_controls()
    enclosure()
    native()
