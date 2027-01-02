"""Replay here: TMPDIR="$PWD/.work" python3 -I -B -S code/bridgesift.py"""
from itertools import combinations
from math import isqrt
from pathlib import Path

base = Path("code/receipts")
L = (11, 13, 17, 19, 23)
I = 10**18


def ceil(n, d):
    return (n + d - 1) // d


def root(n):
    x = isqrt(n)
    return x + (x*x < n)


def load(high):
    stem = "bridgesift_high" if high else "bridgesift"
    head, *rows = (base / (stem + "_427_9973.csv")).read_text().splitlines()
    a = head.split(",")
    bits = 100 if high else 132
    lo = 9973 if high else 241
    assert a[:8] == ["bits",str(bits),"ticks","427","start","40","cut",str(lo)]
    if high:
        assert a[8:10] == ["groups","126"]
    end = tuple(map(int,a[10 if high else 8:-1]))
    assert a[-1] == "sum"
    assert end == ((tuple(1 << j for j in range(14,25))) if high else
                  (251,313,397,503,631,797,997,1259,1583,1999,2503,3163,4001,4999,6311,7919,9973))
    z = {}
    for row in rows:
        key,*v,s = map(int,row.split(","))
        assert key not in z and len(v)==len(end) and min(v)>=0 and sum(v)==s
        z[key]=v
    assert set(z) == {0, *L, *(-p for p in L), *(p*q for p,q in combinations(L,2))}
    total = [0]*5
    alt = [0]*6
    for j,hi in enumerate(end):
        v = {k:a[j] for k,a in z.items()}
        def price(c):
            t = v[0]
            sub = 2 * sum(v[-p] for p in L[:c])
            sq = sum(root(v[p]) for p in L[:c])**2
            plus = 2 * sum(v[p*q] for p,q in combinations(L[:c],2))
            pay = t - sub + sq + plus
            assert pay >= 0
            return [t,sub,sq,plus,pay]
        for c in range(6):
            alt[c] += price(c)[-1]
        def out(x):
            return [(n*I//(1<<bits) if i==1 else ceil(n*I,1<<bits)) for i,n in enumerate(x)]
        fees=price(5)
        print(lo,hi,*out(fees))
        total = [n+t for n,t in zip(total,fees)]
        lo=hi
    assert total[-1]==alt[-1]
    print(stem,*out(total))
    print("prefixes",*(ceil(n*I,1<<bits) for n in alt))
    return out(total)[-1]


def old_prefix():
    # RESCURVE §4 direct main column through 241. Charge the complete
    # FIRSTSIEVE correction on (97,997], including the unused q>241.
    d = 1 << 150
    path = base / "resprice_105_105_12_43_2_97_40_97_4_251.direct"
    old = {}
    for line in path.read_text().splitlines():
        tag,*x = line.split(",")
        i,q,z = map(int,x)
        assert tag=="direct" and z>=0 and (i,q) not in old
        old[i,q]=z
    primes = [p for p in range(98,252) if all(p%k for k in range(2,isqrt(p)+1))]
    assert set(old)=={(j,p) for j in range(11) for p in primes}
    assert ceil(I*sum(old.values()),d)==1731134649368509
    main = sum(x for (_,q),x in old.items() if q<=241)
    path = base / "firstprice_105_105_12_43_2_97_40_251.csv"
    head,*lines = path.read_text().splitlines()
    assert head == "first,105,12,2,97,43,480,251,"+str(d)
    corr = {}
    for line in lines:
        tag,*x = line.split(",")
        a,b,*v = map(int,x)
        assert tag=="price" and (a,b) not in corr and len(v)==11 and min(v)>=0
        corr[a,b]=(1+(a!=b))*v[1]
    L0 = (1,11,13,17,19,23,29,31,37,41,43)
    assert set(corr)=={(a,b) for a in L0 for b in L0 if a<=b}|{(-1,-1)}
    extra = sum(x for k,x in corr.items() if k not in ((-1,-1),(1,1)))
    pay = ceil((main+extra)*I,d)
    print("old_97_241",ceil(main*I,d),ceil(extra*I,d),pay)
    return pay


if __name__=="__main__":
    print("x y TT 2TD_floor DD 2TC price")
    low=load(False)
    high=load(True)
    print("new_241_2^24",low+high)
    legacy=old_prefix()
    full=low+high+legacy
    old=111806532402026746
    print("all_97_2^24",full,"old",old,"saving_bp",(old-full)*10000//old)
    assert full<old
