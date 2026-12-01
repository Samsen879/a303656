"""Exact signed modular-ratio verifier. Python 3.10+, standard library only."""
import argparse
import json
import sys
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

BASELINE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
SEED = 112
P = 114399845016951322909879911366867541743002035181
Q = 67362697
SPLIT = {37, 41, Q, P}


class Reject(ValueError):
    pass


def require(test, detail):
    if not test:
        raise Reject(detail)


def obj(value, fields):
    require(type(value) is dict and value.keys() == set(fields.split()),
            f"expected exactly these fields: {fields}")
    return value


def integer(value, lo=0):
    require(type(value) is int and value >= lo, f"expected integer >= {lo}")
    return value


def items(value):
    require(type(value) is list, "expected list")
    return value


def ints(value, lo=0):
    return tuple(integer(x, lo) for x in items(value))


def sha(value):
    require(type(value) is str and len(value) == 40
            and all(c in "0123456789abcdef" for c in value), "invalid source commit")


def no_duplicates(pairs):
    out = dict(pairs)
    require(len(out) == len(pairs), "duplicate JSON key")
    return out


def literal():
    C, remainder = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929)
    n = 25000**2 * 49 * 39929 * C
    r, rem2 = divmod(25000**2 * (3**113 - 7986363) + 8*5**70 + 1, 9)
    require(remainder == rem2 == 0 and C > 0 and C.bit_length() == 832, "literal coefficients")
    require(gcd(n,r) == 1 and n%128 == 64 and n%49 == 0
            and r%8 == 1 and r%7 == 3, "literal seed prerequisites")
    return n,r


