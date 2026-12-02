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
Z = 18*2**57
H3, H5 = 35000**2, 1000**2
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
    assert 5**26 <= Z < 5**27 and 17**14 <= Z < 17**15
    assert min(4*5**26,16*17**14)>H3 and 16*17**14>H5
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
    c = F(99,100)*F(693147,10**6)*2**63
    assert c > 2000 and Z >= 3**31 and 2**(63-13) > 4*60011+400
    a,b=F(91,100)*c,F(621,1000)*c
    assert F(1098613,10**6)*(a+4)+F(1386295,10**6)<c
    assert F(1609438,10**6)*(b+4)+F(1386295,10**6)<c
    assert b/a < F(137,200) and (a-3)/b>F(35,24)
    assert F(137,200)*F(13,5)-F(5,13)<F(7,5)
    assert F(1,420*40)+F(1,2**57) < F(1,10**4)
    assert F(10001,10000)+F(51,50)*(F(1,2**28)+F(76,2**38)) < F(1001,1000)
    assert F(891,1850)*(F(17,10)-40)+F(89,375)*40 < 0
    floor = lambda x: x.numerator//x.denominator
    for x in (F(1000),F(1000)+F(1,3),F(1000)+F(1,2),F(1000)+F(2,3)):
        assert abs(floor(2*x)-floor(x)-x) <= F(1,2)
        assert all(abs(floor(2*x-h)-floor(x-h)-x) < 1 for h in (0,3,123,172))
    print("retained (5,17)",26,14,"dyadic ratio",new/old,"combined",ratio,
          "extra transient",trans,"weighted AP factor",680,"2 AP bits",apbits)

def payments(F, root, ln, Z,c,u,Gs,WI,Dtest,f,V,high,old_paid):
    marked = []
    for p in (5,17):
        j=1
        while p**j<=Z:j+=1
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
    a = a.replace("44 < L < U < 52 and Z > 2**64","38 < L < U < 52 and Z >= 2**55")
    a = a.replace("4*60001+400","4*60011+400")
    a = a.replace("BH=F(2880,10**18)","BH=TEST_BH")
    a = a.replace("    payment =","    costs[1],costs[5]=payments(F,root,ln,Z,c,u,Gs,WI,Dtest,f,V,high,costs[5])\n    payment =")
    b = get("independent_s66_gate.py","6c57305fe707e543cea1889a93330dbd6b223502f02667ed2fb213239bfa81a7")
    b = b.replace("44<L<U<52 and Z>2**64","38<L<U<52 and Z>=2**55")
    b = b.replace("4*60001+400","4*60011+400")
    b = b.replace("    ticks=","    ledger[1],ledger[5]=payments(Q,sqrtq,logq,Z,c,uc,G,WI,test,f,V,high,ledger[5])\n    ticks=")
    a=a.replace("F(9,10)*c,F(3,5)*c", "F(91,100)*c,F(621,1000)*c")
    a=a.replace("root(F(3,2)*(d3+d5))","root(sum(F(n,G)*min(F(140,27)/b+F(20,3)/a**2,F(3,2)*(F(100,27)*H3[i]/a+F(40,9)/a**2+F(5,2)*sum(H5[e][i]/3**e for e in range(4))/b)) for i,n in enumerate(row)))")
    a=a.replace("root(F(3,4)*PhiI)+root(F(3,2)*WI)/(F(9,10)*c)","root(min(F(3,4)*PhiI,F(7,5)*WI/(F(621,1000)*c)))+root(F(3,2)*WI)/(F(91,100)*c)")
    b=b.replace("Q(9,10)*c,Q(3,5)*c", "Q(91,100)*c,Q(621,1000)*c")
    b=b.replace("sqrtq(Q(3,2)*(D3+D5))","sqrtq(sum(Q(n,DEN)*min(Q(140,27)/L5+Q(20,3)/L3**2,Q(3,2)*(Q(100,27)*e3[i]/L3+Q(40,9)/L3**2+Q(5,2)*sum(e5[e][i]/3**e for e in range(4))/L5)) for i,n in enumerate(z)))")
    b=b.replace("sqrtq(Q(3,4)*PhiI)+sqrtq(Q(3,2)*WI)/(Q(9,10)*c)","sqrtq(min(Q(3,4)*PhiI,Q(7,5)*WI/(Q(621,1000)*c)))+sqrtq(Q(3,2)*WI)/(Q(91,100)*c)")
    a=a.replace("min(H3,H5)>=10**6 and max(H3,H5)>=10**9","min(H3,H5)>=10**6")
    b=b.replace("max(H3,H5)>=10**9 and min(H3,H5)>=10**6","min(H3,H5)>=10**6")
    ns, nt = {"payments":payments}, {"__name__":"audit","payments":payments}
    exec(compile(a,"max-slope gate","exec"),ns)
    exec(compile(b,"adjacent-pool gate","exec"),nt)
    checks={57:224250412942824,59:224218457811241,61:224207586914184,62:224205204424172,66:224202101665407,77:224201592732759}
    for s in range(57,78):
        Z = 2**(s-2)
        j3,j5=isqrt(isqrt(Z)),isqrt(isqrt(9*Z//100))
        H3,H5=j3*j3,j5*j5
        lo,hi=0,10**30
        while lo+1<hi:
            mid=(lo+hi)//2
            if mid**9*Z**7>=10**270:hi=mid
            else:lo=mid
        f=(F(21,10)*F(hi,10**30)+F(11,Z))*10**24
        bh=F(-(-f.numerator//f.denominator),10**24)
        ns["TEST_BH"]=bh
        with contextlib.redirect_stdout(io.StringIO()) as sink:
            value=ns["gate"](s,Z,j3,j5)
        with contextlib.redirect_stdout(io.StringIO()):
            other=nt["run"](s,Z,H3,H5,BH=bh,assert_default=False)
        assert value==other["payment"]
        if s in checks: assert other["cap"]==checks[s], (s,other["cap"],checks[s])
        print(s,Z,H3,H5,bh,value,other["cap"],flush=True)
if __name__ == "__main__":
    gates()
