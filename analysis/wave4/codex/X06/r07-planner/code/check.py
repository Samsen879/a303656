"""Check frozen-panel planning, exact pair worker and negative controls."""
from collections import Counter, defaultdict
from fractions import Fraction
import itertools
from math import comb,lcm
from pathlib import Path
import runpy
import sys

ns = runpy.run_path("code/planner.py")
Pair = ns["Pair"]


def oracle(pair, parity):
    # Independent full-target enumeration using the two complete low tori.
    data = []
    for p,h,k in ((pair.p,pair.h,pair.k),(pair.q,pair.j,pair.l)):
        hlow,klow = h,k
        while hlow % pair.ell == 0:
            hlow //= pair.ell
        while klow % pair.ell == 0:
            klow //= pair.ell
        cells = defaultdict(Counter)
        for a,b in itertools.product(range(h),range(k)):
            z = (pow(3,parity[0]+2*a,p)+pow(5,parity[1]+2*b,p))%p
            cells[z][a%hlow,b%klow] += 1
        data.append((h,k,hlow,klow,cells))
    h,k,a,b,first = data[0]
    j,l,x,y,second = data[1]
    total = lcm(a,x)*lcm(b,y)
    shared = (a*x*b*y)//total
    norm = Fraction(1,total*(h*k//(a*b))*(j*l//(x*y)))
    overlap = max(sum(f[i%a,t%b]*g[i%x,t%y]
                          for i,t in itertools.product(range(lcm(a,x)),range(lcm(b,y))))
                  for f,g in itertools.product(first.values(),second.values()))
    return overlap*norm, shared


def must_fail(func,*args):
    try:
        func(*args)
    except ValueError:
        return
    raise AssertionError("negative control accepted")


def controls():
    p = Pair(43,127,7,21,21,63,21)
    q = Pair(7,19,3,3,3,9,9)
    assert p.schedule_c==Fraction(32,9) and q.schedule_c==Fraction(8,3)
    for pair in (p,q):
        exact = ns["evaluate"](pair)
        d,e = pair.shared
        for c,dot in zip(ns["PARITIES"],exact,strict=True):
            result,shared = oracle(pair,c)
            assert shared == d*e
            assert result == Fraction(dot*d*e,pair.h*pair.k*pair.j*pair.l)
        print("native pair",pair.key,"shared",pair.shared,"four exact dots",exact)

    # Band fixture: both independent marginals from raw powers, with one
    # full quadratic-residue side and one asymmetric packed-convolution side.
    r = Pair(83,739,41,41,41,369,123)
    assert r.shared==(1,1) and r.schedule_c==Fraction(8,3)
    direct = []
    for c,d in ns["PARITIES"]:
        maxima = []
        for prime,h,k in ((83,41,41),(739,369,123)):
            x = [pow(3,c+2*a,prime) for a in range(h)]
            y = [pow(5,d+2*b,prime) for b in range(k)]
            maxima.append(max(Counter((a+b)%prime for a,b in itertools.product(x,y)).values()))
        direct.append(maxima[0]*maxima[1])
    assert ns["evaluate"](r)==direct
    print("band pair", r.key, "four exact dots", direct)
    # Only horizontal shifts are attainable. The unrestricted match is spurious.
    a,b = [{(0,0):2}], [{(0,1):3}]
    reachable = ns["shift_subgroup"](3,3,(1,0))
    whole = ns["shift_subgroup"](3,3,(1,0),(0,1))
    assert ns["maximize"](a,b,3,3,reachable) == (0,0,1)
    assert ns["maximize"](a,b,3,3,whole)[0] == 6
    # A branch with equal upper bound may be pruned. A later improving branch may not.
    first = [{(0,0):1},{(0,0):1},{(0,0):2}]
    assert ns["maximize"](first,[{(0,0):1}],3,3,reachable) == (2,6,1)

    forest = dict(proxy_limit=250_000,shards=[[ns["asdict"](p)],[ns["asdict"](q)]],deferred=[])
    receipts = [ns["work"](forest,i) for i in range(2)]
    combined = ns["merge"](forest,receipts)
    assert combined==ns["merge"](forest,receipts[::-1]) and combined["complete_panel"]
    partial = forest | {"deferred":[ns["asdict"](Pair(11,31,5,5,5,15,3))]}
    partial_receipts = [r | {"plan":ns["plan_id"](partial)} for r in receipts]
    assert not ns["merge"](partial,partial_receipts)["complete_panel"]
    must_fail(ns["merge"],forest,receipts[:1])
    must_fail(ns["merge"],forest,receipts+[receipts[0]])
    must_fail(ns["merge"],forest,[receipts[0] | {"plan":"foreign"}, receipts[1]])
    must_fail(ns["merge"],forest,[receipts[0] | {"pairs":[[43,127,[10**9]*4]]},receipts[1]])
    must_fail(ns["work"],forest,-1)
    print("PASS: independent torus, illegal shift, equality pruning, improving branch, incomplete/duplicate/foreign/invalid receipts")


def inventory():
    raw = Path(sys.argv[2]).read_bytes()
    plan = ns["make_plan"](raw,250_000)
    assert plan["rows"]==1632
    cohorts = Counter(row.split(b"\t")[3] for row in raw.splitlines()[1:])
    total = sum(comb(n,2) for n in cohorts.values())
    assert total==8160
    expected = Counter()
    for prime,n in cohorts.items():
        top = int(prime)
        expected[ns["band"](top)] += comb(n,2)
    byband = defaultdict(lambda:[0,0,0,Fraction(),Fraction()])
    keys = set()
    for chunk in [*plan["shards"],plan["deferred"]]:
        for row in chunk:
            pair = Pair(**row)
            assert pair.key not in keys
            keys.add(pair.key)
    assert len(keys)==total
    assert all(sum(Pair(**row).cost for row in chunk)<=plan["proxy_limit"] for chunk in plan["shards"])
    for key,_,_,count,cost,deferred,coarse,schedule in plan["buckets"]:
        row = byband[key]
        row[0] += count
        row[1] += cost
        row[2] += deferred
        row[3] += Fraction(coarse)
        row[4] += Fraction(schedule)
    assert {key:row[0] for key,row in byband.items()} == {key:n for key,n in expected.items() if n}
    print("rows",plan["rows"],"pairs",total,"shards",len(plan["shards"]),"deferred",len(plan["deferred"]))
    for key,(count,cost,deferred,coarse,schedule) in sorted(byband.items()):
        ceilings = [-(-f.numerator*10**9//f.denominator) for f in (coarse,schedule)]
        print(key,"pairs",count,"proxy",cost,"deferred",deferred,
              "Haar Eq8 and schedule C pair sums ceil/1e9",*ceilings)
    pairs = [Pair(**row) for row in plan["deferred"]]
    print("largest deferred",max(pairs,key=lambda pair:pair.cost))
    print("total shared quotient 1",sum(Pair(**row).shared==(1,1)
              for chunk in [*plan["shards"],plan["deferred"]] for row in chunk))
    for key in ("31<ell<=100","100<ell<=300","300<ell<=1000"):
        rows = [row for row in plan["buckets"] if row[0]==key]
        print("geometry",key,"buckets",len(rows),"D=1 pairs",sum(r[3] for r in rows if r[2]==0),
              "D>1 deferred",sum(r[5] for r in rows if r[2]>0),
              "largest area bits",max(r[1] for r in rows),"largest D bits",max(r[2] for r in rows))
    print("plan sha256",ns["plan_id"](plan))


{"controls":controls,"inventory":inventory}[sys.argv[1]]()
