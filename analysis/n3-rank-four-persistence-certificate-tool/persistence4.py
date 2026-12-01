"""Exact N3 persistence and one-fibre doubling, Python 3.10+."""
import argparse
from copy import deepcopy
from functools import cache
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

BASELINE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
PR = ("7e36425d201e395cd25c44a71b968bc8d394bb01",
      "f5d98bbaf2ec5fd571b948ff5a0fc4867298b662")
P = 114399845016951322909879911366867541743002035181
B = (37, 41, 67362697, P)
S = (1, -1, -1, -1)
A = 120960
EXTRA = (257, 769, 23041, 26881, 241921)
OLD = 69381857406350451785070526372476949796289238599567940313552125703294590436416047314922958861801626547372426614303838430937012286425600
NEW = 4109185005305692935719541783161877751745466783490684487790037675066895134707285560125941626069754431946582506865421463651331382001897579002004925828633600
POSTED = (
    3695897220800957622686104645154759155634187307188685779898430435064619049001279383435256108109307944470279596571420634669310196578305800,
    130949823941228276428971705518823534057516735184233641907187130973894231113716327815212885356259781549478370370495470628273405553622017568,
)


def fixture():
    cases = [
        (2168, 1, [75240,43587,36504,8064], None,
         15540077389479828328288161592568536492994566687213830897277705867982963576172972115113883570806777876941400759602782868043483292987400,
         ["01","1","0","",""], [2,2], 0),
        (2168, 3, [12,76202,62053,83978], None,
         5192998710201849217533456548037136055612220711931613905811774664494366504620042748662676548472886755943215646632013031269138476342784,
         ["","","01","1","0"], [2,2], 0),
        (2172, 1, [6960,40755,103752,2616], [127920,40755,103752,123576],
         3695897220800957622686104645154759155634187307188685779898430435064619049001279383435256108109307944470279594083446614006249696571420634669310193318305800,
         ["0","01","01","1","0"], [3,3], 2),
        (2172, 3, [2880,77643,65088,120658], [2880,77643,186048,120658],
         1309498239412282764289717055188235340575167351842336419071871309738942311137163278152128853562597815498617244783483704955349943674538310393504223672145928,
         ["1","1","1","01","01"], [3,3], 2),
    ]
    keys = "pr d0 parent child root allowed ranks count".split()
    return dict(format="n3-persistence4-v1", baseline=BASELINE, source=list(PR),
                period=A, moduli=[OLD,NEW], axes=list(S), extra=list(EXTRA),
                sign_rows=["1111","1011","0110","1100","1011"], rank=4,
                cases=[dict(zip(keys,c)) for c in cases])


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def fields(o, keys):
    need(type(o) is dict and set(o)==set(keys.split()), "schema")


@cache
def literal():
    C,u = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
    n = 25000**2*49*39929*C
    r,v = divmod(25000**2*(3**113-7986363)+8*5**70+1,9)
    need(u==v==0 and C.bit_length()==832 and gcd(n,r)==1, "literal coefficients")
    need(n%512==64 and n%49==0 and r%8==1 and r%7==3, "literal seed")
    mid = 426470542843260637225950707197
    u,v = 10027833173,37227880075679
    small = (3,1627,*B[:3],17029,21031,3301,15643)
    need(all(prime(p) for p in small), "trial prime")
    for p,ds in ((u,(17029,21031)),(v,(3301,15643)),(mid,(u,v)),(P,(mid,))):
        F = prod(ds)
        need((p-1)%F==0 and F*F>p and pow(2,p-1,p)==1 and
             all(gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in ds), "Pocklington")
    need(r==3*1627*prod(B) and all(p%4==1 for p in B), "squarefree split support")
    return n,r


@cache
def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))


@cache
def maximal(m):
    h = B[0]**m-1
    sizes = [h.bit_length()]
    for p in B[1:]:
        h = gcd(h,pow(p,m,h)-1)
        sizes.append(h.bit_length())
    return h,sizes


def gf2(rows, width):
    pivots = {}
    conflict = False
    for mask,b in rows:
        need(0<=mask<1<<width and b in (0,1), "GF2 dimensions")
        while mask:
            pivot = mask.bit_length()-1
            if pivot not in pivots:
                pivots[pivot] = mask,b
                break
            v,c = pivots[pivot]
            mask,b = mask^v,b^c
        else:
            conflict |= bool(b)
    rank = len(pivots)
    return rank,rank+conflict,0 if conflict else 1<<(width-rank)


