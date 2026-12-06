#!/usr/bin/env python3
"""Bounded replay for the two original j=9 signed 951473 keys."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

COMMIT = "ede7da1bda819f97ee223f54491f6be134cbf4a0"
PRIOR = "5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244"
PINS = {
    "scope-replay.py": "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "singleton-replay.py": "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "shortlist-replay.py": "67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19",
    "signed-route.json": "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
AXES = "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
CHAIN = (
    "D13_fixed_U_mixed_p2p3_low_complete.zip",
    "D13_fixed_U_interpolated_phases.zip",
    "D13_fixed_U_mixed_and_phase49.zip",
    "D13_fixed_U_residual_classes.zip",
    "D13_fixed_U_inverse_square_axis.zip",
    "D13_fixed_U_signed_height_phase.zip",
    "D13_fixed_U_weighted_complement.zip",
    "D13_fixed_U_192bit_order_factors.zip",
    "D13_fixed_U_primitive_divisor_gap.zip",
    "D13_fixed_U_common_order_bridge.zip",
    "D13_fixed_U_shallow_top_complement.zip",
)
S = 951473
SIGNS = (1, 17)
THREE = 3**19
STRIDE = 32 * 323 * THREE
CAP = 30000
EXPECTED = {1: (25121, 19960, 6812, 3091), 17: (25296, 20016, 6927, 3175)}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def canonical(value):
    return (dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read(path, pin):
    raw = path.read_bytes()
    require(digest(raw) == pin, f"wrong source bytes: {path.name}")
    return raw


def exact(a, b):
    quotient, remainder = divmod(a, b)
    require(remainder == 0, "nonintegral original quotient")
    return quotient


def phi3(order, prime_divisors):
    primes = tuple(prime_divisors(order))
    terms = [[3**(order//prod(ps))-1 for ps in combinations(primes, size)]
             for size in range(len(primes)+1)]
    return exact(prod(t for row in terms[::2] for t in row),
                 prod(t for row in terms[1::2] for t in row))


def ginorm(z):
    return z[0]**2 + z[1]**2


def product2(z, w):
    x, y = z
    a, b = w
    return (2*(x*a-y*b), 2*(x*b+y*a))


def receiver(root, scope):
    outer = root/"order-caps.zip"  # Scope authenticates the outer archive.
    with ZipFile(outer) as archive:
        raw = archive.read(CHAIN[0])
    for name in CHAIN[1:]:
        with ZipFile(BytesIO(raw)) as archive:
            raw = archive.read(name)
    with ZipFile(BytesIO(raw)) as archive:
        data = archive.read("axes.json")
    require(digest(data) == AXES, "wrong receiver axes")
    g, B = 3**22610, 3**92378
    A, plus = (B-g)//2, (B+g)//2
    phi = lambda j: phi3(j, scope["prime_divisors"])
    tags = []
    for f in loads(data):
        a = int(f["a_hex"], 16)
        d = f["q"] * 3**f["ell"] * prod(phi(j) for j in f["J"])
        b, t = exact(A,a), exact(plus,d)
        L,T = b-13*a,t-13*d
        x,y = exact(3*L+2*T,26),exact(3*T-2*L,26)
        z0,z1 = (x,y),(x+3*a,y-2*a)
        z2,z3 = (x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d)
        U = exact(169*(a*a+d*d)+b*b+t*t,26)
        tag = U % 2**32
        tags.append(tag)
        require(min(a,b,d,t)>0 and B<U<=isqrt(2*B*B+25)
                and (U%64,U%3)==(27,2)
                and digest(format(U,"x").encode())==f["expected_U_hex_sha256"],
                "anchor height, heads or identification")
        require([2*ginorm(z) for z in (z0,z1,z2,z3)]==[U-B,U-g,U+g,U+B],
                "anchor corner norms")
        minus, plus_norm = product2(z0,z3),product2(z1,z2)
        require((ginorm(minus),ginorm(plus_norm))==(U*U-B*B,U*U-g*g)
                and tuple(y-x for x,y in zip(minus,plus_norm))==(24*a*d,10*a*d),
                "anchor signed Gaussian norms")
        for i,k in enumerate((20748,45220,13260,184756,15708,20020,12540),1):
            for j,p in enumerate((73,1181,29,5501,53,956353,5301533),1):
                gap = (pow(U,2,p*p)-pow(3,k,p*p))%(p*p)
                require(gap!=0 and (gap%p==0)==bool((i&j).bit_count()%2), "anchor valuation")
            require(all(pow(U,2,p)!=pow(3,k,p) for p in (7,11,19,23,31,101399)),
                    "anchor inert condition")
        if tag == 1694572635:
            sigma = 26*(U-B)
    require(tags == [1694572635,337744603], "wrong original receiver order")
    H = phi(15504)*exact(phi(139536),5302369)
    N = exact(plus,g*H)
    return g,H,N,A,sigma,tags


def square_residues(m):
    return {x*x % m for x in range(m)}


def radicands(e, m, g, H, N, A, sigma):
    trace = (g*N*pow(e,-1,m)-13*H*e) % m
    return (sigma-trace*trace)%m, (sigma+52*A-trace*trace)%m


def unit_gate(E, p, native):
    """Use signed trace and independently clear its unit denominator."""
    g,H,N,A,sigma = native
    require(gcd(E,p)==1, "nonunit denominator sent to a unit gate")
    sq = square_residues(p)
    trace_table = {}
    for u in range(1,p):
        e = E*u
        pair = radicands(e,p,*native)
        trace_table[u] = pair
        e2 = e*e % p
        t = (g*N-13*H*e2) % p
        lifted = [(C*e2-t*t)%p for C in (sigma,sigma+52*A)]
        require(lifted==[a*e2%p for a in pair], "cleared trace differs")
        require(all(a in sq for a in lifted)==all(a in sq for a in pair), "unit-square mismatch")
    return trace_table


def allowed(table, p):
    sq = square_residues(p)
    return {u for u,pair in table.items() if all(x in sq for x in pair)}


def inherited_gates(F, archived, native):
    for p,values in archived.items():
        if p==17:
            continue
        table = unit_gate(F,p,native)
        current = allowed(table,p)
        if p==41:
            zeros = {u for u in current if table[u]==(0,0)}
            A = native[3]
            require(zeros=={8,12,29,33} and (52*A)%p**2!=0,
                    "the mod-41 simultaneous-zero exception differs")
            # If both true squares vanish at 41 their difference vanishes at 41^2.
            q = p*p
            sq = square_residues(q)
            lifted = {u%p for u in range(1,q) if u%p and
                      all(x in sq for x in radicands(F*u,q,*native))}
            current -= zeros
            require(lifted==current, "independent mod-41^2 projection differs")
        require(current==set(values), f"wrong inherited gate mod {p}")


def nonunit17(E, native):
    p = 17
    g,H,N,A,sigma = native
    require(E%p==0 and E%p**2!=0 and N%p**2==0 and N%p**3!=0
            and sigma%p==9 and (sigma+52*A)%p**3==p**2,
            "wrong native receiver at 17")
    table = {}
    for u in range(1,p):
        w = (E//p)*u
        k0 = ((N//p**2)*pow(w,-1,p**2))%p**2
        trace = (g*p*k0-13*H*p*w)%p**3
        low = (sigma-trace*trace)%p
        high = exact((sigma+52*A-trace*trace)%p**3,p**2)
        small = (g*(N//p**2)*pow(w,-1,p)-13*H*w)%p
        require((low,high)==(9,(1-small*small)%p), "two nonunit 17 computations differ")
        table[u] = (low,high)
    return table


def prepare(root, previous):
    for name,pin in PINS.items():
        read(root/name,pin)
    prior = loads(read(previous,PRIOR))
    require(prior["selected"]["status"]=="signed_key_excluded" and
            prior["preexisting_open_count"]==50 and prior["admitted"]==[[166753,17]],
            "wrong post-3035 scope")
    scope,ar,mixed = (run_path(str(root/name)) for name in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    projection,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    g,H,N,A,sigma,tags = receiver(root,scope)
    native = (g,H,N,A,sigma)
    E = F*S
    handoff = loads((root/"handoff.json").read_bytes())
    require(digest(format(N,"x").encode())==handoff["original_N_sha256"]
            and N==ar["original_N"]() and F*floor**3>eu,
            "wrong original dividend or support cap")
    route = loads(read(root/"signed-route.json",PINS["signed-route.json"]))
    gates = dict(route["gate_data"])
    inherited_gates(F,gates,native)
    t17 = nonunit17(E,native)
    g17 = allowed(t17,17)
    new = {p:unit_gate(E,p,native) for p in (29,53)}
    n29,n53 = (allowed(new[p],p) for p in (29,53))
    ordinary = {p:set(rs) for p,rs in gates.items() if p!=17}
    plan = mixed["wheel_plan"](ar,gates,S,E)
    combined = {}
    records = []
    old = {r["key"][1]:r for r in prior["shortlist"] if r["key"][0]==S}
    for sign in SIGNS:
        window = next(w for w in projection["windows"] if (w["s"],w["phase"])==(S,sign))
        live,removed = mixed["derive_bands"](window,projection,scope["compatible_rules"](floors),
                                           (floors,h30,h31,lanes),F,el,eu,scope["oriented_hits"])
        incumbent = [{k:b[k] for k in ("r","first","addresses","orientations")}
                     for b in old[sign]["bands"]]
        require(loads(canonical(live))==incumbent and removed==old[sign]["removed_bands"]
                and sum(b["addresses"] for b in live)==1545592960,
                "archived original signed bands or subset covers differ")
        L,U = window["physical"]
        root3 = projection["root"][str(sign)]*(1+3**18)%THREE
        receipts, candidates, controls = [], [], {}
        for band in live:
            a,n,r = (band[k] for k in ("first","addresses","r"))
            require([o["edge"] for o in band["orientations"]]==[(31,33),(33,31)] and
                    all(o["first"]==a for o in band["orientations"]) and
                    L<=a<=a+STRIDE*(n-1)<=U<a+STRIDE*n and a-STRIDE<L and
                    a%17 in g17 and S*a%19 in ordinary[19] and
                    a%323==r and E*a%32==sign and E*a%THREE==root3,
                    "orientation, endpoint or nonunit-band mismatch")
            m,X,q,Y = mixed["shift_wheels"](plan,a)
            indexes = sorted(ar["join"](m,X,q,Y,n))
            require(indexes==sorted(ar["join"](q,Y,m,X,n))
                    and len(set(indexes))==len(indexes)==mixed["count_join"](m,X,q,Y,n),
                    "two finite sparse traversals differ")
            old_idx = []
            pass29 = []
            final = []
            for i in indexes:
                u = a+STRIDE*i
                if any(S*u%p not in ordinary[p] for p in (7,13)):
                    continue
                old_idx.append(i)
                if u%29 not in n29:
                    kind = "reject29"
                else:
                    pass29.append(i)
                    if u%53 not in n53:
                        kind = "reject53"
                    else:
                        final.append(i)
                        candidates.append((r,i,u))
                        kind = "pass_both"
                if kind not in controls:
                    e = E*u
                    require(L<=u<=U and el<=e<=eu and e%32==sign and e%THREE==root3,
                            "control left original height or phase")
                    controls[kind] = dict(band_residue=r,index=i,u=u,e=e,
                        mod17=t17[u%17],mod29=new[29].get(u%29),mod53=new[53].get(u%53),
                        original_N_mod_e=N%e)
            center=final[0]
            lo,hi=max(0,center-256),min(n,center+256)
            direct = []
            for i in range(lo,hi):
                u = a+STRIDE*i
                if (all(S*u%p in rs for p,rs in ordinary.items()) and u%17 in g17
                    and u%29 in n29 and u%53 in n53):
                    direct.append(i)
            require(direct==[i for i in final if lo<=i<hi], "direct coordinate control differs")
            receipts.append(dict(band=band,counts=[len(indexes),len(old_idx),len(pass29),len(final)],
                                 last=a+STRIDE*(n-1),indexes_sha256=digest(canonical(final)),
                                 direct_control=dict(index_interval=[lo,hi],passing=direct)))
        profile = tuple(map(sum,zip(*(row["counts"] for row in receipts))))
        require(profile==EXPECTED[sign] and old[sign]["all_gate_count"]==profile[1]
                and len(candidates)==len({u for _,_,u in candidates})==profile[-1]
                and set(controls)=={"reject29","reject53","pass_both"},"wrong signed count or controls")
        combined[sign] = candidates
        records.append(dict(key=[S,sign],u_inclusive=[L,U],e_phase=[sign,root3],
                            counts=profile,bands=receipts,controls=controls))
    total = sum(len(x) for x in combined.values())
    require(total==6266<=CAP and len({u for xs in combined.values() for _,_,u in xs})==total,
            "combined count exceeds the scalar authorization")
    count = dict(source_commit=COMMIT,phase=9,original_height=[el,eu],stride=STRIDE,
                 receiver_tags=tags,original_N_sha256=handoff["original_N_sha256"],E=E,
                 mod17=dict(depth=1,allowed=sorted(g17),residues=t17),
                 mod41_double_zero_exception=[8,12,29,33],
                 new_gates={29:sorted(n29),53:sorted(n53)},scalar_cap=CAP,
                 admitted=total,windows=records)
    return count,combined,native


def stock_tests(root, count, combined, native):
    g,H,N,A,sigma = native
    E = count["E"]
    el,eu = count["original_height"]
    stocks = dict(loads((root/"stocks.json").read_bytes()))
    m31,m33 = (int(stocks[b],16) for b in (31,33))
    stock = m31*m33
    require(gcd(m31,m33)==gcd(E,stock)==1 and exact(N,E)%stock==0,
            "original two-block stock does not divide N/E")
    total_hits = 0
    for record in count["windows"]:
        sign,root3 = record["e_phase"]
        L,U = record["u_inclusive"]
        stream = sha256()
        nonunits = []
        unresolved = []
        for r,i,u in combined[sign]:
            e = E*u
            require(L<=u<=U and el<=e<=eu and e%32==sign and e%THREE==root3
                    and u%17 in count["mod17"]["allowed"]
                    and all(u%p in rs for p,rs in count["new_gates"].items()),
                    "candidate lost its original signed necessary checks")
            hit = gcd(u,stock)
            stream.update(canonical([r,i,u,hit]))
            if hit == 1:
                continue
            d31,d33 = gcd(hit,m31),gcd(hit,m33)
            item = dict(band_residue=r,index=i,u=u,e=e,stock_gcds=[d31,d33],
                        original_N_mod_e=N%e)
            nonunits.append(item)
            if hit==u and min(d31,d33)>1:
                k = exact(N,e)
                trace = g*k-13*H*e
                lows = [sigma-trace*trace,sigma+52*A-trace*trace]
                squares = [v>=0 and isqrt(v)**2==v for v in lows]
                item["squares"] = squares
                item["original_k_sha256"] = digest(format(k,"x").encode())
                if all(squares):
                    unresolved.append(item)
        total_hits += len(nonunits)
        record.update(stock_tests=len(combined[sign]),stock_stream_sha256=stream.hexdigest(),
                      stock_nonunits=nonunits,unresolved=unresolved,
                      status="open" if unresolved else "signed_key_excluded")
    count.update(stock_tests=count["admitted"],stock_hits=total_hits,
        stock_sha256={b:digest(stocks[b].encode()) for b in (31,33)},
        remaining_after_post3035=49-sum(w["status"]=="signed_key_excluded" for w in count["windows"]))
    return count


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--prior",type=Path,required=True)
    p.add_argument("--count-only",action="store_true")
    args = p.parse_args()
    count,combined,native = prepare(args.inputs,args.prior)
    if not args.count_only:
        count = stock_tests(args.inputs,count,combined,native)
    print(canonical(count).decode(),end="")


if __name__=="__main__":
    main()