def check_primes(factors, proofs, r):
    require(len(factors) == len(set(factors)) and prod(factors) == r, "squarefree factorization of r")
    certs = {}
    for proof in items(proofs):
        obj(proof, "n a factors")
        n,a = integer(proof["n"],2),integer(proof["a"],2)
        fs = ints(proof["factors"],2)
        require(n not in certs and fs and all(f<n for f in fs)
                and len(fs)==len(set(fs)), "invalid Pocklington dependencies")
        certs[n] = a,fs

    @lru_cache(maxsize=None)
    def prove(n):
        if n not in certs:
            require(n<=100_000_000, f"missing large-prime certificate for {n}")
            require(all(n%d for d in range(2,isqrt(n)+1)), f"composite factor {n}")
            return
        a,fs = certs[n]
        for f in fs:
            prove(f)
        F = prod(fs)
        require((n-1)%F == 0 and F*F>n and pow(a,n-1,n)==1
                and all(gcd(pow(a,(n-1)//f,n)-1,n)==1 for f in fs),
                f"Pocklington certificate for {n}")

    for n in (*factors,*certs):
        prove(n)


def divisors(factors):
    ds = [1]
    for f in factors:
        ds += [f*d for d in ds]
    return set(ds)


def assumptions(c, fs, r):
    obj(c, "id source bases mode symmetry allocations seed_period seed_count stages")
    require(type(c["id"]) is str and c["id"], "empty case id")
    sha(c["source"])
    bases = ints(c["bases"],2)
    require(len(set(bases)) == len(bases) and set(bases) <= set(fs)
            and all(p%4==1 for p in bases), "bases must be distinct split divisors of r")
    mode, sym = c["mode"], c["symmetry"]
    require(sym in ("none","swap-u"), "unsupported side symmetry")
    complement = tuple(f for f in fs if f not in bases)
    d0s = divisors(complement)
    if mode == "opposite-pair":
        require(len(bases)==2, "opposite-pair requires two bases")
        group = bases
        actual = {(bases[0]*d, bases[1]*(prod(complement)//d)) for d in d0s}
        expected = {d for d,e in actual}
    else:
        require(mode=="signed" and len(bases)==3, "signed requires three bases")
        group = (bases[0],-bases[1],-bases[2])
        residual = prod(complement)
        expected = {d for d in d0s if sym=="none" or d<=residual//d}
        actual = {(bases[0]*d,r//(bases[0]*d)) for d in expected}
    supplied = ints(c["allocations"],1)
    require(len(supplied)==len(expected) and set(supplied)==expected,
            "allocation domain incomplete or inconsistent with side symmetry")
    require(all(d*e==r and gcd(d,e)==1 for d,e in actual), "noncoprime allocation")
    p = integer(c["seed_period"],1)
    integer(c["seed_count"])
    require(all(gcd(b,SEED)==1 for b in bases), "seed denominator is not invertible")
    require(all(pow(b,p,SEED)==1 for b in bases), "invalid seed period")
    stages = items(c["stages"])
    require(bool(stages), "missing stages")
    for stage in stages:
        obj(stage, "period moduli count lifts")
        period = integer(stage["period"],1)
        require(period%p==0, "period chain is not divisible")
        offsets = ints(stage["lifts"])
        # A missing or duplicate offset cannot represent a complete Cartesian lift.
        require(len(offsets)==period//p and all(j==v for j,v in enumerate(offsets)),
                "missing or invalid lift offsets")
        moduli = ints(stage["moduli"],2)
        require(moduli and len(moduli)==len(set(moduli)), "empty or duplicate stage moduli")
        integer(stage["count"])
        for m in moduli:
            require(all(gcd(b,m)==1 for b in bases), f"nonunit denominator/base at modulus {m}")
            require(all(pow(b,period,m)==1 for b in bases), f"invalid period {period} at modulus {m}")
        p = period
    require(stages[-1]["count"]==0, "certificate does not claim final emptiness")
    return group,sorted(actual)


def gen(base,m):
    return base % m if base>0 else pow(-base,-1,m)


def table(base,modulus,period):
    g = gen(base,modulus)
    vals = [1]
    v = g
    while v!=1:
        vals.append(v)
        v = v*g%modulus
    # Preflight proved this closure, including for a reciprocal generator.
    require(period%len(vals)==0, "inconsistent orbit")
    return vals*(period//len(vals))


def seed_ok(group,d,e,row):
    x = [pow(gen(b,SEED),a,SEED) for b,a in zip(group,row)]
    if len(group)==2:
        t,delta = x[0]*x[1],d*x[0]-e*x[1]
    else:
        t = prod(x)
        delta = d*t-e
    return t%8==1 and t%7 in (3,5,6) and delta%SEED==0


@lru_cache(maxsize=None)
def squares(m):
    return frozenset(4*v*v%m for v in range(m))


def pair_lift(rows,d,e,n,old,offsets,tables):
    tests = [(m,a,b,4*n%m,d%m,e%m,squares(m)) for m,(a,b) in tables]
    out = []
    for a0,b0 in rows:
        for da,db in product(offsets,repeat=2):
            i,j = a0+old*da,b0+old*db
            for m,a,b,nn,dd,ee,sq in tests:
                x,y = a[i],b[j]
                if (nn*x*y-(dd*x-ee*y)**2)%m not in sq:
                    break
            else:
                out.append((i,j))
    return out


def last_columns(group,d,e,n,old,offsets,tables):
    """Index permissible t by pulling square residues back along the last orbit."""
    tests = []
    for m,(a,b,c) in tables:
        sq,nn,dd,ee = squares(m),4*n%m,d%m,e%m
        good = [t for t in range(m) if (nn*t-(dd*t-ee)**2)%m in sq]
        columns = [0]*m
        for j in offsets:
            # Each completed t=w gives the unique prefix w*(g3^shift)^-1.
            inv = pow(gen(group[2],m),-old*j,m)
            flag = 1<<j
            for w in good:
                columns[w*inv%m] |= flag
        tests.append((m,a,b,c,columns,len(good)))
    return sorted(tests,key=lambda a:1_000_000*a[-1]//a[0])


def triple_lift(rows,group,d,e,n,old,offsets,tables):
    tests = last_columns(group,d,e,n,old,offsets,tables)
    jumps = [old*x for x in offsets]
    out = []
    m,a,b,c,col,_ = tests[0]
    for i0,j0,k in rows:
        c0 = c[k]
        for da in jumps:
            i = i0+da
            ac = a[i]*c0%m
            for db in jumps:
                j = j0+db
                keep = col[ac*b[j]%m]
                if not keep:
                    continue
                for mm,aa,bb,cc,cols,_ in tests[1:]:
                    keep &= cols[aa[i]*bb[j]*cc[k]%mm]
                    if not keep:
                        break
                while keep:
                    bit = keep & -keep
                    out.append((i,j,k+old*(bit.bit_length()-1)))
                    keep -= bit
    return out


def cover(c,group,allocations,n):
    old = c["seed_period"]
    domains = [(d,e,[v for v in product(range(old),repeat=len(group))
                    if seed_ok(group,d,e,v)]) for d,e in allocations]
    history = [sum(len(v) for _,_,v in domains)]
    require(history[-1]==c["seed_count"], f"seed count {history[-1]} != {c['seed_count']}")
    for step in c["stages"]:
        period = step["period"]
        tables = [(m,tuple(table(b,m,period) for b in group)) for m in step["moduli"]]
        offsets = step["lifts"]
        for i,(d,e,rows) in enumerate(domains):
            if rows:
                out = pair_lift(rows,d,e,n,old,offsets,tables) if len(group)==2 else (
                    triple_lift(rows,group,d,e,n,old,offsets,tables))
                domains[i] = d,e,out
        count = sum(len(v) for _,_,v in domains)
        require(count==step["count"], f"period {period}: count {count} != {step['count']}")
        history.append(count)
        old = period
    require(history[-1]==0, "nonempty final domain")
    return history


def persistent(o,n,r,fs):
    obj(o,"id source bases period allocation exponents modulus root")
    sha(o["source"])
    bs = ints(o["bases"],2)
    require(len(bs)==2 and len(set(bs))==2 and set(bs)<=set(fs), "bad obstruction bases")
    p,q = bs
    M,d,G,v = (integer(o[k],1 if k!="root" else 0) for k in
              ("period","allocation","modulus","root"))
    row = ints(o["exponents"])
    require(len(row)==2 and max(row)<M and r%d==0 and d%p==0 and d%q!=0
            and gcd(d,r//d)==1,"bad obstruction coordinates")
    require(all(pow(b,M,SEED)==1 for b in bs)
            and seed_ok(bs,d,r//d,row), "bad obstruction seed")
    A = p**M-1
    require(G==gcd(A,pow(q,M,A)-1), "obstruction maximal modulus")
    x,y = (pow(b,a,G) for b,a in zip(bs,row))
    require((4*n*x*y-(d*x-(r//d)*y)**2-4*v*v)%G==0, "obstruction square witness")


def suite(cases, obs):
    pairs = {
        "37-41": (37,41,7560), "37-q": (37,Q,360), "37-P": (37,P,5040),
        "41-P": (41,P,5040), "q-P": (Q,P,120), "41-q": (41,Q,2520),
        "37-P-common": (37,P,7560), "41-P-common": (41,P,7560),
    }
    expected = {"2158-"+k: ((p,q),"opposite-pair","swap-u",M)
                for k,(p,q,M) in pairs.items()}
    expected["2161-small"] = ((37,41,Q),"signed","none",151200)
    for names,bs in (("37-41-P",(37,41,P)),("37-q-P",(37,Q,P)),("41-q-P",(41,Q,P))):
        expected["2162-"+names] = (bs,"signed","swap-u",120960)
    observed = {c["id"]:(tuple(c["bases"]),c["mode"],c["symmetry"],c["stages"][-1]["period"])
                for c in cases}
    refs = {"2158": "076f8b201992910ffa1c3770bac71027b09fbcbe",
            "2161": "83a810294322e36348f5d3bcad016bd88f8e7895",
            "2162": "14e4bfb524dd3d4adcbcfc128ab9618fdee1a059"}
    require(observed==expected and [o["id"] for o in obs]==["2158-period-5040"]
            and (obs[0]["bases"],obs[0]["period"],obs[0]["allocation"],obs[0]["exponents"])
                == ([37,41],5040,2492419789,[4796,2387])
            and all(c["source"]==refs[c["id"][:4]] for c in (*cases,*obs)),
            "incomplete or altered sample-suite scope")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate",type=Path)
    parser.add_argument("--suite",action="store_true",help="require all 12 N3 sample covers")
    parser.add_argument("--case",help="replay a single cover after full preflight")
    args = parser.parse_args()
    require(not (args.suite and args.case), "--suite requires replaying all cases")
    data = json.loads(args.certificate.read_text(), object_pairs_hook=no_duplicates)
    obj(data,"format baseline model factors pocklington cases obstructions")
    require((data["format"],data["baseline"],data["model"])==
            ("n3-signed-ratio-cover-v1",BASELINE,"literal-n3"), "format/model/baseline mismatch")
    n,r = literal()
    fs = ints(data["factors"],2)
    check_primes(fs,data["pocklington"],r)
    require({f for f in fs if f%4==1}==SPLIT, "split support mismatch")
    cases = items(data["cases"])
    require(cases,"empty case list")
    specs = []
    ids = set()
    for c in cases:
        try:
            spec = assumptions(c,fs,r)
        except Reject as exc:
            raise Reject(f"{c.get('id','case') if isinstance(c,dict) else 'case'}: {exc}") from exc
        require(c["id"] not in ids,"duplicate case id")
        ids.add(c["id"])
        specs.append(spec)
    witnesses = items(data["obstructions"])
    for o in witnesses:
        persistent(o,n,r,fs)
    if args.suite:
        suite(cases,witnesses)
    if args.case is not None:
        require(args.case in ids,"unknown --case")
    print(f"ASSUMPTIONS OK: literal seed, exact prime factorization, allocations, units and periods for {len(cases)} covers",flush=True)
    if witnesses:
        print(f"PERSISTENT WITNESSES OK: {len(witnesses)}",flush=True)
    for c,(group,allocations) in zip(cases,specs):
        if args.case is not None and c["id"]!=args.case:
            continue
        try:
            counts = cover(c,group,allocations,n)
        except Reject as exc:
            raise Reject(f"{c['id']}: {exc}") from exc
        print(f"COVER OK {c['id']} {c['mode']} {c['symmetry']} "
              f"bases={c['bases']} period={c['stages'][-1]['period']} counts={counts}",flush=True)


if __name__=="__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(f"REJECT {exc}", file=sys.stderr)
        sys.exit(1)
