"""Here: TMPDIR="$PWD/.work" python3 -I -B -S code/lowexception_join.py | cmp - code/receipts/lowexception_join.txt"""
from fractions import Fraction as F
from math import isqrt, ceil, floor, prod
from pathlib import Path
from functools import lru_cache

R=Path(__file__).resolve().parent/"receipts"
A=10**24
E=10**18
T=10**12
J=10**10
ROOT=10**36
def upperroot(x):
    n=isqrt(x.numerator*ROOT**2//x.denominator)
    assert F(n,ROOT)**2<=x<F(n+1,ROOT)**2
    return F(n+1,ROOT)
@lru_cache(None)
def lines(name):
    return [s.split() for s in (R/(name+".txt")).read_text().splitlines() if s.strip()]
def row(name,tag):
    tag=tag.split()
    r,=[s for s in lines(name) if s[:len(tag)]==tag]
    return r[len(tag):]
def charges():
    # All 42 d=1 rows in LOWDIRECT and just the 17,19,23 removal for owner positions.
    low=lines("lowdirect_low")
    x=sum(int(r[-3]) for r in low)
    assert x==8693369819820 and len(low)==42
    y=int(row("lowexception_rebate","result 17 23")[3])
    assert y==26527758632113
    beta=5*F(4*x+y,2**56)
    assert ceil(5*A*F(y,2**56))==int(row("lowexception_price","carry 46")[0])
    # Unused survivors in V (last column of (4334)) get a per-window upper bound.
    primes=(3,5,7,11,13,17,19,23,29,31,37,41,43,47)
    assert prod(primes)>2**56 and len(primes)==14
    n=e=v=b=0
    lost=F()
    for j in range(47,57):
        r=list(map(int,row("lowexception_near_run",f"window {j}")))
        assert len(r)==9 and r[2]>=r[3]
        n+=r[3];e+=r[2];b+=r[-2];v+=r[-1]
        lost+=F((r[2]-r[3])*2**12,2**(j-1))
    assert (e,n,b,v)==(3496389909,3496388800,7147889754803402542,4770516685620640693)
    # No rounding loss on kept rows apart from one ulp per retained V.
    rebate=5*(F(v-n,2**76)-lost)
    assert 0<rebate<5*F(b,2**76)
    print("old",ceil(A*beta),"reduction",floor(A*rebate),"lost_upper",ceil(A*5*lost))
    prices=lambda tag:[F(int(s),A) for s in row("lowexception_price",tag)]
    extra=F("0.000319911")+F("0.000003850394")
    h=prices("fixed 1")
    cut=prices("carry 56")[1]
    out={"same":beta,"one":h[0]-rebate,"plus":h[-1]+extra-rebate}
    for x in (15,31,63,127):
        out[str(x)]=prices("fixed "+str(x))[-1]+extra-rebate
    slope=F(5*int(row("lowexception_rebate","result 67 97")[-1]),2**56)
    assert slope==F(5*1055020057701,2**56)
    for x in (15,31,63,127):
        assert abs(out[str(x)]-out["plus"]-(x-1)*slope)<F(1,A)
    for x in (23,41,52,48):
        out["fit"+str(x)]=out["plus"]+(x-1)*slope
    for key,mu in (("p","23/200"),("e","1/8")):
        r=prices("price "+mu+" 1")
        assert len(r)==11
        out[key+"46"]=r[-1]+extra-rebate
        out[key+"56"]=r[-1]+extra-cut
        out[key+"plain"]=r[7]
    assert ceil(T*out["e56"])==19482240326 and ceil(T*out["p56"])==12974132844
    assert out["eplain"]==F(".018450091606998743966921")
    assert out["pplain"]==F(".011941984125220560322275")
    for name,q in out.items():
        print("beta",name,ceil(q*A))
    return out

def offer(P,N,O,b):
    # Only integer tests are used in this search. The displayed rational pairs
    # stand alone as upper-bound certificates; no global optimality is needed.
    def choose(i):
        t=F(i,J)
        a=(1-t)**2*P+N
        left=i//5
        right=J
        while left+1<right:
            k=(left+right)//2
            # sign of the partial derivative wrt eta
            if a*(5*J)**2/(5*k-i)**2+O*J**2/k**2>4:left=k
            else:right=k
        def price(k):
            eta=F(k,J)
            assert 0<=t<=1 and t/5<eta
            return (1-t)*b+eta+a/(4*(eta-t/5))+O/(4*eta),i,k
        return min(price(right),price(left)) if 5*left>i else price(right)
    l=0;r=J
    while r-l>5:
        i=(2*l+r)//3;k=(l+2*r)//3
        if choose(i)<choose(k):r=k
        else:l=i
    return min(choose(k) for k in range(l,r+1))

def main():
    fees=charges()
    L=F(".000095757180879718")
    M=F(".008844915889698844")
    print("joint c beta original_room unbent_room t eta room (rooms in 1e-12; t,eta in 1e-10)")
    for c in ("00","01","10","11"):
        key=row("sharednorm","joint "+c+" nonzero")
        original=int(key[8])
        u,v,z=(F(int(x),E) for x in key[:3])
        q=F(int(row("sharednorm","cost "+c)[1]),E)
        d=F(int(row("sharednorm","test "+c)[0]),E)
        assert key[7]=="room" and int(key[4])==E*(M+F(".000915824368320"))
        # P lower, N upper, q-u upper. The +-1 guards are strict grid errors.
        P=z-v-F(1,E);N=u-P
        O=q-u+F(1,E)+M+2*upperroot(v*M)
        assert 0<P<u and N>0 and O>0
        print("support",c,ceil(E*P),ceil(E*N),ceil(E*O))
        for tag,b in fees.items():
            if tag.startswith('fit') and tag!={'00':'fit23','01':'fit41','10':'fit52','11':'fit48'}[c]:continue
            val,i,k=offer(P,N,O,b)
            simple=d-L-b-upperroot(q+M+2*upperroot(v*M))
            gap=d-L-val
            assert 0<gap and gap>simple
            if tag in ("same","one","plus","15") or tag.startswith('fit'):
                assert floor(T*gap)>original
            t=F(i,J);a=F(k,J)
            assert 0<=t<=1 and t/5<a and (1-t)*b+a+(u-(2*t-t*t)*P)/(4*(a-t/5))+O/(4*a)==val
            print("joint",c,tag,original,floor(T*simple),i,k,floor(T*gap))
    print("PASS")
if __name__=="__main__":
    main()
