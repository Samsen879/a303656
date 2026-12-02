"""Independent exact arithmetic for the cubic, quartic and support audits."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import comb, isqrt, prod
from pathlib import Path
import re
import runpy

HERE=Path(__file__).resolve().parent


def powers(base,upper):
    x=1
    while x<=upper:
        yield x
        x*=base


@cache
def reps(k):
    if k<0:
        return 0
    return sum((y:=isqrt(k-x*x))**2+x*x==k for x in range(isqrt(k//2)+1))


def part(weights, degree):
    values=Counter()
    for s,w in weights:
        values[s]+=w
    direct=Counter()
    for term in product(weights,repeat=degree):
        structure=tuple(sorted(Counter(s for s,_ in term).values(),reverse=True))
        direct[structure]+=prod(w for _,w in term)
    v=list(values.values())
    if degree==3:
        grouped={(3,):sum(x**3 for x in v),
                 (2,1):3*sum(x*x*y for i,x in enumerate(v) for j,y in enumerate(v) if i!=j),
                 (1,1,1):6*sum(prod(g) for g in combinations(v,3))}
    else:
        grouped={(4,):sum(x**4 for x in v),
                 (3,1):4*sum(x**3*y for i,x in enumerate(v) for j,y in enumerate(v) if i!=j),
                 (2,2):6*sum(x*x*y*y for x,y in combinations(v,2)),
                 (2,1,1):12*sum(x*x*y*z for i,x in enumerate(v)
                                 for y,z in combinations(v[:i]+v[i+1:],2)),
                 (1,1,1,1):24*sum(prod(g) for g in combinations(v,4))}
    assert direct==Counter(grouped)
    return tuple(grouped.values())


def counted_windows():
    # Arbitrary natural label weights, including distinct occurrences at a
    # negative numerical shift and a zero-weight occurrence.
    assert sum(part([(-2,4),(3,0),(-2,7),(3,2),(5,1)],3))==14**3
    trials=(((0,26),(70,468,252),(70,624,468,1512,216)),
            ((26,53),(333,2460,2166),(693,5040,3060,15852,5784)))
    for (lo,hi),three,four in trials:
        shifts=[a+b for a,b in product(powers(3,hi),powers(5,hi)) if a+b<=hi]
        for degree,want in ((3,three),(4,four)):
            counts=[part([(s,reps(n-s)) for s in shifts],degree) for n in range(lo+1,hi+1)]
            assert tuple(map(sum,zip(*counts,strict=True)))==want
        for s in shifts:
            assert sum(n>=s for n in range(lo+1,hi+1))==max(0,hi-s+1)-max(0,lo-s+1)
    assert part([(26,reps(2)),(28,reps(0)),(28,reps(0))],3)==(9,18,0)
    assert part([(8,reps(20)),(26,reps(2)),(28,1),(28,1)],4)==(18,88,54,96,0)
    assert 3*reps(50)**2*reps(0)==12 and 3*reps(50)*reps(0)**2==6
    print("Weighted cubic and quartic partitions matched both integer cuts, duplicate-label atoms and signed shift fixture.")


def euler():
    exponents=((4,),(3,1),(2,2),(2,1,1),(1,1,1,1))
    assert [sum(2**(m-1)-1 for m in pattern) for pattern in exponents]==[7,3,2,1,0]
    for p in (2,3,5,7,13,17):
        chi=0 if p==2 else 1 if p%4==1 else -1
        for e in range(45):
            # Remove the purported pole directly by multiplying the series
            # for f(p^e)^4 by the zeta and character denominators.
            values=[sum(chi**j for j in range(k+1))**4 for k in range(e+1)]
            have=sum((-1)**(i+j)*comb(8,i)*comb(8,j)*chi**j*values[e-i-j]
                     for i,j in product(range(9),repeat=2) if i+j<=e)
            if p==2:
                expect=(-1)**e*comb(7,e) if e<=7 else 0
            elif chi<0:
                expect=(-1)**(e//2)*comb(7,e//2) if e%2==0 and e<=14 else 0
            else:
                expect=sum(coef*(-1)**(e-k)*comb(11,e-k) for k,coef in enumerate((1,11,11,1))
                           if k<=e<=k+11)
            assert have==expect
        if p>4:
            for m in exponents:
                s=sum(2**i for i in m)
                assert sum((1+chi)**i for i in m)-len(m)==s//2-len(m)+(s//2)*chi
    print("All diagonal fourth Euler factors, both good-prime types and log powers 7/3/2/1/0 passed.")


def text(pr):
    return (HERE/f"sources/caps/{pr}/ROOT_REPLAY.txt").read_text()


def inherited_bounds(a,m):
    decimal=r"([0-9]+\.[0-9]+)"
    def profile(pr,mod):
        pattern=rf"mod[- ]{mod} class\s+(\d+): \[{decimal}, {decimal}\]"
        return tuple((F(lo),F(hi)) for i,lo,hi in re.findall(pattern,text(pr)))
    assert profile(2788,15)==m["GROUP15"] and profile(2792,60)==m["GROUP60"]
    for pr,mod,prefix,names in ((2776,3,"prefix",("THREE_LOW","THREE_HIGH")),
                                 (2778,6,"lower",("SIX_LOW","SIX_HIGH"))):
        pattern=rf"n mod {mod}=(\d+) {prefix}=\[{decimal}, {decimal}\] upper=\[{decimal}, {decimal}\]"
        rows=re.findall(pattern,text(pr))
        assert list(int(row[0]) for row in rows)==list(range(mod))
        assert (tuple(F(row[1]) for row in rows),tuple(F(row[4]) for row in rows))==tuple(a[name] for name in names)
    for i,parity in enumerate(("even","odd")):
        lo=re.search(rf"^{parity} lower certificate \[{decimal}, {decimal}\]",text(2759),re.M)
        hi=re.search(rf"^{parity} upper certificate \[{decimal}, {decimal}\]",text(2759),re.M)
        assert a["PARITY_LOW"][i]==F(lo[1]) and a["PARITY_HIGH"][i]==F(hi[2])
    assert a["TOTAL_HIGH"]==F(re.search(rf"^total upper certificate \[{decimal}, {decimal}\]",text(2759),re.M)[2])
    for j,(l,h) in m["ODD4"].items():
        lower=re.search(rf"^class {j} lower certificate \[{decimal}, {decimal}\]",text(2760),re.M)
        upper=re.search(rf"^class {j} upper budget \[{decimal}, {decimal}\]",text(2760),re.M)
        assert F(lower[1])==l and F(upper[2])==h


def breakpoints(ids,budget,f,u):
    # Scan every breakpoint interval, solving a single affine equation
    # on each interval. This is independent of iterative cap removal.
    points=sorted({F(0)} | {u[i]/f[i] for i in ids})
    ratios=set()
    for lo,hi in zip(points,points[1:]):
        fixed={i for i in ids if u[i]/f[i]<=lo}
        t=(budget-sum(u[i] for i in fixed))/sum(f[i] for i in ids if i not in fixed)
        if lo<=t<=hi:
            ratios.add(t)
    assert len(ratios)==1
    t=ratios.pop()
    z={i:min(u[i],t*f[i]) for i in ids}
    assert sum(z.values())==budget and t>0
    return z,t**-2


def mu_interval():
    # Machin identity, independently of the upstream 1/2,1/3 addition.
    def at(p,n):
        return sum(F((-1)**j,(2*j+1)*p**(2*j+1)) for j in range(n))
    return (4*at(5,18)-at(239,19))/2,(4*at(5,19)-at(239,18))/2


def optimizer():
    root=HERE/"sources/2809"
    a=runpy.run_path(str(root/"allocation_input.py"))
    k=runpy.run_path(str(root/"moment_inputs.py"))
    inherited_bounds(a,k)
    u=tuple(x[1] for x in k["GROUP60"])
    # Direct eventual labelled phase distribution, using a later full cycle.
    norms=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    shifts=[(pow(3,c,60)+pow(5,d,60))%60 for c,d in product(range(9,13),range(9,11))]
    f=tuple(F(sum(norms[(j-s)%60] for s in shifts),8*60**2) for j in range(60))
    assert f==tuple(a["first_profiles"]()) and sum(f)==1 and min(f)>0

    z={}
    dual={}
    for j in range(3):
        panel=list(range(j,60,3))
        odd5=[r for r in panel if r%2 and r%5==0]
        even5=[r for r in panel if r%2==0 and r%5==0]
        evenother=[r for r in panel if r%2==0 and r%5]
        oddother=[r for r in panel if r%2 and r%5]
        m15=next(r for r in (0,5,10) if r%3==j)
        m6=next(r for r in (0,2,4) if r%3==j)
        z.update({r:u[r] for r in odd5})
        fixed=sum(z[r] for r in odd5)
        e5=k["GROUP15"][m15][1]-fixed
        eother=a["SIX_HIGH"][m6]-e5
        oother=a["THREE_HIGH"][j]-a["SIX_HIGH"][m6]-fixed
        prices=[]
        for ids,budget in ((oddother,oother),(evenother,eother),(even5,e5)):
            row,price=breakpoints(ids,budget,f,u)
            z.update(row)
            prices.append(price)
        p,q,r=prices
        dual.update({(3,j):p,(6,m6):q-p,(15,m15):r-q})
    assert sorted(z)==list(range(60)) and min(dual.values())>=0
    vals=[z[j] for j in range(60)]
    lo,hi=mu_interval()
    assert lo>0 and hi>lo
    lows=tuple(x[0] for x in k["GROUP60"])
    assert all(max(l,60*(hi*x)**2)<=v<=up for l,x,v,up in zip(lows,f,vals,u,strict=True))
    bounds={2:tuple(zip(a["PARITY_LOW"],a["PARITY_HIGH"])),3:tuple(zip(a["THREE_LOW"],a["THREE_HIGH"])),
            6:tuple(zip(a["SIX_LOW"],a["SIX_HIGH"])),15:k["GROUP15"]}
    for mod,pairs in bounds.items():
        for j,(x,y) in enumerate(pairs):
            t=sum(vals[j::mod])
            assert x<=t<=y
    assert all(low<=sum(vals[j::4])<=high for j,(low,high) in k["ODD4"].items())
    assert sum(vals)==sum(a["THREE_HIGH"])<=a["TOTAL_HIGH"]
    for (mod,r),p in dual.items():
        if p:
            assert sum(vals[r::mod])==bounds[mod][r][1]
    for j,(v,x,u0) in enumerate(zip(vals,f,u,strict=True)):
        price=sum(p for (mod,r),p in dual.items() if j%mod==r)
        tangent=(x/v)**2
        assert tangent>=price if v==u0 else tangent==price
    objective=sum(x*x/z[i] for i,x in enumerate(f))
    third=sum(z[i]**2/x for i,x in enumerate(f))
    assert F("0.897087968368")<objective*lo*lo<=objective*hi*hi<F("0.897087968369")
    assert F("0.092171949322")<third/hi<=third/lo<F("0.092171949323")
    for j,direction in enumerate(("0.058518380069","0.016784237823","0.016869331429")):
        center=sum(z[i]**2/f[i] for i in range(j,60,3))
        bound=F(direction)
        assert bound<center/hi<=center/lo<bound+F(1,10**12)
    # Feasibility and the signed supporting tangent above are an exact
    # optimality certificate, without the producer's fill procedure.
    print("Independent breakpoint optimizer, archived input receipts and directed support/third brackets passed.")


def clipping():
    panels=0
    for v,B in product(product((F(0),F(1,7),F(2,3),F(3),F(11)),repeat=3),
                       (F(1,11),F(2,5),F(1),F(3),F(30))):
        A=sum(v)
        D3=sum(x**3 for x in v)
        R4=A**4-sum(x**4 for x in v)
        Y=min(A,B)
        assert (Y>0)==(A>0) and Y**4<=R4+B*D3
        if A>B:
            assert A**3<=D3+R4/B
        for k in (1,2,3):
            assert 0<=A**k-Y**k<=B**(k-3)*(D3+R4/B)
        panels+=1
    atoms=((F(0),F(1,2)),(F(1),F(1,4)),(F(3),F(1,4)))
    m,z,L,D=(sum(x**j*p for x,p in atoms) for j in range(1,5))
    den=z*D-L**2
    alpha=(m*D-z*L)/den
    beta=(z*z-m*L)/den
    certificate=2*alpha*m+(2*beta-alpha**2)*z-2*alpha*beta*L-beta**2*D
    assert certificate==F(1,2) and m*m/z==F(2,5)
    assert all(alpha*x+beta*x*x==int(x>0) for x,_ in atoms)
    print(f"{panels} rational clipping panels and the sharp scalar signed-polynomial certificate passed.")


if __name__=="__main__":
    assert __debug__
    counted_windows()
    euler()
    optimizer()
    clipping()
