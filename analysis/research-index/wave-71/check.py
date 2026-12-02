from hashlib import sha1, sha256
from itertools import combinations, permutations
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def load(name):
    return loads((ROOT/name).read_text())


def literal():
    numerator = 3**540 - 3**113 + 5**270 - 5**200 + 7986363
    c, rem = divmod(numerator, 441*39929)
    assert rem == 0
    m = c-2370**2
    assert c.bit_length() == m.bit_length() == 832
    assert (c%24, m%8, gcd(c, 2*2370*m)) == (17,5,1)
    return c,m


def curve_cert(m):
    rows = load("sources/1296/M_ecpp.json")
    nodes = []
    n = m
    for current,t,s,a,point in rows:
        assert n == current and gcd(n,6)==1 and s>0
        q,r = divmod(n+1-t,s)
        assert r == 0 and (isqrt(isqrt(n))+2)**2 < q < n
        x,y = (value%n for value in point)
        b = (y*y-x*x*x-a*x)%n
        assert gcd(n,4*a**3+27*b*b)==1

        def add(first, second):
            if first is None:
                return second
            if second is None:
                return first
            x,y = first
            u,v = second
            if x == u and (y+v)%n == 0:
                return None
            if x == u:
                assert y == v
                top,bottom = 3*x*x+a,2*y
            else:
                top,bottom = v-y,u-x
            assert gcd(bottom,n)==1
            slope = top*pow(bottom,-1,n)%n
            h = (slope*slope-x-u)%n
            k = (slope*(x-h)-y)%n
            assert (k*k-h*h*h-a*h-b)%n==0
            return h,k

        def mul(base, k):
            answer = None
            while k:
                if k&1:
                    answer = add(answer,base)
                k >>= 1
                if k:
                    base = add(base,base)
            return answer

        reduced = mul((x,y),s)
        assert reduced is not None and mul(reduced,q) is None
        nodes.append(q)
        n = q
    f = 2504323
    assert len(nodes)==38 and n==4595908526371 and f*f>n
    assert (n-1)%f==0 and all(f%d for d in range(2,isqrt(f)+1))
    assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//f,n)-1,n)==1
    return {"rows":len(nodes),"terminal":n,"terminal_proven_factor":f,"M_bits":m.bit_length()}


