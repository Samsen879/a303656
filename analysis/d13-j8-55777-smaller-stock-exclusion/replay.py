#!/usr/bin/env python3
"""Exact small-factor projection and cold retiling for fixed-U D13 (8,55777,1)."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path
from subprocess import run

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TILE = 65536
M = 279072
BASE_PINS = {
    "replay.py": "5bc668644af81808b1698fd9936916c53a10be50a081d069837c194f85a4f740",
    "receipt.json": "b985f44fa2c1de17d9f3027c37fdd3b5efdaac59bd9e98c1eaf364a0282be63c",
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def canonical(x):
    return (dumps(x, sort_keys=True, separators=(",", ":")) + "\n").encode()


def ceil(a, b):
    return -(-a // b)


def first(lo, r, d):
    return lo + (r - lo) % d


def crt(a, m, b, n):
    common = gcd(m, n)
    if (b - a) % common:
        return None
    step = lcm(m, n)
    out = a + m * (((b-a)//common * pow(m//common, -1, n//common)) % (n//common))
    return out % step, step


def native(inputs, receiver):
    base = ROOT / "D13_qp3_j8_55777_cap"
    for name, pin in BASE_PINS.items():
        need(digest((base / name).read_bytes()) == pin, "altered predecessor " + name)
    cap = loads((base / "receipt.json").read_bytes())
    base_module = run_path(str(base / "replay.py"))
    need(canonical(base_module["replay"](inputs, receiver)) == canonical(cap), "capacity replay disagreement")
    geo = run_path(str(inputs / "scope-replay.py"))
    g, H, N, A, sigma, tags = run_path(str(receiver))["receiver"](inputs, geo)
    stocks = {i: int(v, 16) for i, v in loads((inputs / "stocks.json").read_bytes())}
    E = cap["denominator"]
    need(tags == [1694572635,337744603] and N % E == 0 and
         (N//E) % prod(stocks[i] for i in (29,32,33)) == 0,
         "original stock ownership lost")
    return cap, stocks, (g, H, N, A, sigma)


def build_plan(cap, stocks):
    work = []
    floor = cap["residual_floor"]
    need(cap["key"] == [55777,1] and cap["phase"] == 8 and cap["tag"] == 1694572635,
         "wrong scope")
    need(cap["original_u_inclusive"][1] // floor < floor**2,
         "a composite dividing stock might span the two slots")
    for f in cap["families"]:
        smaller, larger = tuple(f["smaller"]), tuple(f["larger"])
        for row in f["small_lanes"]:
            a, p0, upper, delta = (row[k] for k in ("residue","min_factor","high","delta"))
            count = row["at_least_cumulative_cap"][0]
            need(p0 == first(floor,a,M) and count > 0 and 0 < delta <= M,
                 "wrong smaller-factor lower bound")
            pmax = p0 + M*(count-1)
            need(pmax*(pmax+delta) <= upper < (pmax+M)*(pmax+M+delta),
                 "wrong smaller-factor upper bound")
            bands = [r for r in cap["live_bands"] if r["r"] in row["partner_bands"]]
            need(len(bands) == len(row["partner_bands"]) and
                 set(row["partner_bands"]) == {r["r"] for r in cap["live_bands"]
                                                if a % (17 if smaller==(33,) else 19)
                                                == r["r17" if smaller==(33,) else "r19"]},
                 "incomplete partner-band map")
            stock = prod(stocks[b] for b in smaller)
            work.append(dict(id=len(work), residue=a, first=p0, last=pmax, count=count,
                             smaller=smaller, larger=larger, bands=bands, modulus=stock))
    need(len(work)==18 and len({w["residue"] for w in work})==18 and
         sum(w["count"] for w in work)==82993696, "unexpected native plan")
    return work


def stock_owners(n, family, stocks):
    return [b for b in family if stocks[b] % n == 0]


def partner(cap, w, p):
    period = cap["pair_phase_step"]
    residue = cap["pair_phase_residue"]
    modulus = 16416 if w["larger"]==(33,) else 14688
    joint = crt(residue*pow(p,-1,period)%period,period,1,modulus)
    if joint is None:
        return []
    r,step = joint
    bands = {b["r"]:b for b in w["bands"]}
    lo = max(p+1,ceil(min(b["first"] for b in bands.values()),p))
    hi = max(b["last"] for b in bands.values())//p
    out = []
    for q in range(first(lo,r,step),hi+1,step):
        u = p*q
        band = bands.get(u%323)
        if band and band["first"] <= u <= band["last"]:
            out.append((p,q,band["r"]))
    return sorted(out)


def partner_by_band(cap, w, p):
    # Solve the full product class in each physical band independently.
    D = cap["signed_band_step"]
    inv = pow(p,-1,D)
    modulus = 16416 if w["larger"]==(33,) else 14688
    need(D%modulus==0, "independent band CRT omitted an order factor")
    out = []
    for b in w["bands"]:
        L,U = b["first"],b["last"]
        q0 = inv*L%D
        if q0 % modulus != 1:
            continue
        lo,hi = max(ceil(L,p),p+1), U//p
        for q in range(first(lo,q0,D),hi+1,D):
            out.append((p,q,b["r"]))
    return sorted(out)


def engine_records(exe, w, lo, hi, mode):
    mod = w["modulus"]
    request = f'{mod:x} {w["first"]} {M} {w["count"]} {lo} {hi}\n'
    reply = run([str(exe),mode],input=request,encoding="ascii",capture_output=True,
                check=True,timeout=45).stdout
    return reply


def scan(w, exe, lo, hi, stock):
    raw1 = engine_records(exe,w,lo,hi,"forward")
    raw2 = engine_records(exe,w,lo,hi,"retile")
    need(raw1==raw2, "cold parity product or hit recovery mismatch")
    common_product = 1
    cursor = lo
    leaves = []
    shortened = None
    for line in raw1.splitlines():
        a,b,p0,p1,phex,ghex,*hits = line.split()
        a,b,p0,p1 = map(int,(a,b,p0,p1))
        p,common = int(phex,16),int(ghex,16)
        need(a==cursor and b==min(a+TILE,hi) and
             p0==w["first"]+a*M and p1==w["first"]+(b-1)*M and
             0<=p<w["modulus"] and gcd(p,w["modulus"])==common,
             "tile gap or invalid end or gcd")
        if b-a<TILE:
            shortened = [a,b,p0,p1,(b-a+1)//2,(b-a)//2]
        hits = list(map(int,hits))
        need(hits==sorted(set(hits)) and all(p0<=v<=p1 and (v-p0)%M==0 and
              stock_owners(v,w["smaller"],stock) for v in hits),"invalid recovered leaves")
        leaves.extend(hits)
        common_product = common_product*p%w["modulus"]
        cursor = b
    need(cursor==hi, "incomplete lane receipt")
    return dict(id=w["id"], span=[lo,hi], terms=hi-lo, count_tiles=ceil(hi-lo,TILE),
                product_hex=format(common_product,"x"), gcd_hex=format(gcd(common_product,w["modulus"]),"x"),
                stream_sha256=digest(raw1.encode("ascii")), hits=leaves,
                individual_stock_gcds={b:format(gcd(common_product,stock[b]),"x") for b in w["smaller"]},
                shortened=shortened)


def literal(e, values):
    g,H,N,A,sigma = values
    k,rem = divmod(N,e)
    if rem:
        return dict(e=e,N_mod_e=rem)
    d,t = H*e,g*k
    T = t-13*d
    radicands = [sigma-T*T,sigma+52*A-T*T]
    roots = [isqrt(v) if v>=0 else None for v in radicands]
    squares = [v is not None and v*v==r for v,r in zip(roots,radicands)]
    checked = dict(e=e,N_mod_e=0,k_hex=format(k,"x"),T_hex=format(T,"x"),
                   radicands_hex=[format(v,"x") for v in radicands], exact_squares=squares)
    if all(squares):
        L, upper = -roots[0], roots[1]
        a, a_rem = divmod(upper-L,26)
        b, b_rem = divmod(upper+L,2)
        checked["signed_axes"] = dict(L_hex=format(L,"x"), M_hex=format(upper,"x"),
                                      t_hex=format(t,"x"), d_hex=format(d,"x"),
                                      a_hex=format(a,"x"), b_hex=format(b,"x"),
                                      signed_minus_integral=(a_rem==b_rem==0 and a*b==A),
                                      negative_L=L<0)
    return checked


def exact_pairs(cap,w,hits,stock,values):
    out = []
    N = values[2]
    E = cap["denominator"]
    EL,EU = cap["original_e_inclusive"]
    lookup = {b["r"]:b for b in w["bands"]}
    for p in hits:
        pairs = partner(cap,w,p)
        need(pairs==partner_by_band(cap,w,p),"full-band partner disagreement")
        a = stock_owners(p,w["smaller"],stock)
        need(len(a)==1,"small factor missing unique stock owner")
        for _,q,state in pairs:
            u = p*q
            b = lookup[state]
            e = E*u
            need(b["first"]<=u<=b["last"] and EL<=e<=EU and p<q and
                 u%cap["signed_band_step"]==b["first"]%cap["signed_band_step"],
                 "lost literal signed endpoint")
            q_own = stock_owners(q,w["larger"],stock)
            r = dict(p=p,q=q,band=state,e=e,smaller_owner=a[0],larger_owners=q_own,
                     larger_gcds={block:gcd(q,stock[block]) for block in w["larger"]},
                     N_mod_e=N%e)
            if q_own:
                need(len(q_own)==1 and N%e==0,"stock hit lost literal division")
            if N%e==0:
                r["literal"]=literal(e,values)
            out.append(r)
    return out


def controls(cap, work, stocks, values, exe):
    N = values[2]
    old = cap["old_nondivisor_control"]
    need(N%old["e"]==old["N_mod_e"]!=0,"wrong original nondivisor")
    slices = []
    for w,lo,hi in [(work[4],0,257),(work[-1],work[-1]["count"]-257,work[-1]["count"])]:
        report = scan(w,exe,lo,hi,stocks)
        factors = range(w["first"]+M*lo,w["first"]+M*hi,M)
        value = prod(factors)%w["modulus"]
        need(report["hits"]==[p for p in factors if stock_owners(p,w["smaller"],stocks)] and
             int(report["product_hex"],16)==value,"native scalar slice disagrees")
        numeric = []
        for p in factors:
            x = partner(cap,w,p)
            need(x==partner_by_band(cap,w,p),"native short paired geometry disagreement")
            numeric.extend(x)
        slices.append(dict(lane=w["id"],span=[lo,hi],pairs=len(numeric),
                           pair_sha256=digest(canonical(numeric)),stock_hits=report["hits"],
                           tile_sha256=report["stream_sha256"]))
    for c in cap["integer_pair_controls"]:
        w = next(w for w in work if c["smaller_block"] in w["smaller"] and
                 w["residue"]==c["p"]%M)
        target = (c["p"],c["q"],c["r"])
        need(target in partner(cap,w,c["p"]) and target in partner_by_band(cap,w,c["p"]) and
             check_nondivisor(c,cap,N),"nondivisor not recovered by both band paths")
    return dict(native_slices=slices,original_nondivisor=old,
                pair_nondivisors=cap["integer_pair_controls"])


def check_nondivisor(c,cap,N):
    return c["e"]==c["p"]*c["q"]*cap["denominator"] and N%c["e"]==c["N_mod_e"]!=0


def fold(work, records):
    byid={w["id"]:w for w in work}
    sealed={}
    for r in records:
        i=r["id"]
        need(i in byid and i not in sealed,"unknown or duplicate lane")
        w=byid[i]
        cut=TILE*((w["count"]-1)//TILE)
        n=w["count"]-cut
        need(r["span"]==[0,w["count"]] and r["terms"]==w["count"] and
             r["count_tiles"]==ceil(w["count"],TILE) and 0<n<TILE and
             r["shortened"]==[cut,w["count"],w["first"]+M*cut,w["last"],(n+1)//2,n//2],
             "incomplete lane or wrong final shortened tile")
        sealed[i]=r
    gaps=[[i,0,w["count"]] for i,w in byid.items() if i not in sealed]
    totals=[sum(r["terms"] for r in sealed.values()),sum(r["count_tiles"] for r in sealed.values())]
    live=[pair for r in sealed.values() for pair in r["pairs"] if pair["N_mod_e"]==0]
    # If a true divisor passes both square tests, keep the key open for signed replay.
    excluded=None if gaps else all(not all(r["literal"]["exact_squares"]) for r in live)
    return dict(gaps=gaps, terms=totals[0],tiles=totals[1], literal_divisors=len(live),excluded=excluded)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates"/"replay.py")
    p.add_argument("--engine",type=Path,default=HERE/"products")
    p.add_argument("--lane",type=int,action="append")
    p.add_argument("--compare",type=Path)
    p.add_argument("--progress",action="store_true")
    a=p.parse_args()
    cap,stocks,values=native(a.inputs,a.receiver)
    work=build_plan(cap,stocks)
    ids={w["id"] for w in work}
    requested=sorted(ids if a.lane is None else a.lane)
    need(len(requested)==len(set(requested)) and set(requested)<=ids,"invalid lane list")
    exe=a.engine.resolve()
    tests=controls(cap,work,stocks,values,exe)
    records=[]
    for w in work:
        i=w["id"]
        if i not in requested:
            continue
        r=scan(w,exe,0,w["count"],stocks)
        r.update(smaller=w["smaller"],larger=w["larger"],residue=w["residue"],
                 pairs=exact_pairs(cap,w,r["hits"],stocks,values))
        if a.progress:
            from sys import stderr
            print("sealed lane",i,"addresses",r["terms"],"hits",r["hits"],file=stderr,flush=True)
        records.append(r)
    result=fold(work,records)
    omission=fold(work,records[:-1])
    need(omission["excluded"] is None,"omitting last lane failed to open scope")
    if result["excluded"] is not None:
        try:
            fold(work,records+[records[-1]])
        except ValueError:
            pass
        else:
            raise ValueError("duplicate lane control accepted")
    out=canonical(dict(key=cap["key"],phase=cap["phase"],tag=cap["tag"],denominator=cap["denominator"],
                       original_e_inclusive=cap["original_e_inclusive"],
                       stock_sha256=digest((a.inputs/"stocks.json").read_bytes()),tile=TILE,
                       controls=tests,lanes=records,fold=result,omission=omission))
    if a.compare:
        need(out==a.compare.read_bytes(),"cold receipt bytes differ")
    print(out.decode("ascii"),end="")


if __name__=="__main__":
    main()
