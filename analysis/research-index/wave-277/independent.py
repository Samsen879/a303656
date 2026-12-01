"""Independent interval arithmetic and controls for the Wave 277 certificate."""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, isqrt, prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "sources"
Z = 19*2**61
H3, H5 = 57500**2,52200**2
A3, A5, D = F(167,500), F(49,100), F(21,10)
C, a, b = F(644,2125), F(297,250), F(86,125)
EPS = F(9,100000)
THETA = F(502294012804831,768000000000000)
BETA = F(5,4)-THETA
GRID = 10**30
SCALE = 148619*10**18


def core(x):
    z = (x-1)/(x+1)
    sq = z*z
    terms = 2*sum((z*sq**i/F(2*i+1) for i in range(45)),F(0))
    return terms, terms+F(2,91)*z*sq**45/(1-sq)


LOW2, UP2 = core(F(2))


@lru_cache(None)
def log_bounds(y):
    x = F(y)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    lo, hi = core(x/F(2)**k)
    lo += k*(LOW2 if k>=0 else UP2)
    hi += k*(UP2 if k>=0 else LOW2)
    return F(lo*GRID//1,GRID),F(ceil(hi*GRID),GRID)


def roots(y,k):
    target = int(y*GRID**k)
    if k==2:
        lo = isqrt(target)
    else:
        lo,hi = 0, 2**ceil(F(target.bit_length(),k))+1
        while hi-lo>1:
            mid=(hi+lo)//2
            if mid**k <= target:
                lo=mid
            else:
                hi=mid
    return F(lo,GRID),F(lo+1,GRID)


def exact_math_controls():
    # A Proth certificate. For this G of index d, at least one coset
    # contains ⌊(N-1)/d⌋ shifted elements, by pigeonhole.
    p = 39*2**70+1
    assert 39%2 and 39<2**70 and pow(5,(p-1)//2,p)==p-1
    d = 2**18
    N = (p-1)//d
    size = (N-1)//d
    bound = 8*F(isqrt(N)+1,size)+F(13*N,p)
    assert N<p/2**17 and size>H5 and bound<F(1,100)
    print("historical arbitrary-subset counterexample",p,N,size,"RHS < 1/100")

    assert 5*H5>2000**3 and H5>5*800**3
    assert F(293,100)**3 > 25
    assert F(293,100)/F(99,100)+F(1,2*10**6) < 3
    assert H5**2>10**18
    assert F(13,9)**2*27<64 and 27*80<13**3 and 104<121
    assert 4*log_bounds(3)[1]*log_bounds(5)[1]<F(177,25)
    assert log_bounds(3)[0]*log_bounds(5)[0]>F(7,4)
    radius=F(1541,1000)
    assert radius>roots(F(59,25),2)[1]+F(3,2*57500)
    assert (radius**3+F(9,4*57500)*radius**2)/F(7,4)<D

    pi_lower = F(314159,10**5)
    for base,cap in ((3,A3),(5,A5)):
        h=10**6
        coef=(3/pi_lower**2+(log_bounds(h)[1]+F(3,2))/h+F(1,2*h*h))*log_bounds(base)[1]+F(base,(base-1)**2*h)
        assert coef<cap
    assert F(1,420)/log_bounds(Z)[0]+F(2,Z)<EPS

    # Toy weighted prefixes test ties, the empty list, and early exhaustion.
    for entries,quota,chosen in (([],4,[]), ([(3,2),(4,1)],4,[(3,2),(4,1)]),
          ([(2,2),(3,3),(3,4),(4,1)],4,[(2,2),(3,3)])):
        keep=[]
        mass=0
        for item in entries:
            keep.append(item)
            mass+=item[1]
            if mass>=quota:
                break
        assert keep==chosen

    # The complete norm-pair transform modulo 2^e at v2(h)=1,2,3,4.
    # A direct coordinate histogram is independent of the odd-part proof.
    for e in (7,8):
        q=2**e
        kernel=[0]*q
        for x in range(q):
            for y in range(q):
                kernel[(x*x+y*y)%q]+=1
        for v in range(1,5):
            for u in (1,3):
                h=2**v*u
                k=F(sum(kernel[i]*kernel[(i+h)%q] for i in range(q)),q**3)
                assert k==2-F(3,2**v)
    for v,n in enumerate((396850262993,731004434554,870727470986,936480372935),1):
        exact=(1-F(3,2**(v+1)))**2
        assert F(n-1,10**12)**3 < exact < F(n,10**12)**3
    print("joint packing constant, both single-order constants, theta CDF, selector controls, and dyadic pair values verified")


def integral(mesh, start, stop):
    L=log_bounds(Z)[0]
    def curve(t):
        p=max(F(Z),(t+(1-EPS)*Z)/(1+EPS))
        x=max(F(H3),roots(t/A3,2)[0])
        y=max(F(H5),roots(t/A5,2)[0])
        n=max(F(H3),roots((t/D)**2,3)[0])
        q=8/roots(x*y*n,2)[0]
        assert q < F(1,35801) and a*log_bounds(1/q)[0]+b>3*a
        return C*q*(a*log_bounds(1/q)[1]+b)/((p-1)*log_bounds(p)[0])
    left=F(start)
    body=left*curve(F(0))
    while left < stop:
        right=min(left*mesh,stop)
        body+=(right-left)*curve(left)
        left=right
    assert (1+2*EPS)*(F(stop,1+EPS)-1)>stop
    assert 8**12*(A3*A5)**3*D**4<16**12
    tail=(1+2*EPS)*16*C*F(6,5)*(F(5,6)*a*log_bounds(stop)[1]+b+a)/(L*roots(F(stop)**5,6)[0])
    def power(q,s):
        v=a*log_bounds(1/q)[1]+b
        assert q<F(1,35801) and v>a
        return F(Z,Z-1)*C*q/L*((1+EPS)*(v+a)/s+2*EPS*v)
    q_at_z=22/(roots(H5,2)[0]*roots(H3,4)[0]*roots(Z,2)[0])
    parts=[SCALE*BETA*x for x in (body,tail,power(q_at_z,F(1,2)),power(F(13,Z),1))]
    return parts,ceil(sum(parts))


def bridge():
    # Pin the s=67 retune into the inherited analytic scalar source.
    # Keep the non-high source formula and record its entries before rounding.
    p=SRC/"2233/gates_68_69_67_corrected.py"
    src,mark,_=p.read_text().partition("\nassert gate(68")
    assert mark and src.count("K += A0*H**2")==1 and src.count("    return payment")==1
    src=src.replace("K += A0*H**2","K += A0*H**2+F(17,10)*10**14")
    src=src.replace("    return payment","    return costs, (C,K,slack,cs,t,V,f,EH)")
    env={}
    exec(compile(src,str(p),"exec"),env)
    costs,(C0,sel,slack,cs,t,V,f,EH)=env["gate"](67,Z,57500,52200)
    other=[10**18*costs[i] for i in (0,2,3,4,5,6)]
    assert list(map(ceil,other))==[388487,1,9861293,5864491,222904059,1]
    assert ceil(sum(other))==239018328 and sum(map(ceil,other))==239018332
    assert cs==F(5237186,10**6) and f*V*10**18<SCALE
    assert slack>F(8735*10**11) and ceil(10**18*f*V*EH)==93402
    assert C0<F(2**67)*LOW2
    assert 44<log_bounds(Z)[0]<log_bounds(Z)[1]<52
    assert log_bounds(5)[1]<F(17,10) and t>F(1,2**12)
    # Very loose independent AP endpoint margin, enough to certify 2^-220.
    log_m0_upper=2**20
    assert 35801*11+6<log_m0_upper and log_bounds(35801)[1]<11
    ap=39*log_bounds(10)[1]+4*(log_m0_upper+UP2)+24*UP2-C0/8192
    assert ap<-220*UP2
    print("other ceilings",list(map(ceil,other)),"sum-before-ceiling",ceil(sum(other)))
    print("scale cstar",cs,"log modulus slack exceeds 873500000000000; AP error < 2^-220")

    invoice=SRC/"2233/tower_phase_67.py"
    code=invoice.read_text().replace('Path("gates_68_69_67_corrected.py")',
                                    f"Path({str(p)!r})")
    code=code.replace("T = 10**14","old_deep = BH\nT = 10**14")
    ns={}
    exec(compile(code,str(invoice),"exec"),ns)
    assert ns["K"]==sel and ns["scale"]<SCALE
    assert ceil(ns["scale"]*(ns["BH"]-ns["old_deep"]))==529544394
    ordinary=529544394+10177+174773
    e=F(3,4)*93402
    base=ceil(THETA*(roots(ordinary,2)[1]+roots(e,2)[1])**2)
    prefix=ceil((F(5,4)-F(396850262993,10**12))*e)
    assert (ordinary,base,prefix)==(529729344,354472232,59765)
    u44=ceil(F(2,5)*ordinary+F(3,5)*(184950+23533348+23051726+18))
    tower=ceil(BETA*(ordinary+u44)/32)
    assert (u44,tower)==(239953763,14334659)

    primitive=sum((87161,9074803,7613270,6407992,1,40895,4805939,72311185,39745037))
    limiting=ceil(F(1011241206,10**9)*primitive+20543+tower+1)
    x=4*limiting*prefix
    physical=limiting+prefix+isqrt(x)+(isqrt(x)**2!=x)
    assert (primitive,limiting,physical)==(140086283,156016225,162183137)
    total=sum((239018328,base,3553510,250991,1,physical))
    assert total==759478199 and 773686264-total==14208065
    head=224201585006408
    assert head+total+2==224202344484609
    print("physical ledger",primitive,limiting,physical,total,head+total+2)

    for j in range(-6,7):
        x=2**512+F(1,2)+F(j,2**256)
        n=2*x//1-x//1
        assert abs(F(n)-x)<=F(1,2) and x/n<f
        for q in (17,216,379):
            count=[(2*x//1-r)//q-(x//1-r)//q for r in range(q)]
            assert sum(count)==n and all(abs(F(k)-F(n,q))<1 for k in count)
    print("independent rational real endpoints straddling half-integer checked")


if __name__=="__main__":
    exact_math_controls()
    raw,charge=integral(F(5,4),F(Z,2**18),Z*2**10)
    assert charge==39745037
    print("conservative quadrature parts, upward cents", [ceil(100*v) for v in raw],"combined ticks",charge)
    _,fine=integral(F(17,16),F(Z,2**20),Z*2**12)
    assert fine<38372620
    print("separate finer quadrature upper ticks",fine)
    bridge()