def ceiling_sqrt_rational(n, d):
    h=isqrt(n//d)
    return h+(h*h*d<n)


def height(m,c):
    u,root=2370,isqrt(m)
    caps = [(g*g*(2*root-1)-9)//(8*u) for g in (1,2)]
    assert m-4*u-4>(root-1)**2
    bound = max(cap//g for g,cap in enumerate(caps,1))
    dn,offset,coef=1,0,root
    numerator=(0,1)
    denominator=(1,0)
    count,parity_ok=0,[0,0]
    while True:
        numerator = numerator[1],coef*numerator[1]+numerator[0]
        denominator = denominator[1],coef*denominator[1]+denominator[0]
        b,k = numerator[1],denominator[1]
        if k > bound:
            assert k > denominator[0] and count==235
            break
        assert gcd(b,k)==1
        count+=1
        for g, cap in enumerate(caps,1):
            if g*k>cap or g*(k-b)%2:
                continue
            parity_ok[g-1] +=1
            for sign in (-1,1):
                a=m*g*k+sign*2*u
                assert a*a-m*(g*b)**2!=4*c
        offset = dn*coef-offset
        dn,rem = divmod(m-offset*offset,dn)
        assert rem==0 and dn>0
        coef=(root+offset)//dn
    assert parity_ok==[77,235]
    amin=m*(min(caps)+1)-2*u
    bmin=ceiling_sqrt_rational(amin*amin-4*c,m)
    assert amin>=2**1234 and bmin>=2**818
    return {"caps":caps,"count":count,"parity_tests":parity_ok,"break_denominator":k,
            "a_min_bits":amin.bit_length(),"b_min_bits":bmin.bit_length()}


def determinant(cols):
    total = 0
    for p in permutations(range(4)):
        sign=(-1)**sum(a>b for a,b in combinations(p,2))
        total += sign*prod(col[i] for col,i in zip(cols,p))
    return total


def index_controls():
    def check(c,u,beta,z):
        def pair(a,b):
            return a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]

        def multiply(a,b):
            ac,bd,ad,bc = pair(a[:2],b[:2]),pair(a[2:],b[2:]),pair(a[:2],b[2:]),pair(a[2:],b[:2])
            return (ac[0]-bd[0],ac[1]-bd[1],ad[0]+bc[0],ad[1]+bc[1])

        alpha=(u,0,-1,2)
        a,b,d,e=z
        assert multiply(z,(a+b,-b,-d-e,e)) == alpha
        units=[tuple(int(i==j) for i in range(4)) for j in range(4)]
        def columns(x):
            return tuple(multiply(x,e) for e in units)
        joined=columns(alpha)+columns(beta)
        zcols=columns(z)
        det = determinant(zcols)
        assert abs(det)==c
        for v in joined:
            for i in range(4):
                assert determinant(zcols[:i]+(v,)+zcols[i+1:])%det==0
        assert gcd(*(determinant(cols) for cols in combinations(joined,4)))==c
        return c

    # w^2=w+1 in these two controls. C=9 exercises an inert prime with even valuation.
    split = check(41,6,(6,1,0,0),(-3,-4,-2,-3))
    inert_even = check(9,2,(3,3,0,0),(-5,3,-2,1))
    assert 209 == 11*19 and all(a*a%11!=173%11 for a in range(11))
    return {"split_join_index":split,"inert_even_join_index":inert_even,"inert_odd_veto_C":209}


def maynard_controls():
    details = []
    for exponent,k in ((80,1),(4096,2),(40000,3),(400000,6)):
        # 693/1000 < log(2) < 694/1000 determines the prescribed floor.
        assert 1000*(2*k)**5 <= 693*exponent < 694*exponent < 1000*(2*k+2)**5
        big=1<<exponent
        tags = [3**(2*i)+5**5 for i in range(2,k+2)]
        a = max(tags)+433
        a += (11-a)%216
        x = (2*big-a)//432
        lower,upper=216*(x+1)+a,432*x+a
        assert big<lower<=upper<=2*big
        assert all(0<(a-s)//9<x and (a-s)%216==45 for s in tags)
        assert lower%216==upper%216==11
        assert all((n-s)//9 == 24*j+(a-s)//9 for j,n in ((x+1,lower),(2*x,upper)) for s in tags)
        details.append([big.bit_length()-1,k])
    offsets=(6605,6533,5885,53)
    j0=944
    W,ell=21,11*19
    q=24*W*ell
    controls = {}
    for m in (1,5,13,65,169):
        all_sets = []
        for b in offsets:
            inv=pow(m,-1,q)
            base=(24*j0+b)*inv%(24*W)
            units=set()
            for r in range(base,q,24*W):
                if gcd(r,q)!=1:
                    continue
                j=((m*r-b)%q)//24
                assert (m*r-b)%24==0 and j%W==j0%W
                if all(any((24*j+B)%p==0 for B in offsets) for p in (11,19)):
                    units.add(r)
            assert len(units)==9
            for r in units:
                bad=(r+q//3)%q
                assert gcd(bad,q)==1 and bad%(q//3)==r%(q//3)
                assert (((m*bad-b)%q)//24-j0)%W!=0
            all_sets.append(len(units))
        controls[m]=all_sets
    return {"window_bit_scales_and_k":details,"crt_modulus":q,"prime_addresses_by_m":controls,
            "dropping_extra_3_merges_valid_and_invalid_progressions":True}


def integrity():
    for row in load("source-map.json")["files"]:
        raw = (ROOT/row["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
    for name,digest in load("manifest.json")["files"].items():
        assert sha256((ROOT/name).read_bytes()).hexdigest()==digest
    receipts = load("receipt-index.json")["receipts"]
    assert set(receipts)=={"maynard-1297","cross-1296","height-1296","independent"}
    for name,row in receipts.items():
        assert row==load(f"receipts/{name}.json") and row["id"]==name and row["exit_code"]==0
        for stream in ("stdout","stderr"):
            item=row[stream]
            assert sha256((ROOT/item["path"]).read_bytes()).hexdigest()==item["sha256"]
    best=load("scope.json")["best"]
    assert best=={
        "historical_367":{"overall_numerator":224885250841757,"every_mod216_slice_numerator":227577731963248},
        "inherited_1185":{"overall_numerator":224883775765992,"every_mod216_slice_numerator":227576280560369},
        "denominator":"1000000000000000000"}
    assert (ROOT/"receipts/independent.stdout").read_bytes()==(ROOT/"arithmetic.json").read_bytes()


if __name__=="__main__":
    c,m=literal()
    data=loads(dumps({"1296":{"certificate":curve_cert(m),"height":height(m,c),"ideal_controls":index_controls()},
                    "1297":maynard_controls()}))
    if sys.argv[1:]==["--arithmetic"]:
        print(dumps(data,indent=2))
    else:
        assert not sys.argv[1:] and data==load("arithmetic.json")
        integrity()
        print("PASS Wave 71: 38 curve links, 235 convergents, ideal index controls, windows and CRT")
