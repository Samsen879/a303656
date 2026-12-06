#!/usr/bin/env python3
"""Independent one-seed arithmetic for #2060 and one Wave 292 s=77 row."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from contextlib import redirect_stdout
from argparse import ArgumentParser
from io import StringIO
import json
args=ArgumentParser(description=__doc__)
args.add_argument('root',nargs='?',type=Path,default=Path.cwd())
args.add_argument('--scores',type=Path,help='Optional public #2060 sources/2057/slice-totals.json')
opts=args.parse_args()
ROOT=opts.root.resolve()
WAVES = ROOT/"a303656-codex-audit/updates"
G, RGRID = 10**7, 10**6
PS = (43,127,883,211,631,271,379)
SEED = (7,19,31,11,71)
N = 566731091
OLD_HEAD, NEW_HEAD = 224201585006408, 224201493278458
SCALE = 10**18
BUDGET = 99_454_298
C, D, E = [F(x,10**24) for x in (271772074279126736580,
           759407019371064967,291803558458345998)]
A = 1/(1-E)
BETA = (C-D)*A
K7 = F(5599846886281208898725427468173385767431556053,
       5417061162504744415522843213079608981933593750)


def pinned(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest()==digest, path
    return data.decode()


def label(c,d,i,j,p):
    return (pow(3,c+2*i,p)+pow(5,d+18*j,p))%p


def order(b,p):
    return next(i for i in range(1,p) if pow(b,i,p)==1)


def seed_control():
    common = prod(p-1 for p in SEED)
    assert (N%216,common,prod(SEED),216*prod(SEED))==(11,2268000,3220063,695533608)

    def survival(c,d,primes):
        return [sum(all(label(c,d,i,j,p)!=N%p for p in primes) for j in range(5))
                for i in range(315)]

    def eligibility(c,d):
        r=N%216
        return ((r-pow(3,c,8)-pow(5,d,8))%8 in (0,1,2,4,5)
                and ((r-pow(5,d,3))%3 or (r-pow(5,d,27))%27 in (9,18)))

    scores = {ph:sum(survival(*ph,SEED)) for ph in product(range(2),range(18))
              if eligibility(*ph)}
    # Dict insertion order is the original first-max tie rule.
    c,d = max(scores,key=scores.get)
    assert (c,d,scores[c,d])==(0,5,1341)
    assert all(label(c,d,i,0,7)!=N%7 for i in range(315))
    W = survival(c,d,SEED[1:])
    k = sum(W)
    assert k==1341
    assert (N-pow(3,c,8)-pow(5,d,8))%8==5
    norm8 = [sum((i*i+j*j)%8==r for i,j in product(range(8),repeat=2))//8
             for r in range(8)]
    assert norm8[5]==2

    def hits(p):
        a,b = order(9,p),order(pow(5,18,p),p)
        assert 315%a==0 and gcd(b,5)==1
        hit = Counter()
        for i,w in enumerate(W):
            for j in range(b):
                hit[label(c,d,i,j,p)] += w
        assert sum(hit.values())==k*b
        return hit,k*b

    peaks,energies = {},{}
    for p in PS:
        a,b = order(9,p),order(pow(5,18,p),p)
        if p in (43,127,271):
            h,n = hits(p)
            peak = F(max(h.values()),n)
            energy = F(sum(v*v for v in h.values()),n*n)
        else:
            stock = Counter(label(c,d,i,j,p) for i,j in product(range(a),range(b)))
            rho = F(k*a*b,1575)
            qty,squared = rho,F(0)
            for cap in sorted(stock.values(),reverse=True):
                used=min(cap,qty)
                squared+=used**2
                qty-=used
                if not qty:
                    break
            assert qty==0
            peak=F(max(stock.values()),rho)
            energy=squared/rho**2
        peaks[p]=floor(G*peak)
        energies[p]=ceil(G*energy)

    # Positive subset expansion, without the source's sorted-mask contraction.
    var_sum=0
    for mask in range(1,2**len(PS)):
        included=[p for i,p in enumerate(PS) if mask>>i&1]
        var_sum+=ceil(F(G,prod(p-2 for p in included)))*min(energies[p] for p in included)
    Bprod=prod(F(p*(p-2),(p-1)**2) for p in PS)
    upper_norm=ceil(G*prod(F(p,p-1) for p in PS))
    ell_raw=upper_norm*(G-sum(peaks.values()))
    assert 0<ell_raw<G**2
    v_raw=var_sum-var_sum*(G-ceil(G*Bprod))//G-floor(G**2*(1-Bprod))
    ell=ceil(F(ell_raw,G**2//RGRID))
    b=RGRID+ceil(F(RGRID*v_raw,G**2-ell_raw))
    div=43*ceil(F(ell*b*b,10**9))

    joint=Counter()
    occupancy=Counter()
    for i,j in product(range(63),range(7)):
        x=label(c,d,i,j,43)
        y=label(c,d,i,j,127)
        joint[x,y]+=sum(W[i+63*t] for t in range(5))
        occupancy[y]+=1
    h43,n=hits(43)
    h127,m=hits(127)
    assert n==m==7*k
    assert all(sum(joint[x,y] for y in range(127))==h43[x] for x in range(43))
    assert all(sum(joint[x,y] for x in range(43))==h127[y] for y in range(127))
    assert any(joint[x,y]*n!=h43[x]*h127[y] for x,y in product(range(43),range(127)))

    def slack_units(means):
        qs=[floor(RGRID*value) for value in means]
        assert min(qs)>0
        terms=[(mu-ell)*max(mu-b,0)**2//mu for mu in qs]
        return sum(terms)

    def quantized(means):
        return slack_units(means)*10**9//div

    def bucket_means(S):
        card=len(S)
        return (F(43*127,42*126*card*n)*
                (card*(n-h43[x])-sum(h127[y]-joint[x,y] for y in S))
                for x in range(43))

    groups=[[y for y in range(127) if occupancy[y]==v]
            for v in sorted(set(occupancy.values()))]
    single = quantized(F(43*(n-h43[x]),42*n) for x in range(43))
    small = sum(len(S)*quantized(bucket_means(S)) for S in groups)//127
    full = sum(slack_units(bucket_means([y])) for y in range(127))*10**9//(127*div)
    assert (single,small,full)==(2404036,2813928,2834935)
    print("native seed slice, phase, survivors, kappa:",N%216,(c,d),k,norm8[5])
    print("single / bucket / full inverse refund ticks:",single,small,full)

    # The unchanged split marks are on the very same target.
    r,x,y = N%64,N%5,N%17
    nu=Counter((a*a+b*b)%64 for a,b in product(range(64),repeat=2))
    hist=Counter()
    for i,j in product(range(8),repeat=2):
        target=label(c,d,i,j,17)
        hist[target]+=nu[(r-label(c,d,i,j,64))%64]*(1+(x==pow(3,c+2*i,5)))
    assert sum(hist.values())>0
    tau=F(hist[y],sum(hist.values()))
    b5=F(2,3) if x in (pow(3,c,5),-pow(3,c,5)%5) else F(1)
    b17=1-F(4,5)*tau
    assert tau<=F(1,4) and b17*(1+tau)>=1 and 0<b5*b17<=1
    print("same native split reads and multipliers:",(r,x,y),tau,b5,b17)


def head_and_cone():
    replay=pinned(WAVES/"wave-231/sources/2060/replay.txt",
        "91f9fde7391241f97356e81b78b96cd5a3be62a15c6bb76622d8fd5ff0a7d38a")
    refunds=json.loads(replay.split("refund vector ",1)[1])
    assert len(refunds)==216
    assert sha256(json.dumps(refunds).encode()).hexdigest()==(
        "14f6520bfdaa75c7c79b485efb45b1d37d5188edef1c62fc6e1b420c0a8c97f2")
    assert sum(refunds)==371429358573806366
    score_sum=155940044968311763172
    if opts.scores:
        scores=json.loads(pinned(opts.scores,
           '7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8'))
        assert len(scores)==216
        assert all((row['slice'],row['addresses'])==(i,3220063)
                   for i,row in enumerate(scores))
        assert sum(int(row['score']) for row in scores)==score_sum
    total=score_sum*1000-sum(refunds)
    count=216*prod(SEED)
    assert total==155939673538953189365634
    assert ceil(F(total,count))==NEW_HEAD and NEW_HEAD*count-total==452050830
    assert OLD_HEAD-NEW_HEAD==91727950
    assert 224201592732759-NEW_HEAD-3==BUDGET
    assert all(p%4==3 and p<=35801 for p in PS+SEED)
    # Moment-cone equality control on both sides of the floor.
    for s,z in product((F(1,10),F(4,5),F(2)),(F(1,25),F(13,100),F(3))):
        b=A*s+BETA
        H=1-s/b
        U=[(0,H),(b,s/b)]
        assert sum(p*u for u,p in U)==s
        assert sum(p*u*u for u,p in U)==s*b
        value=sum(p*max(0,1-u/z)**2 for u,p in U)
        assert value==H+(s/b)*max(0,1-b/z)**2
    for X in (F(401,4),F(402,4),F(403,4)):
        N= floor(2*X)-floor(X)
        assert abs(X-N)<=F(1,2)
        for shift in (2,28,28,81):
            assert floor(2*X-shift)-floor(X-shift)==N
    print("head ceiling, seed multiplicity and remainder:",NEW_HEAD,count,NEW_HEAD*count-total)


def s77():
    file=WAVES/"wave-292/window_family.py"
    source=pinned(file,"e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3")
    receipt=pinned(WAVES/"wave-292/receipts/windows.txt",
        "aa5d935c2138b19eff5ca8bb3cad8072ed8fb7ca5784770481d85d95497494bd")
    assert receipt.splitlines()[-1].split()[-2:]==["7726349","224201592732759"]
    old="for s in range(57,78):"
    assert source.count(old)==1
    source=source.replace(old,"for s in (77,):")
    old='''        if s in checks: assert other["cap"]==checks[s], (s,other["cap"],checks[s])
        print(s,Z,H3,H5,bh,value,other["cap"],flush=True)'''
    new='''        assert other["cap"]==checks[s]==224201592732759
        assert value==7726349
        import re
        listed = re.search(r"\\[([0-9, ]+)\\]", sink.getvalue()).group(1)
        assert list(map(int,listed.split(",")))==other["ticks"]
        assert sum(other["ticks"])>=value
        print("old ledger row ceilings and unrounded-sum ceiling:",other["ticks"],value)
        assert ns["BASE"]==nt["BASE"]==224201585006408
        ns["BASE"]=nt["BASE"]=224201493278458
        with contextlib.redirect_stdout(io.StringIO()) as smoke:
            p=ns["gate"](s,Z,j3,j5)
        with contextlib.redirect_stdout(io.StringIO()):
            q=nt["run"](s,Z,H3,H5,BH=bh,assert_default=False)
        assert p==q["payment"]==value
        assert q["ledger"]==other["ledger"] and q["ticks"]==other["ticks"]
        assert smoke.getvalue().split()[-1]==str(q["cap"])
        assert q["cap"]==224201501004809 and BUDGET-p==91727949
        assert 5**32<=Z<5**33 and 17**18<=Z<17**19
        assert min(4*5**32,16*17**18)>max(H3,H5)
        print("s, Z, H3, H5, paid tail:",s,Z,H3,H5,bh)
        print("new numerator, budget and spare ticks:",q["cap"],BUDGET,BUDGET-p)'''
    assert source.count(old)==1
    namespace={"__name__":"audit","__file__":str(file),"BUDGET":BUDGET}
    exec(compile(source.replace(old,new),str(file),"exec"),namespace)
    namespace["gates"]()


if __name__=="__main__":
    seed_control()
    head_and_cone()
    s77()
