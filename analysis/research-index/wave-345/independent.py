"""Independent finite controls for the two mod-3 results and the j11 ledger."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "sources"
PRIOR = SOURCE / "wave-344" / "sources"
BATCH = SOURCE / "2771"
F = 44207255603145529268429377537
LOW = 6052340913597920775225260228174851431103096879347420921089
HIGH = 6182504721181719864649965336131991909024182184542026695705
MODULI = (1, 17)


def sha(raw):
    return sha256(raw).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def packed(obj):
    return (json.dumps(obj, separators=(",", ":"), sort_keys=True) + "\n").encode()


def reps(k):
    if k < 0:
        return []
    out = []
    for a in range(isqrt(k // 2) + 1):
        b = isqrt(k - a*a)
        if a*a + b*b == k:
            out.append((a, b))
    return out


def orbit(u):
    return {(signs[0]*v[0], signs[1]*v[1])
            for signs in product((-1, 1), repeat=2) for v in (u, u[::-1])}


def chart(u,v):
    p = (u[0]-v[0]) % 2
    assert all((a + b) % 2 == p and (a - b) % 2 == p for a, b in zip(u,v))
    return p


def weighted_classes(H):
    e, k = 0, H
    while k % 3 == 0:
        e, k = e+1, k//3
    weights = Counter()
    for i in range(e+1):
        g = 3**i
        for a,b,c,d in product(range(3), repeat=4):
            if (a or b) and (a*d-b*c-H//g) % 3 == 0:
                weights[g*a%3,g*b%3,c,d] += Q(1,g)
    total = sum(weights.values())
    target = sum(Q(1,3**i) for i in range(e+1))
    assert total == 24*target
    if e:
        zero = weights.pop((0,0,0,0), 0)
        assert len(weights) == 32 and set(weights.values()) == {1}
        assert zero == 8*sum(Q(1,3**i) for i in range(1,e))
    else:
        assert len(weights) == 24 and set(weights.values()) == {1}
    return total


def odd_lift_bruteforce():
    # Independent residue sharing check on the vectors for the finite mod-9 case.
    mod, s, t = 9, 10, 28
    norms = Counter((x*x+y*y)%mod for x,y in product(range(mod),repeat=2))
    assert [sum(norms[(n-s)%mod]*norms[(n-t)%mod]
                for n in range(j,mod,3)) for j in range(3)] == [432,81,432]
    # The mod-9 zero-fiber density compares differently from a true stabilized level.
    levels = [(9,27,[11664,1944,11664]), (27,81,[314928,69984,314928])]
    for h,q,expected in levels:
        norms = Counter((x*x+y*y)%q for x,y in product(range(q),repeat=2))
        s,t = (10,28) if h==9 else (28,82)
        got = [sum(norms[(n-s)%q]*norms[(n-t)%q] for n in range(j,q,3)) for j in range(3)]
        assert got == expected, (h,got)
        print("lift from independent norm convolution",h,q,got)


def interval(left,right,s,t):
    ans = [[0]*3 for _ in range(2)]
    for n in range(max(left//1+1,t),right//1+1):
        for u,v in product(reps(n-s),reps(n-t)):
            ans[chart(u,v)][n%3] += 1
    return ans


def analytic_controls():
    odd_lift_bruteforce()
    assert len({(i,j) for i in range(4) for j in range(3) if 3**i+5**j==28}) == 2
    a,b=(1,4),(2,3)
    assert (sum(x*x for x in a),sum(x*x for x in b)) == (19-2,19-6)
    assert chart(a,b)==1
    c=Counter(chart(u,v) for u,v in product(orbit(a),orbit(b)))
    assert c == {0:32,1:32}
    print("n=19 canonical odd; signed even/odd",c[0],c[1])
    for X,s,t,expected in (
        (Q(107,4),10,28,[[0,0,0],[2,2,1]]),
        (Q(341,4),28,82,[[0,0,0],[6,2,4]]),
        (Q(107,4),8,28,[[3,2,2],[1,0,1]]),
    ):
        assert interval(X,2*X,s,t)==expected
        print("literal half-open window", X,2*X,s,t,expected)
    for h in (1,3,9,27,81,243,2,6,18,54,162,486):
        weighted_classes(h)
    for h in (9,27,81,243,18,54,162,486):
        e = 0
        u = h
        while u%3 == 0:
            u//=3
            e+=1
        se = sum(Q(1,3**i) for i in range(e+1))
        shares = (sum(Q(1,3**i) for i in range(e-1))/(9*se),Q(2,3)/se,Q(2,3)/se)
        assert sum(shares)==1
    # Two wedge factors compared with the unrestricted dyadic factor.
    for f in range(1,33):
        assert Q(3,32)*sum(Q(1,2**i) for i in range(f))+Q(1,16) == (2-Q(3,2**(f+1)))/8
    print("independent reduced-pivot weights and both canonical chart prefactors verified")


def native_ledger():
    rank = read(PRIOR/"2764"/"exact.json")
    prior = read(PRIOR/"2766"/"merged.json")
    selection = read(BATCH/"selection.json")
    compact = read(BATCH/"compact.json")
    plan = read(BATCH/"plan.json")
    by_key = {tuple(w["key"]):w for w in rank["windows"]}
    keys = set(by_key)
    assert len(keys)==74 and keys == {(s,sign) for s,_ in keys for sign in MODULI}
    empty = {k for k in keys if not by_key[k]["terminal_rank"]}
    earlier = {tuple(w["key"]) for w in rank["controls"] if w["complete_window"] and w["gcd"]=="1"}
    assert earlier=={(40801,1),(1326817,1)}
    for w in rank["controls"]:
        if tuple(w["key"]) in earlier and w["complete_window"]:
            assert w["index"] == [0,by_key[tuple(w["key"])]["native"][2]-1]
    four = {tuple(w["key"]) for w in prior["windows"] if w["status"]=="excluded" and w["whole_gcd"]=="1"}
    closed = {tuple(w["key"]) for w in compact["windows"] if w["status"]=="excluded" and w["whole_gcd"]=="1" and not w["missing"]}
    open_keys={(1,1),(1,17)}
    partitions=[empty,earlier,four,closed,open_keys]
    assert [len(part) for part in partitions]==[5,2,4,61,2]
    assert keys==set.union(*partitions) and sum(map(len,partitions))==len(keys)
    assert closed=={k for k in keys-empty-earlier-four if k[0]!=1}
    assert {tuple(w["key"]) for w in plan["windows"]}==closed
    assert set(map(tuple,selection["excluded_prior"]))==earlier|four
    assert sha((PRIOR/"2766"/"merged.json").read_bytes())==selection["prior_merge_sha256"]
    assert sha((BATCH/"compact.json").read_bytes())=="f4bb051e0eefd5d3c86e2f8ba0139124e2c707340a5b89ac042c6d641f23d38e"

    stock={i:int(h,16) for i,h in plan["stock"]}
    for i,order,n,commitment in rank["residual_blocks"]:
        m=stock[i]
        assert m.bit_length()==n and sha(f"{m:x}".encode())==commitment
        assert pow(3,order,m)==1
        for p in range(2,order+1):
            if order%p==0 and all(p%d for d in range(2,isqrt(p)+1)):
                assert gcd(pow(3,order//p,m)-1,m)==1
        assert gcd(m,prod(stock.values())//m)==1
    for w in plan["windows"]:
        key = tuple(w["key"])
        assert w==by_key[key]
        mult=F*key[0]
        a,b,n=w["native"]
        assert b==32*3**23 and mult*a%96==key[1]
        assert mult*(a-b)<LOW<=mult*a<=mult*(a+(n-1)*b)<=HIGH<mult*(a+n*b)
        cover=set(w["cover"]["blocks"])
        assert all(cover.intersection(edge) for edge in w["cover"]["edges"])
        assert prod(stock[z] for z in cover).bit_length()==w["cover"]["modulus_bits"]
        width=w["clip_width"]
        first=0
        for i in range(w["clips"]):
            lo=i*width
            hi=min(n,(i+1)*width)
            assert lo==first and 0<hi-lo<=2**39
            first=hi
        assert first==n

    tracked=set()
    for group in selection["jobs"]:
        group_keys=set(map(tuple,group["keys"]))
        assert not tracked.intersection(group_keys)
        tracked.update(group_keys)
        assert group["clips"]==sum(by_key[k]["clips"] for k in group_keys)
        assert group["prefix"]==sum(by_key[k]["visits"][0] for k in group_keys)
        assert group["terminal"]==sum(by_key[k]["terminal_rank"] for k in group_keys)
    assert tracked==closed
    assert compact["unique_clips"]==876==sum(w["clips"] for w in compact["windows"])
    assert sum(w["terminal"] for w in compact["windows"])==158240103
    counts=[sum(by_key[k]["terminal_rank"] for k in part) for part in partitions]
    assert counts==[0,107006,2974064,158240103,621746898]
    assert sum(counts)==783068071
    print("native partition", [len(part) for part in partitions], "terminal ranks",counts)
    print("open",sorted((k,by_key[k]["terminal_rank"]) for k in open_keys),
          "newly closed s=17", [by_key[17,s]["terminal_rank"] for s in MODULI])
    return plan, compact, stock


def independent_fold(spools):
    plan, compact, stock=native_ledger()
    blobs=defaultdict(dict)
    plan_hash=sha((BATCH/"plan.json").read_bytes())
    assert compact["plan_sha256"]==plan_hash
    for path in spools:
        for clip in path.glob("*.clip.json"):
            raw=clip.read_bytes()
            frame=json.loads(raw)
            rec=frame["receipt"]
            assert raw==packed(frame) and frame["receipt_sha256"]==sha(packed(rec))
            key=tuple(rec["key"])
            i=rec["clip"]
            assert rec["plan_sha256"]==plan_hash
            prior=blobs[key].setdefault(i,(raw,rec))
            assert prior[0]==raw
    assert set(blobs)=={tuple(r["key"]) for r in plan["windows"]}
    for row,reduced in zip(plan["windows"],compact["windows"],strict=True):
        key=tuple(row["key"])
        assert row["key"]==reduced["key"]
        clips=blobs[key]
        assert sorted(clips)==list(range(row["clips"]))
        a,b,n=row["native"]
        width=row["clip_width"]
        cov=row["cover"]
        modulus=prod(stock[i] for i in cov["blocks"])
        masks=defaultdict(lambda:[0,1])
        visits=[0]*4
        terminals=0
        commitment=[]
        for i,(raw,r) in sorted(clips.items()):
            lo,hi=i*width,min(n,(i+1)*width)-1
            assert r["index"]==[lo,hi] and r["u"]==[a+b*lo,a+b*hi]
            assert r["e"]==[F*key[0]*v for v in r["u"]] and LOW<=r["e"][0]<=r["e"][1]<=HIGH
            assert r["cover"]==cov["blocks"] and r["stream_bytes"]==r["terminal"]*9
            x,y=r["stream_sha256"]
            assert x==y
            x,y=r["atom_sha256"]
            assert x==y==sha(packed(r["atoms"]))
            terms=[]
            for tag,c,v in r["atoms"]:
                t=int(v,16)
                assert 0<=t<modulus and c>0
                masks[tag][0]+=c
                masks[tag][1]=masks[tag][1]*t%modulus
                terms.append(t)
            p=prod(terms)%modulus
            assert f"{p:x}"==r["product"] and f"{gcd(p,modulus):x}"==r["gcd"]
            assert sum(c for _,c,_ in r["atoms"])==r["terminal"]
            visits=[v+w for v,w in zip(visits,r["visits"],strict=True)]
            terminals+=r["terminal"]
            commitment.append([i,sha(raw),r["stream_sha256"][0]])
        assert visits==reduced["visits"]==row["visits"]
        assert terminals==row["terminal_rank"]==reduced["terminal"]
        assert {k:c for k,(c,_) in masks.items()}=={s:z for s,_,_,_,z in row["masks"] if z}
        p=prod(t for _,t in masks.values())%modulus
        g=gcd(p,modulus)
        exact=dict(key=list(key),cover=cov["blocks"],modulus_bits=modulus.bit_length(),
                   clips=len(clips),expected_clips=row["clips"],missing=[],visits=visits,
                   terminal=terminals,expected_terminal=row["terminal_rank"],complete=True,
                   status="excluded",whole_gcd=f"{g:x}",whole_product=f"{p:x}",
                   atoms=[[t,c,f"{v:x}"] for t,(c,v) in sorted(masks.items())],
                   clip_commitment_sha256=sha(packed(commitment)))
        assert g==1 and exact["clip_commitment_sha256"]==reduced["clip_sha256"]
        assert sha(packed(exact))==reduced["exact_record_sha256"]
    print("independent fold verified all 876 clip commitments, whole records and stock gcds")


if __name__=="__main__":
    if len(sys.argv)>1:
        independent_fold([Path(p) for p in sys.argv[1:]])
    else:
        analytic_controls()
        native_ledger()
