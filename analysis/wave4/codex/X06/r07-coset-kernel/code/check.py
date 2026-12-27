"""Bounded differential benchmarks on frozen periods and synthetic controls."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd
from pathlib import Path
from time import process_time
import runpy
import sys

ker = runpy.run_path("code/kernel.py")
cases = {
    "mini": (43,127,7,21,21,63,21),
    "band37": (223,2887,37,111,111,39,1443),
    "band43": (431,1291,43,43,215,645,215),
    "band59": (1063,3187,59,531,177,59,1593),
}


def low(n, ell):
    while n%ell==0:
        n//=ell
    return n


def direct(a,b,d,e,shifts):
    return [sum(n*b.get(((x+i)%d,(y+j)%e),0) for (x,y),n in a.items())
            for i,j in shifts]


def native(p,h,k,d,e):
    # Obtain all targets by direct powers in the native torus, then choose
    # representative labels separately by multiplying target residues.
    xs = [pow(9,i,p) for i in range(h)]
    ys = [pow(25,i,p) for i in range(k)]
    fibres = defaultdict(Counter)
    for i,x in enumerate(xs):
        for j,y in enumerate(ys):
            fibres[(x+y)%p][i%d,j%e] += 1
    g = gcd(h,k)
    step = h//g
    gamma = xs[step%h]
    seen = set()
    reps = []
    for z in sorted(fibres):
        if z in seen:
            continue
        reps.append(fibres[z])
        for _ in range(g if z else 1):
            seen.add(z)
            z = z*gamma%p
    return reps,fibres,(step,ys.index(gamma)),g


def benchmark(reps_a,reps_b,structure,independent_shifts,repeats=16):
    # Independent enumeration works in ambient residues, without any chart.
    assert set(structure.shifts)==independent_shifts
    shift_order = structure.shifts
    units_a = [ker["profile"](a,structure) for a in reps_a]
    units_b = [ker["profile"](b,structure) for b in reps_b]
    pairs = list(product(range(len(reps_a)),range(len(reps_b))))
    expected = [direct(reps_a[i],reps_b[j],structure.d,structure.e,shift_order)
                for i,j in pairs]
    lookup = sum(len(reps_a[i])*len(shift_order) for i,j in pairs)
    start = process_time()
    for _ in range(repeats):
        for (i,j),ref in zip(pairs,expected,strict=True):
            assert direct(reps_a[i],reps_b[j],structure.d,structure.e,shift_order)==ref
    direct_time = (process_time()-start)/repeats
    start = process_time()
    for _ in range(repeats):
        sparse_ops = 0
        for (i,j),ref in zip(pairs,expected,strict=True):
            result,work = ker["sparse"](units_a[i],units_b[j],structure)
            assert result==ref
            sparse_ops += work
    sparse_time = (process_time()-start)/repeats
    start = process_time()
    for _ in range(repeats):
        products,digits,payload=0,0,0
        for (i,j),ref in zip(pairs,expected,strict=True):
            result,(n,m,w) = ker["packed"](units_a[i],units_b[j],structure)
            assert result==ref
            products+=n
            digits+=m
            payload+=m*w
    packed_time = (process_time()-start)/repeats
    print("candidate pairs",len(pairs),"D",structure.d*structure.e,"shifts",len(shift_order),
          "chart", (structure.a,structure.b,structure.twist),
          "max",max(map(max,expected)))
    print("direct lookups",lookup,"sparse scalar products",sparse_ops,
          "packed bigint products",products,"decoded coefficients",digits,"decode bytes",payload)
    print("CPU seconds per pass direct/sparse/packed",*(round(t,7) for t in (direct_time,sparse_time,packed_time)))
    return max(map(max,expected))


def fixture(name):
    p,q,ell,h,k,j,l = cases[name]
    rows = {int(parts[0]):tuple(map(int,parts[1:4]))
            for line in Path("rows.tsv").read_text().splitlines() if (parts:=line.split())}
    assert rows[p]==(h,k,ell) and rows[q]==(j,l,ell)
    d,e = gcd(low(h,ell),low(j,ell)),gcd(low(k,ell),low(l,ell))
    assert d*e>1
    a,full_a,g,n = native(p,h,k,d,e)
    b,full_b,t,m = native(q,j,l,d,e)
    shifts = {((i*g[0]+r*t[0])%d,(i*g[1]+r*t[1])%e) for i,r in product(range(n),range(m))}
    structure = ker["chart"](d,e,(g,t))
    print(name,"pair",p,q,"top",ell,"native volumes",h*k,j*l,
          "representatives",(len(a),len(b)))
    answer = benchmark(a,b,structure,shifts)
    # Independent full-target maximum, with exact histogram deduplication.
    distinct_a = {tuple(sorted(c.items())) for c in full_a.values()}
    distinct_b = {tuple(sorted(c.items())) for c in full_b.values()}
    raw = [dict(items) for items in distinct_b]
    brute = max(sum(n*y.get(cell,0) for cell,n in x)
                for x,y in product(distinct_a,raw))
    assert brute==answer
    if name=="mini":
        assert answer==20
    print("full target distinct histograms",len(distinct_a),len(raw),"direct maximum",brute)


def synthetic():
    # Non-split rectangular chart: u^3=v, v^3=1. A transverse point must
    # never correlate with the origin for this proper subgroup.
    g = (1,1)
    structure = ker["chart"](3,9,(g,))
    shifts = {(i%3,i%9) for i in range(9)}
    assert (structure.a,structure.b,structure.twist)==(3,3,1)
    assert benchmark([{(0,0):2}],[{(0,1):3}],structure,shifts)==0
    assert max(direct({(0,0):2},{(0,1):3},3,9,list(product(range(3),range(9)))))==6
    shifts_dense = {(i,i) for i in range(61)}
    dense = ker["chart"](61,61,((1,1),))
    a = [{(i,i):1+(i*j)%17 for i in range(61)} for j in range(1,13)]
    b = [{(i,i):1+(i*j+3)%13 for i in range(61)} for j in range(1,13)]
    print("dense diagonal subgroup")
    benchmark(a,b,dense,shifts_dense,repeats=4)
    print("sparse diagonal subgroup")
    a = [{(j,j):2, ((j+5)%61,(j+5)%61):3} for j in range(12)]
    b = [{(j,j):1, ((j+1)%61,(j+1)%61):2, ((j+3)%61,(j+3)%61):4} for j in range(12)]
    benchmark(a,b,dense,shifts_dense)
    # Exercise actual twisted folding and packed carries, with multiple cosets.
    a = [{(x,y):1+100000*(1+(x+y)%7) for x,y in product(range(3),range(9))}]
    b = [{(x,y):1+300000*(1+(2*x+y)%5) for x,y in product(range(3),range(9))}]
    benchmark(a,b,structure,shifts)
    print("PASS: forbidden shift, dense cyclic correlation, twisted folding and carry guard")


mode = sys.argv[1]
synthetic() if mode=="synthetic" else fixture(mode)
