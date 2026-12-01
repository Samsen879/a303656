import contextlib
import io
import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import isqrt, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
Z = 35*2**58
H3, H5 = 53000**2, 1000**2
GAMMA = F(119, 135)*F(541273, 585225)
SIGMA2 = F(1109, 520200)
TARGET = 695459221
EXACT_BQ = F(4933664544,10**24)

def get(name, digest):
    raw = (HERE/"sources"/name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return raw.decode()

def local(q):
    sq = Counter(i*i % q for i in range(q))
    out = Counter()
    for i, j in product(sq, repeat=2):
        out[(i+j) % q] += sq[i]*sq[j]
    return [F(out[x], q) for x in range(q)]

def order(x, q):
    u, k = x % q, 1
    while u != 1:
        u = u*x % q
        k += 1
    return k

def eventual_depth(x,q):
    seen = {}
    a = 1 % q
    while a not in seen:
        seen[a] = len(seen)
        a = a*x % q
    return seen[a], len(seen)-seen[a]

def controls():
    n8, n64, n128, n256 = map(local, (8,64,128,256))
    assert n8 == [1,2,2,0,1,2,0,0]
    assert all(n128[t] == n256[t] for t in range(256) if t < 128 and t % 64)
    assert any(n256[t] != n128[t % 128] for t in range(256) if t % 64 == 0)
    assert all((n256[r]+n256[r+64]+n256[r+128]+n256[r+192])/4 == n64[r]
               for r in range(64))
    assert order(81,64) == 4 and order(pow(9,8),256) == 4
    assert order(9,64) == order(pow(5,18),64) == 8
    assert order(3,17) == order(5,17) == 16
    assert [pow(x,16,17**2) for x in (3,5)] == [171,205]
    assert eventual_depth(3,27*64*5*17) == (3,16)
    assert eventual_depth(5,27*64*5*17) == (1,144)
    assert (pow(9,8)-1) % 128 == 64
    table, pair = [], {}
    m, em = F(0), F(0)
    for c,d in product(range(2),range(18)):
        shifts = [(pow(3,c+2*u,64)+pow(5,d+18*v,64),
                   pow(3,c+2*u,5),
                   (pow(3,c+2*u,17)+pow(5,d+18*v,17))%17)
                  for u,v in product(range(8),repeat=2)]
        mark = {pow(3,c,5),(-pow(3,c,5))%5}
        for r,x in product(range(64),range(5)):
            old = n8[(r-3**c-5**d)%8]
            if not old:
                continue
            hist = [F(0)]*17
            for s,z,y in shifts:
                hist[y] += n64[(r-s)%64]*(1+(x==z))
            den = sum(hist)
            assert den == 64*old*(1+F(x in mark,2))
            assert all(a.denominator == 1 for a in hist)
            table.append(",".join(str(a.numerator) for a in hist))
            tau = [a/den for a in hist]
            m = max(m,max(tau))
            em = max(em,sum(y*y for y in tau))
            b = [1-F(4,5)*y for y in tau]
            assert min(z*(1+y) for z,y in zip(b,tau)) >= 1 and sum(b)/17 == F(81,85)
            assert sum((z-F(81,85))**2 for z in b)/17 <= SIGMA2
            if (c,d,x) == (1,1,2) and r in (0,8):
                pair[r] = tau[1]
    assert (len(table),m,em,pair) == (7200,F(1,4),F(133,1152),{0:F(1,12),8:F(0)})
    assert all(any(t%27==0 and t%5==2 and t%17==1 and t%64==r
                   for t in range(0,27*5*17*64,27))
               for r in (0,8))
    print("local",len(table),m,em,sha256("\n".join(table).encode()).hexdigest(),pair)
    assert F(16,25)*(em/17-F(1,17**2)) == SIGMA2
    loss = F(8,85)-F(16,25)*em/17
    assert loss == F(2747,30600)
    assert 1-loss*F(16,17)**2/F(18,17) == F(541273,585225)
    assert F(2,5)*F(4,9)+F(3,5) == F(7,9)
    print("mean, variance, losses and gamma",F(81,85),SIGMA2,loss,GAMMA)

    for p,e in ((5,2),(17,1)):
        q = p**e
        low = local(q)
        nxt = local(q*p)
        def pair(av,h,mark=False):
            w = len(av)
            return sum(av[n]*av[(n-h)%w]*(F(4,9) if mark and n%p==0 else 1)
                       for n in range(w))/w
        assert min(low) == F(p-1,p)
        assert max(pair(low,h) for h in range(q)) <= F(p+1,p)
        # These signed omitted-layer increments are negative at the first
        # omitted event, even after a nonconstant but mod-p-measurable weight.
        assert pair(nxt,q)-pair(low,q) == -F(1,p**(e+2))
        assert pair(nxt,q,True)-pair(low,q,True) == -F(4,9*p**(e+2))
        assert pair(nxt,q*p)-pair(low,q*p) == F(p-1,p**(e+2))
        assert pair(nxt,q+1)-pair(low,q+1) == 0
        print("signed split kernel",p,e,pair(nxt,q)-pair(low,q),
              pair(nxt,q*p)-pair(low,q*p))
    assert 5**27 <= Z < 5**28 and 17**15 <= Z < 17**16
    assert min(4*5**27,16*17**15)>H3 and 16*17**15>H5
    assert lcm(2**6,5,17)//8 == 680
    m0 = 216*prod(p for p in range(7,35802,4)
                   if all(p%d for d in range(2,isqrt(p)+1)))
    apbits = (2*680*m0).bit_length()
    assert apbits < 2**20
    # Actual phase coordinates: keep two odd clocks fixed, let the 3-axis
    # fill its entire dyadic lift, and keep the 5-axis at one specified lift.
    c0,d0 = 1,1
    for u,v in product(range(8),repeat=2):
        us = [j for j in range(32*45) if j%8==u and j%45==5]
        vs = next(j for j in range(8*45) if j%8==v and j%45==11)
        assert len(us)==4
        a = pow(5,d0+18*vs,256)
        assert all((pow(3,c0+2*j,5),pow(3,c0+2*j,17)) ==
                   (pow(3,c0+2*u,5),pow(3,c0+2*u,17)) for j in us)
        assert pow(5,d0+18*vs,17)==pow(5,d0+18*v,17)
        lifts = [(a+pow(3,c0+2*j,256))%256 for j in us]
        core = (pow(5,d0+18*v,64)+pow(3,c0+2*u,64))%64
        assert len(set(lifts))==4 and {s%64 for s in lifts}=={core}
        assert all(sum(n256[(r-s)%256] for s in lifts)/4==n64[(r-core)%64]
                   for r in (0,1,8,64,127,255))
    old = sum((0 if j==1 else 1 if j==0 else 4)*F(1,2**j) for j in range(4))
    new = sum((0 if j==1 else 1 if j==0 else 4)*F(1,2**j) for j in range(7))
    assert (old,new) == (F(5,2),F(47,16))
    ratio = new/old/17*F(6,5)
    trans = new/old/17/5
    assert (ratio,trans) == (F(141,1700),F(47,3400))
    assert 8*F(101,100)*ratio < F(27,40)
    assert F(1200,1199)**6 < F(101,100)
    def h(x):
        return max(min(x/4,F(171573,10**6)),1-1/x)
    assert F(171573,10**6)>F(1,8)
    assert all(h(8*x)<=8*h(x) for x in (F(j,97) for j in range(1,200)))
    c = F(99,100)*F(693147,10**6)*2**65
    assert c > 2000 and Z >= 3**31 and 2**(65-13) > 4*60011+400
    assert F(1,420*40)+F(1,2**57) < F(1,10**4)
    assert F(10001,10000)+F(51,50)*(F(1,2**28)+F(76,2**38)) < F(1001,1000)
    assert F(891,1850)*(F(17,10)-40)+F(89,375)*40 < 0
    floor = lambda x: x.numerator//x.denominator
    for x in (F(1000),F(1000)+F(1,3),F(1000)+F(1,2),F(1000)+F(2,3)):
        assert abs(floor(2*x)-floor(x)-x) <= F(1,2)
        assert all(abs(floor(2*x-h)-floor(x-h)-x) < 1 for h in (0,3,123,172))
    print("retained (5,17)",27,15,"dyadic ratio",new/old,"combined",ratio,
          "extra transient",trans,"weighted AP factor",680,"2 AP bits",apbits)

def payments(F, root, ln, Z,c,u,Gs,WI,Dtest,f,V,high,old_paid):
    marked = []
    for p,j in ((5,28),(17,16)):
        b = F(p,(p-1)*Z)
        assert p**(j-1)<=Z<p**j
        # Frozen cofactor envelope evaluated at the marked inverse order.
        Bp = b*b*F(15,37)*(F(297,250)*ln(1/b)[1]+F(86,125))
        M = F(3,8)+(j*j+F(j,2) if p==5 else 0)
        Ep = F(50,9)*Gs/Z*(1/c+M/c**2)
        marked.append((root(Bp)+root(Ep))**2+26*(1+2*u)/(Z*c))
    original5 = ((13+root(F(27,10)))/15*old_paid+
                 2*f*root(F(2,75))*root(Dtest)*root(F(2,5)*WI)/(F(3,5)*c))
    raw = f*V*(GAMMA*high+(1-GAMMA)*sum(marked))
    signed = (F(81,85)*original5+root(SIGMA2*F(7,9)*F(27,40))*old_paid+
              2*f*root(SIGMA2*F(7,9)*Dtest)*root(F(47,1700)*WI)/(F(3,5)*c))
    return raw,signed

def gates():
    a = get("root_s66_window_replay.py","f9b484cc86007f5f7274e666ea140799613d942a228035e0e8a9a06805234533")
    a = a.split("assert gate(66")[0]
    a = a.replace("44 < L < U < 52 and Z > 2**64","40 < L < U < 52 and Z > 2**57 and Z>=3**31")
    a = a.replace("4*60001+400","4*60011+400")
    a = a.replace("BH=F(2880,10**18)","BH=TEST_BH")
    a = a.replace("    payment =","    costs[1],costs[5]=payments(F,root,ln,Z,c,u,Gs,WI,Dtest,f,V,high,costs[5])\n    payment =")
    b = get("independent_s66_gate.py","6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7")
    b = b.replace("44<L<U<52 and Z>2**64","40<L<U<52 and Z>2**57 and Z>=3**31")
    b = b.replace("4*60001+400","4*60011+400")
    b = b.replace("    ticks=","    ledger[1],ledger[5]=payments(Q,sqrtq,logq,Z,c,uc,G,WI,test,f,V,high,ledger[5])\n    ticks=")
    ns, nt = {"payments":payments}, {"__name__":"audit","payments":payments}
    exec(compile(a,"max-slope gate","exec"),ns)
    exec(compile(b,"adjacent-pool gate","exec"),nt)
    for bh, expected in ((F(1886,10**18),695458703),(F(1887,10**18),695580716),(EXACT_BQ,None)):
        ns["TEST_BH"] = bh
        with contextlib.redirect_stdout(io.StringIO()) as sink:
            value = ns["gate"](65,Z,53000,1000)
        print("max-slope",str(bh),sink.getvalue().strip())
        with contextlib.redirect_stdout(io.StringIO()):
            other = nt["run"](65,Z,H3,H5,BH=bh,assert_default=False)
        assert value == other["payment"]
        print("adjacent pooling",other["ticks"],other["payment"],other["cap"])
        if expected is not None:
            assert expected == value
        else:
            assert value>TARGET
    assert TARGET-695458703==518
    assert ns["BASE"]+TARGET+2==224202280465631

def coarse():
    text = get("verify_s66_quantile_tail.py","16b15142da668947504c5108e5d804ad995aeecdc1768692b1aea5cfc075795b")
    assert "H3,H5=59000**2,1000**2" in text and "cap=F(2880,10**18)" in text
    text = text.replace("Z=37*2**59","Z=35*2**58")
    text = text.replace("H3,H5=59000**2,1000**2","H3,H5=53000**2,1000**2")
    text = text.replace("cap=F(2880,10**18)","cap=F(4940,10**18)")
    text = text.replace("    print('display_only',float(total),'elapsed_seconds',monotonic()-started)\n","")
    text = text.replace("    print('PASS: full mixed tail <2880/10^18')","    print('PASS: coarse full mixed tail <4940/10^18')")
    ns = {"__name__":"audit"}
    exec(compile(text,"s65 baseline mixed tail","exec"),ns)
    ns["main"](256)
    alt = get("root_s66_tail_certificate.py","432d435bf03d914c4c8a7346925f9a0719e7f5fbf9ee7df4b7d931c7321e9df3")
    alt = alt.replace("Z = 37*2**59","Z = 35*2**58").replace("59000**2","53000**2")
    alt = alt.replace("t = F(5, 37)","t = F(3, 35)").replace("64*L2","63*L2")
    alt = alt.replace("44 and Z > 2**64","40 and Z > 2**57")
    alt = alt.replace("24, 112, 512","24, 112, 1024")
    alt = alt.replace("F(2880, 10**18)","F(4933664544,10**24)")
    alt = alt.replace("<2880/10^18","<4933664544/10^24")
    alt = alt.replace("    print('elapsed_seconds:', monotonic()-started)","")
    box = {"__name__":"audit"}
    exec(compile(alt,"s65 second baseline mixed tail","exec"),box)
    box["run"]()

if __name__ == "__main__":
    controls()
    if "--local" not in sys.argv:
        gates()
    if "--coarse" in sys.argv:
        coarse()
