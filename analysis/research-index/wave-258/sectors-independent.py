"""Independent #2173 local-clock and #2176 signed-size tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from hashlib import sha256
from runpy import run_path

HERE = Path(__file__).resolve().parent


def kernel(m):
    counts = [0]*m
    squares=Counter(x*x % m for x in range(m))
    for u,t in squares.items():
        for v,s in squares.items():
            counts[(u+v)%m]+=t*s
    return [F(sum(v*counts[(h+i)%m] for i,v in enumerate(counts)),m**3)
            for h in range(m)]


def independent_clocks():
    two, three=kernel(8),kernel(3)
    assert [two[h] for h in range(0,8,2)]==[F(7,4),F(1,2),F(5,4),F(1,2)]
    assert three==[F(11,9),F(8,9),F(8,9)]
    assert max(kernel(64)[::2])<2
    assert max(kernel(81))<F(4,3)

    def power_lifts(a, parity, q):
        first=pow(a,parity,q)
        state=first
        out=[]
        while not out or first!=state:
            out.append(state)
            state=(a*a*state)%q
        return out

    for j in (3,4,5,6,7):
        q=2**j
        high=kernel(q)
        for a,s in product((3,5),(0,1)):
            lifts=power_lifts(a,s,q)
            assert sorted(lifts)==list(range(pow(a,s,8),q,8))
        assert [sum(high[h::8],F(0))/2**(j-3) for h in range(8)]==two
    for e in (1,2,3,4,5):
        q=3**e
        high=kernel(q)
        for s in (0,1):
            assert sorted(power_lifts(5,s,q))==list(range(pow(5,s,3),q,3))
        assert [sum(high[h::3],F(0))/3**(e-1) for h in range(3)]==three

    def legendre_free(r,a):
        if a==3:
            return r%12 in (1,11)
        return r%5 in (1,4)

    def weight(r):
        active2=(r%4==3)
        active3=(r%3==2)
        slot_masks=[]
        for a in (3,5,3,5):
            free=active2 and legendre_free(r,a)
            slot_masks.append((3,) if free else (1,2))
        best=F(0)
        for masks in product(*slot_masks):
            seen=F(0)
            for i,j,k,l in product(*(tuple(s for s in (0,1) if (m>>s)&1) for m in masks)):
                h=(3**i+5**j-3**k-5**l)%8
                seen+=(two[h] if active2 else 2)*(three[(5**j-5**l)%3] if active3 else F(4,3))
            best=max(best,seen/prod(m.bit_count() for m in masks))
        return 3*best/8

    weights={r:weight(r) for r in range(60) if gcd(r,60)==1}
    avg=sum(weights.values())/16
    assert avg==F(2449,3072) and weights[11]==weights[59]==F(155,384)
    # Direct high-kernel average with one nontrivial genuine collision fibre.
    p=11
    first=[pow(3,j,p) for j in range(5)]
    second=[pow(5,j,p) for j in range(5)]
    collision=sum(v*v for v in Counter((x+y)%p for x in first for y in second).values())
    weights_actual=[]
    for u,v in product(range(10),range(30)):
        weights_actual.append(((pow(3,u,p)+pow(5,v,p))%p,
                               (pow(3,u,8)+pow(5,v,8))%8,
                               pow(5,v,9)))  # eventual modulo both 3 and 9
    h8,h9=kernel(8),kernel(9)
    weighted=sum(h8[(j-l)%8]*h9[(k-m)%9]
                 for i,j,k in weights_actual for o,l,m in weights_actual if i==o)
    assert weighted/F(len(weights_actual)**2)==F(collision,625)*F(8,3)*weights[p]
    # Several lengths, including the source control, for a prime-power transient.
    for f,L in product((1,2,3,4),range(5,26)):
        q=88*3**f
        period=1
        while pow(3,period,88)!=1:
            period+=1
        cnt=Counter(pow(3,j,q) for j in range(L))
        cycle=set(pow(3,j,q) for j in range(f,f+period))
        assert len(cycle)==period
        assert all(pow(3,j,q) not in cycle for j in range(f))
        actual=sum((F(cnt[v],L)-F(int(v in cycle),period))**2 for v in cnt.keys()|cycle)
        r=(L-f)%period
        assert actual==(f+F(f*f,period)+r*(1-F(r,period)))/L**2
    # The old short-orbit/asymmetric addition is limited by the exact parent ledger.
    parent=run_path(str(HERE/"sources/2167/verify.py"))
    assert parent["short"]+parent["asymmetric"]<F(519,10**21)
    shell=run_path(str(HERE/"sources/2173/verify_shell.py"))
    middle=run_path(str(HERE/"sources/2173/verify_middle.py"))
    depth=parent["D"]
    assert depth<F(7584,10**23)
    assert shell["shell"]<F(4091,10**19) and middle["increment"]<F(4652,10**20)
    eps=F(1,2**300)
    combined=shell["periodic"]+middle["increment"]
    assert combined+2*F(22,10**9)*eps+eps**2<(1-eps)*F(465,10**18)
    print("Clock weights by class:",",".join(f"{r}={w}" for r,w in weights.items()))
    print("Direct p=11 collision, 84 prefix transients, and inherited depth/short payments passed")
    print("Upper shell and added middle (display):",float(shell["shell"]),float(middle["increment"]))


def signed_size():
    # The independently verified factor certificate is a pinned input.
    pin=HERE/"dependencies/2149-verify.py"
    assert sha256(pin.read_bytes()).hexdigest()==(
        "d75fe82bc876ea9228c1e4c1de5696f445893e148965e9a2052b866005c58630")
    p,q,s,P=37,41,67362697,114399845016951322909879911366867541743002035181
    S=p*q*s
    D=S*P
    n=25000**2*(3**540+5**270+7986363-3**113-5**200)//9
    r=3*1627*D
    assert 9*n==25000**2*(3**540+5**270+7986363-3**113-5**200)
    assert 9*r==25000**2*(3**113-7986363)+8*5**70+1
    assert gcd(n,r)==1 and n%128==64 and n//49%7==2 and r%56==17
    H=4*n+2*r
    assert S*P**3*D**2>H and P>S**2 and P**9>H*S**14

    def powers(p,cap):
        values=[]
        while p**(len(values)+1)<=cap:
            values.append(p**(len(values)+1))
        return values

    def admissible(k):
        return k%8==1 and (3*k)%7 in (1,2,4)

    def account(a,b,k,stats):
        assert a*b==r*k and gcd(a,b)==1
        if (a-b)%112==0:
            stats[2]+=1
            v=4*n*k-(a-b)**2
            if v>=0:
                stats[3]+=1
                assert v%4==0 and isqrt(v)**2!=v

    same=[0]*4
    for f,h in product((1,2),(1,3,1627,4881)):
        d=h*D
        kcap=H//d**2
        small=(p,q,s)
        cap=[kcap//(D//prime*P**(f-1)) for prime in small]
        for a,b,c in product(*(powers(prime,v) for prime,v in zip(small,cap))):
            k=a*b*c*P**f
            if k>kcap:
                continue
            same[0]+=1
            if admissible(k):
                same[1]+=1
                account(d*k,r//d,k,same)
    assert same==[31155,7887,1303,1303]
    mixed=[0]*4
    for f in range(1,7):
        for a,b,c in product(range(1,2*f+1),repeat=3):
            blocks=(p**(a+1),q**(b+1),s**(c+1))
            k=prod(blocks)//S * P**f
            mixed[0]+=1
            if not admissible(k):
                continue
            mixed[1]+=1
            for mask,aux in product(range(7),(1,3,1627,4881)):
                x=aux*P**(f+1)*prod(blocks[i] for i in range(3) if mask>>i&1)
                account(x,r*k//x,k,mixed)
    assert mixed==[3528,882,4118,619]
    print("Exact signed-size ledgers:",same,mixed,"squares 0")


if __name__=="__main__":
    independent_clocks()
    signed_size()
