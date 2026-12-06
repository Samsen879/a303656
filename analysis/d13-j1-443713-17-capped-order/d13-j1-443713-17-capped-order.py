#!/usr/bin/env python3
"""
Capped exact-order selector and the native state-1 (31,35) allocation.

Run in the pinned stock replay directory:
  python3 -I -B d13-j1-443713-17-capped-order.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

Valuation theorem. Let u be odd and coprime to b, h>=1, m odd, K>=1.
Capture A=gcd(u,(b**(2**(h-1)*m)+1)**K). For p|u, its valuation is
min(v_p(u),K*v_p(b**(2**(h-1)*m)+1)); the support comprises orders
2**h*d with d|m. Form a product of the half-power residues for m/l,
l prime dividing m, modulo A. Its gcd with A contains exactly the
proper-order support in A. Repeatedly replace H by gcd(A,H**2).
Every positive valuation doubles until capped by v_p(A). Then A/H
retains exactly the capped valuations at order 2**h*m. If K bounds
the input prime multiplicities, they are retained in full.

For one binary half-order probe d on the six known odd orders, the
signature at m is [m|d]. Every possible mask is realized by the lcm
of its selected m values, since this lcm divides d. The only mask
separating owners 31 and 35 is the singleton owner31 mask. With this
probe the five other owners share one outcome, so two more probes
cannot separate them in a fixed suite. Four fixed probes suffice.
An adaptive tree has optimal worst-case depth three: ask 459, then
153 on its yes branch; otherwise ask 513 and then 171 or 323.
Under the native promise
of a single owner31 and a single owner35 factor, one probe at d=323
splits them, and no smaller positive d can separate them.

The selector classifies order. Selection does not certify membership
in an authenticated reduced stock or satisfy the signed norm equations.
This replay certifies only the two orientations of the native state-1
(31,35) allocation. It reuses the older residue-180881 order receipt.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (443713, 17)
ROOT_SHA = "43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280"
OLD_SHA = "04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"
STOCK_SHA = "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
FLOOR_SHA = "8017512ed98964e0bd59c890b0d74a3561ffee228c33b68d9381154d78d7296e"
M33_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
RECEIVER_SHA = "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b"

def need(ok, why):
    if not ok:
        raise ValueError(why)

def digest(x):
    return sha256(x).hexdigest()

def canonical(x):
    return (json.dumps(x, sort_keys=True, separators=(",", ":"))+"\n").encode()

def pin(path, expected):
    raw = path.read_bytes()
    need(digest(raw) == expected, f"wrong bytes for {path}")
    return raw

def exact(n, d):
    q,r = divmod(n,d)
    need(r == 0, "nonintegral quotient")
    return q

def first(lo, r, step):
    return lo + (r-lo)%step

def last(hi, r, step):
    return hi - (hi-r)%step

def ceil(a, b):
    return -(-a//b)

def hnum(n):
    return digest(format(n,"x").encode())

def recover(inputs, base, floor_path, key):
    # Public #3158 reconstructs the archived allocation and coverage.
    # The only changed feasibility input is the #3285 prime floor.
    pin(floor_path, FLOOR_SHA)
    stock = {b:int(h,16) for b,h in json.loads(pin(inputs/"stocks.json", STOCK_SHA))}
    m = exact((3**4104+1)*(3**72+1),(3**1368+1)*(3**216+1)*34226703361)
    need(hnum(m)==M33_SHA and stock[33]==m, "wrong stock for floor transfer")
    archived = json.loads(pin(base/"receipt.json", OLD_SHA))
    source = base/"replay.py"
    code = pin(source, ROOT_SHA).decode()
    loop = "for j in range(1,9):"
    tap = "                            refined.append(n)"
    need(code.count(loop)==code.count(tap)==1, "unexpected #3158 control flow")
    code = code.replace(loop, "for j in (1,):").replace(tap, tap +
        "\n                            capture[(s, phi)].append((z, tuple(orient), start, lim, D))")
    def run(apply_floor):
        from collections import defaultdict
        capture = defaultdict(list)
        env = {"__name__":"shallow_replay","__file__":str(source),"capture":capture}
        exec(compile(code, str(source), "exec"),env)
        previous = env["covered_ceiling"]
        if apply_floor:
            def current(owner, *args):
                covered = previous(owner, *args)
                return max(covered,FLOOR-1) if owner==33 else covered
            env["covered_ceiling"] = current
        out = env["replay"](inputs,inputs/"scope-replay.py")
        phase = out["phases"][0]
        points = capture[key]
        row = next(w for w in phase["windows"] if tuple(w["key"])==key)
        check = [[z,list(h)] for z,h,*_ in points]
        need((len(points),digest(canonical(check))) ==
             (row["open_orientation_count"],row["open_orientation_sha256"]),
             "transported orientation digest differs")
        return points, phase
    old,old_phase = run(False)
    need(old_phase==archived["phases"][0], "original 74-key shallow audit differs")
    live,live_phase = run(True)
    return stock, archived, old, live, live_phase

def native_receiver(inputs, source):
    pin(source, RECEIVER_SHA)
    scope = run_path(str(inputs/"scope-replay.py"))
    g,H,N,A,sigma,tags = run_path(str(source))["receiver"](inputs,scope)
    need(tags==[1694572635,337744603], "wrong original anchor controls")
    return g,H,N,A,sigma,tags

from itertools import combinations
from math import lcm
def prime_sieve(B):
    bits=bytearray(b"\1")*(B+1)
    bits[0:2]=b"\0\0"
    for j in range(2,isqrt(B)+1):
        if bits[j]:
            bits[j*j::j]=b"\0"*((B-j*j)//j+1)
    return [p for p in range(2,B+1) if bits[p]]


def native_square_gates(e,native):
    g,H,N,A,C,_=native
    out={}
    for p in (17,19):
        need(gcd(e,p)==1,"nonunit sent into unit square gate")
        t=(g*N*pow(e,-1,p)-13*H*e)%p
        rr=[(v-t*t)%p for v in (C,C+52*A)]
        need(all(v in {x*x%p for x in range(p)} for v in rr),"literal square gate fails")
        out[p]=rr
    return out


D=279072
ODD={29:153,30:171,31:323,32:459,33:513,35:2907}
ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
LATEST_FLOOR_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"
PRIOR_ORDER_SHA="428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95"
EARLIER_ORDER_SHA="3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5"
STOCK31_H="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"

def factors(x):
    f=[]
    i=2
    while i*i<=x:
        if x%i==0:
            f.append(i)
            while x%i==0:
                x//=i
        i+=1
    if x>1:
        f.append(x)
    return f

def capture(u,b,h,m,K):
    z=(pow(b,(1<<(h-1))*m,u)+1)%u
    return gcd(u,pow(z,K,u))

def saturate(A,z):
    g=gcd(A,z)
    while True:
        h=gcd(A,g*g%A)
        if h==g:
            return g
        g=h

def exact_order_cap(u,b,h,m,K):
    need(u>0 and u%2 and gcd(u,b)==1 and h>=1 and m>=1 and m%2 and K>=1,
         "bad selector inputs")
    A=capture(u,b,h,m,K)
    z=1
    for l in factors(m):
        z=z*((pow(b,(1<<(h-1))*(m//l),A)+1)%A)%A
    return exact(A,saturate(A,z))

def valuation(x,p):
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v

def small_order(b,p):
    t=b%p
    o=1
    while t!=1:
        t=t*b%p
        o+=1
    return o

def generic_controls(stock):
    chosen={}
    m=tuple(ODD.values())
    for k in range(1<<len(m)):
        d=lcm(*(v for i,v in enumerate(m) if k>>i&1))
        mask=tuple(owner for owner,o in ODD.items() if d%o==0)
        chosen[mask]=min(chosen.get(mask,d),d)
    expected={():1,(29,):153,(30,):171,(31,):323,(29,32):459,(30,33):513,
              (29,30,31,35):2907,tuple(ODD):8721}
    need(chosen==expected,"generic six-owner masks differ")
    separates=[(mask,d) for mask,d in chosen.items() if (31 in mask)!=(35 in mask)]
    need(separates==[((31,),323)],"31/35 mandatory probe control")
    suite=[171,2907,323,459]
    codes={j:tuple(int(d%m==0) for d in suite) for j,m in ODD.items()}
    tree=(459,(153,29,32),(513,(171,30,33),(323,31,35)))
    paths={}
    for j,m in ODD.items():
        node=tree
        path=[]
        while isinstance(node,tuple):
            d,yes,no=node
            present=int(d%m==0)
            path.append([d,present])
            node=yes if present else no
        need(node==j,"adaptive tree leaf mismatch")
        paths[j]=path
    need(max(map(len,paths.values()))==3 and 2**2<len(ODD),
         "adaptive optimum or lower bound")
    need(len(set(codes.values()))==6 and all(codes[j][2]==0 for j in ODD if j!=31),
         "four-bit sufficiency or three-bit cardinality barrier")

    u=17**2
    a=capture(u,3,4,17,1)
    lower=capture(u,3,4,1,1)
    need((a,lower,exact(a,lower),exact_order_cap(u,3,4,17,1))==(289,17,17,1),
         "uncapped proper-support leakage adverse")
    n=0
    for p,q in [(17,193),(5,17),(13,17),(17,41),(7,13)]:
        for i in range(1,5):
            for j in range(1,4):
                u=p**i*q**j
                for h,m in [(1,1),(1,3),(2,3),(4,1),(4,17),(4,193)]:
                    for K in range(1,4):
                        a=3**((1<<(h-1))*m)+1
                        e=prod(t**min(v,K*valuation(a,t)) for t,v in ((p,i),(q,j))
                               if small_order(3,t)==(1<<h)*m)
                        need(exact_order_cap(u,3,h,m,K)==e,"small exact prime-valuation comparison")
                        n+=1
    for j in (31,35):
        s=stock[j]
        m=ODD[j]
        need(pow(3,16*m,s)==1 and all(gcd(pow(3,16*m//p,s)-1,s)==1 for p in (2,*factors(m))),
             "authentic stock order")
    mixed=stock[31]*stock[35]
    need(capture(mixed,3,4,323,2)==stock[31] and capture(mixed,3,4,2907,2)==mixed
         and exact_order_cap(mixed,3,4,2907,2)==stock[35],
         "actual nested owner split / upper raw mask")
    t=149873
    need(exact_order_cap(t*t,3,4,323,2)==t*t and gcd(t,stock[31])==1,
         "removed cofactor must pass order but fail native stock")
    return dict(prime_valuation_controls=n,six_owner_masks=[[d,a] for a,d in sorted(chosen.items())],
        minimum_nonadaptive_probes=4,example_global_probes=suite,global_codes=codes,
        minimum_adaptive_worst_case_probes=3,adaptive_paths=paths,
        nested_probe=323,upper_probe_mixes_both=True,
        naive_cap_adverse=dict(u=17**2,cap=1,naive=17,correct=1),
        removed_cofactor=dict(p=t,exact_order_component=t*t,stock_gcd=1))

def residues(m):
    return [x for x in range(1,D,16*m) if gcd(x,D)==1 and ((x%32==1)==(x%3==1))]

def span(L,U,c,a,p0,q0,small):
    d=((a-c) if small else (c-a))%D or D
    if small:
        lo=p0
        hi=min(U//q0,(isqrt(d*d+4*U)-d)//2)
    else:
        w=(d+isqrt(d*d+4*L))//2
        w+=w*(w-d)<L
        lo=max(p0,q0+d,w)
        hi=U//q0
    return first(lo,c,D),last(hi,c,D)

def count(a,b):
    return max(0,(b-a)//D+1)

def fresh_sieve(lo,hi,stock):
    n=count(lo,hi)
    limit=isqrt(hi)
    need(lo>limit and n>0,"invalid source AP")
    mask=bytearray(b"\1")*n
    for l in prime_sieve(limit):
        if D%l==0:
            need(lo%l!=0,"step divisor hits all slots")
            continue
        x=-lo*pow(D,-1,l)%l
        need((lo+x*D)%l==0,"wrong prime strike")
        if x<n:
            mask[x::l]=b"\0"*((n-1-x)//l+1)
    half=[]
    native=[]
    for i,v in enumerate(mask):
        if not v:
            continue
        p=lo+i*D
        if pow(3,2584,p)==p-1:
            exact_order=all(pow(3,k,p)!=p-1 for k in (152,136))
            need(exact_order==(stock[31]%p==0),"literal stock order mismatch")
            half.append(p)
            if exact_order:
                native.append(p)
    return dict(first=lo,last=hi,terms=n,prime_terms=mask.count(1),
        prime_mask_sha256=digest(mask),half_hits=half,stock_hits=native)

def run(inputs,base,floor_path,receiver_path,root):
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    tile=json.loads(pin(root/"d13-j1-owner31-55969-17-tile-receipt.json",LATEST_FLOOR_SHA))
    previous=json.loads(pin(root/"d13-j1-111361-17-cross-owner-order-receipt.json",PRIOR_ORDER_SHA))
    low_order=json.loads(pin(root/"d13-j1-148417-17-local-order-receipt.json",EARLIER_ORDER_SHA))
    stock,archived,old,live,phase=recover(inputs,base,floor_path,KEY)
    native=native_receiver(inputs,receiver_path)
    g,H,N,A,C,tags=native
    controls=generic_controls(stock)
    typed=next(v for k,v in atlas["by_key"] if tuple(k)==KEY)
    need(tuple(previous["key"])==(111361,17) and previous["excluded"] and
         previous["signed_keys_open"]==45 and low_order["excluded"] and
         tuple(low_order["key"])==(148417,17) and tile["gcd"]==1 and
         all(tuple(v["key"])!=KEY for v in tile["applied"]) and
         len(live)==64 and typed["rows"]==64 and typed["non31"]==0,
        "native inventory or predecessor differs")
    rows=[r for r in live if set(r[1])=={31,35}]
    need([(z,role) for z,role,*_ in rows]==[(1,(31,35)),(1,(35,31))],
         "other native nested allocations are unaccounted")
    _,_,L,U,step=rows[0]
    need(rows[0][2:]==rows[1][2:],"nested labels disagree on native signed cuts")
    F,B=archived["original_denominator"],archived["source_floor"]
    EL,EU=archived["original_height"]
    E=F*KEY[0]
    Q=exact(N,E)
    u=L%D
    need(step==D and L==first(ceil(EL,E),u,D) and U==last(EU//E,u,D)
         and E*u%32==17 and g%27==0 and (C-(13*H*E*u)**2)%27==9
         and F*B**3>EU and E<EL and U-L>=(D+1)*(U//B)
         and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2
         and gcd(exact(Q,stock[31]),stock[31])==gcd(exact(Q,stock[35]),stock[35])==1,
         "original chart, phase or stock cap mismatch")
    pix=set(residues(323))
    qix=set(residues(2907))
    joined=[(r,u*pow(r,-1,D)%D) for r in sorted(pix) if u*pow(r,-1,D)%D in qix]
    reverse=[(u*pow(s,-1,D)%D,s) for s in qix if u*pow(s,-1,D)%D in pix]
    need(joined==sorted(reverse)==[(87857,93025),(180881,186049),(273905,1)],
         "independent signed CRT join")
    finite=previous["finite_owner31"]
    covered=[]
    new=[]
    native_arms=[]
    spans=[]
    for r,s in joined:
        p0,q0=first(B,r,D),first(B,s,D)
        both=[]
        for small in (True,False):
            a,b=span(L,U,r,s,p0,q0,small)
            need(a<=b,"compiled live arm unexpectedly empty")
            for p in (a,b):
                if small:
                    x=first(max(q0,p+1,ceil(L,p)),s,D)
                else:
                    x=first(max(q0,ceil(L,p)),s,D)
                v=p*x
                need(L<=v<=U and (p<x)==small and p!=x and v%D==u,
                     "ordered endpoint disagrees with signed CRT")
                native_square_gates(E*v,native)
                native_arms.append([r,s,small,p,x])
            both.append((a,b))
        lo=min(x[0] for x in both)
        hi=max(x[1] for x in both)
        need(both[0][0]<=both[1][0]<=both[0][1]+D and
             all(any(z[0]<=a<=b<=z[1] for z in typed["after"][str(r)]) for a,b in both),
             "atlas containment or ordered overlap fails")
        spans.append(dict(r=r,partner=s,owner31_small=both[0],
                          owner31_large=both[1],union=[lo,hi],terms=count(lo,hi)))
        if r==180881:
            need(finite["owner"]==31 and finite["first"]<=lo<=hi<=finite["last"]
                 and finite["first"]%D==finite["last"]%D==r and
                 not finite["stock_hits"] and not finite["half_hits"] and
                 previous["orientation_split_also_clear"],
                 "past checked AP does not cover the actual nested lift")
            covered.append(dict(r=r,first=lo,last=hi,terms=count(lo,hi),method="prior-order-veto"))
        else:
            need(r not in (62017,124033,25841,180881) and r%93024!=56849,
                 "new indexed test overlaps a previous owner31 progression")
            new.append(dict(r=r,**fresh_sieve(lo,hi,stock)))
    total=sum(v["terms"] for v in spans)
    incidence=sum(count(*v["owner31_small"])+count(*v["owner31_large"]) for v in spans)
    saved=sum(v["terms"] for v in covered)
    fresh=sum(v["terms"] for v in new)
    need(total==8228828 and saved==2742941 and fresh==5485887 and total==saved+fresh
         and incidence-total==63868,
         "union vs ordered incidence conservation")
    done=all(not w["stock_hits"] for w in new)
    return dict(key=KEY,j=1,state=1,receiver=tags[0],anchors=tags,E=E,
        signed_band=[L,U],u_residue=u,order_selector=controls,compiled_spans=spans,
        endpoint_controls=native_arms,prior_order_coverage=covered,fresh=new,
        owner31_union_terms=total,ordered_address_incidences=incidence,
        reused_terms=saved,fresh_terms=fresh,
        fresh_prime_tests=sum(v["prime_terms"] for v in new),
        covered_owner_arms=[(31,35),(35,31)] if done else [],
        original_live_native_arms=len(live),remaining_native_arms=len(live)-2*int(done),
        whole_key_excluded=False,signed_keys_open=previous["signed_keys_open"])

if __name__=="__main__":
    need(len(sys.argv)==5,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(*map(Path,sys.argv[1:]),root)).decode(),end="")