def ratio(row,m):
    return prod(pow(p,s*a,m) for p,s,a in zip(B,S,row))%m


def seed(t,d,e):
    return t%8==1 and t%7 in (3,5,6) and (d*t-e)%112==0


def F(n,d,e,t,m):
    return (4*n*t-(d*t-e)**2)%m


def vector(x, cap):
    need(type(x) is list and len(x)==4 and
         all(type(a) is int and 0<=a<cap for a in x), "canonical exponent vector")


def check(cert, quiet=False):
    fields(cert,"format baseline source period moduli axes extra sign_rows rank cases")
    need((cert["format"],cert["baseline"],cert["source"])==
         ("n3-persistence4-v1",BASELINE,list(PR)), "provenance")
    need(cert["axes"]==list(S) and all(type(x) is int for x in cert["axes"]),
         "signed ratio axes")
    need(cert["period"]==A, "unexpected parent period")
    n,r = literal()
    g,sizes = maximal(A)
    h,sizes2 = maximal(2*A)
    need(cert["moduli"]==[g,h], "maximal compatible moduli")
    extra = cert["extra"]
    need(type(extra) is list and all(type(p) is int and p>2 and prime(p) and
         gcd(g,p)==1 for p in extra) and len(extra)==len(set(extra)), "odd prime quotient")
    need(h==2*g*prod(extra) and g%1024==512, "exact doubling quotient")
    need(g%112==0 and all(pow(p,A,1024) in (1,513) for p in B), "seed/dyadic period")
    need(all(gcd(p,h)==1 for p in B), "ratio denominator unit")
    rows, masks = [], []
    for p in extra:
        powers = [pow(b,A,p) for b in B]
        need(all(v in (1,p-1) for v in powers), "doubling sign order")
        bits = [int(v==p-1) for v in powers]
        rows.append("".join(map(str,bits)))
        masks.append(sum(b<<j for j,b in enumerate(bits)))
    need(rows==cert["sign_rows"], "sign matrix mismatch")
    rank,_,_ = gf2(((a,0) for a in masks),4)
    need(rank==cert["rank"], "ambient rank mismatch")
    if not quiet:
        print(f"MODULI OK: anchor/GCD bit chains {sizes}, {sizes2}")
        print(f"QUOTIENT OK: 2 * {extra}; sign rows {rows}; ambient rank {rank}")
    seen = []
    need(type(cert["cases"]) is list, "cases")
    for c in cert["cases"]:
        fields(c,"pr d0 parent child root allowed ranks count")
        seen.append((c["pr"],c["d0"]))
        need(type(c["d0"]) is int and c["d0"] in (1,3), "residual allocation")
        d = 37*c["d0"]
        e = r//d
        need(d*e==r and gcd(d,e)==1, "coprime allocation")
        parent,child = c["parent"],c["child"]
        vector(parent,A)
        w = c["root"]
        need(type(w) is int and 0<=w<(g if child is None else h), "canonical root")
        tp = ratio(parent,g)
        need(seed(tp,d,e) and F(n,d,e,tp,g)==4*w*w%g, "parent seed/square")
        allowed = []
        for p in extra:
            t = ratio(parent,p)
            passed = []
            for i in (0,1):
                f = F(n,d,e,(-1)**i*t,p)
                if f==0 or pow(f,(p-1)//2,p)==1:
                    passed.append(str(i))
            allowed.append("".join(passed))
        need(allowed==c["allowed"], "allowed signs mismatch")
        a,b,count = gf2(((mask,int(v)) for mask,v in zip(masks,allowed) if len(v)==1),4)
        if "" in allowed:
            count = 0
        need([a,b]==c["ranks"] and count==c["count"], "forced rank/count mismatch")
        if child is None:
            need(c["pr"]==2168 and count==0, "dead fibre")
        else:
            need(c["pr"]==2172 and count>0, "persisting fibre")
            vector(child,2*A)
            need(all(x% A==y for x,y in zip(child,parent)), "child projection")
            bits = sum((x//A)<<j for j,x in enumerate(child))
            need(all(str((mask&bits).bit_count()%2) in v for mask,v in zip(masks,allowed)),
                 "child violates lift signs")
            t = ratio(child,h)
            need(seed(t,d,e) and F(n,d,e,t,1024) in (0,256), "child seed/dyadic")
            need(F(n,d,e,t,h)==4*w*w%h, "child square witness")
        if not quiet:
            print(f"PR {c['pr']} d0={c['d0']}: signs={allowed}, ranks={a,b}, children={count}")
    need(seen==[(2168,1),(2168,3),(2172,1),(2172,3)], "suite scope")


def reconstruct(f, modulus):
    """Independent witness generation for the two known children, never used by check."""
    left, done, root = modulus, 1, 0
    for p in range(2,max(EXTRA)+1):
        m = 1
        while left%p==0:
            left //= p
            m *= p
        if m==1:
            continue
        value = f%m
        local = next((v for v in range(m) if 4*v*v%m==value),None)
        need(local is not None, "local CRT witness")
        root += done*((local-root)*pow(done,-1,m)%m)
        done *= m
        if left==1:
            break
    need(left==1 and done==modulus and 4*root*root%modulus==f,"complete CRT recovery")
    return root


def tests():
    def reject(label, edit, expected):
        c = deepcopy(fixture())
        edit(c)
        try:
            check(c,quiet=True)
        except ValueError as e:
            need(expected in str(e), f"{label}: wrong rejection {e}")
            print("REJECT OK",label)
        else:
            raise ValueError("accepted mutation: "+label)
    reject("proper divisor of G",lambda c:c["moduli"].__setitem__(0,OLD//11),"maximal")
    reject("proper divisor of G2",lambda c:c["moduli"].__setitem__(1,NEW//257),"maximal")
    reject("omitted quotient prime",lambda c:c["extra"].pop(),"quotient")
    reject("wrong ambient rank",lambda c:c.__setitem__("rank",3),"rank mismatch")
    reject("altered repeated sign row",lambda c:c["sign_rows"].__setitem__(4,"1010"),"sign matrix")
    reject("wrong signed axis",lambda c:c["axes"].__setitem__(1,1),"signed ratio axes")
    reject("wrong allowed sign",lambda c:c["cases"][2]["allowed"].__setitem__(4,"1"),"allowed signs")
    reject("wrong forced rank",lambda c:c["cases"][2]["ranks"].__setitem__(0,4),"rank/count")
    reject("bad child lift",lambda c:c["cases"][2]["child"].__setitem__(1,40755+A),"lift signs")
    for i,v in enumerate(POSTED,2):
        reject(f"posted raw root #{i-1}",lambda c:c["cases"][i].__setitem__("root",v),
               "parent seed/square")
    n,r = literal()
    for c in fixture()["cases"][2:]:
        d = 37*c["d0"]
        f = F(n,d,r//d,ratio(c["child"],NEW),NEW)
        need(reconstruct(f,NEW)==c["root"],"independent CRT root")
    print("CRT OK: both repaired roots reconstructed separately")
    need(gf2(((13,0),(13,1)),4)==(1,2,0),"duplicate row conflict")
    large = [(1<<i, i%2) for i in range(127)]
    need(gf2(large,128)==(127,127,2)
         and gf2(large+[(1,1)],128)==(127,128,0),"wide solver")
    print("GF2 OK: repeated-row conflict and 128 coordinates, no bit-vector enumeration")


def unique(pairs):
    d = dict(pairs)
    need(len(pairs)==len(d),"duplicate JSON key")
    return d


def main():
    p = argparse.ArgumentParser()
    p.add_argument("certificate",nargs="?",type=Path)
    p.add_argument("--emit",action="store_true")
    p.add_argument("--self-test",action="store_true")
    a = p.parse_args()
    if a.emit:
        print(json.dumps(fixture(),indent=2))
        return
    c = fixture() if a.certificate is None else json.loads(
        a.certificate.read_text(),object_pairs_hook=unique)
    check(c)
    if a.self_test:
        tests()


if __name__ == "__main__":
    try:
        main()
    except (ValueError,TypeError,KeyError,OSError) as e:
        print("REJECT",e,file=sys.stderr)
        sys.exit(1)
