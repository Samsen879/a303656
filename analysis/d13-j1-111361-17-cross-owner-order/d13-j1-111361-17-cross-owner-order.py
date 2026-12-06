#!/usr/bin/env python3
"""
Owner-order filters and independent native signed CRT exclusion of (111361,17).

Run in the atlas/receipt directory:
 python3 -I -B d13-j1-111361-17-cross-owner-order.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

Generic order filter. For an odd candidate u coprime to 3 whose prime multiplicities
are at most two, set G_m=gcd(u,(3**(8*m)+1)**2) for odd m. A prime with
order 16*d is selected, with its full multiplicity, exactly when d|m.
Any other 2-adic order depth is absent. The exact order-16*m selector is
G_m / lcm(G_(m/l) for l prime dividing m). For a lower odd order d|m,
at least one prime l divides m/d, so it disappears in the quotient.
This is an order selector. The selected component must still
divide the authenticated reduced stock for a pair of that owner.

Generic CRT filter. A prime of order 16*m has p=1 mod 16*m.
Quadratic reciprocity gives (3/p)=1 iff p=1 mod 3, since p=1 mod 4.
The exact order has 2-adic depth four, so (3/p)=1 iff p=1 mod32.
Build the owner residue sets in the full signed modulus D first, then
join c*a = u mod D and apply both signed height cuts. For a mixed pair,
either owner coordinate covers an oriented arm. The independently compiled
smaller-factor arms below use both actual stocks. Candidate powering is
performed only after the classes and complete bounds are determined.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (111361, 17)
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

from math import lcm
from itertools import combinations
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

def trial_prime(p,primes,cap):
    need(cap>=isqrt(p),"truncated trial prime table")
    if p<2:
        return False
    for l in primes:
        if l*l>p:
            return True
        if p%l==0:
            return p==l
    return True


ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
LAST_TILE_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"
PREDECESSOR_SHA="3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5"
D=279072
STATES=(77,96,210,229)
M_ODD={29:153,30:171,31:323,32:459,33:513,35:2907}
P0,P1,R31=296728787249,1569812274161,180881

def prime_factors(n):
    result=[]
    for i in range(2,isqrt(n)+1):
        if n%i==0:
            result.append(i)
            while n%i==0:
                n//=i
        if n==1:
            break
    if n>1:
        result.append(n)
    return tuple(result)

def saturated(u,m):
    z=(pow(3,8*m,u)+1)%u
    return gcd(u,z*z%u)

def select(u,m):
    return exact(saturated(u,m),lcm(*(saturated(u,m//l) for l in prime_factors(m))))

def stock_controls(stock):
    need(stock[31]==exact((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873),
         "literal reduced owner31 stock")
    for j,m in M_ODD.items():
        q=stock[j]
        need(D%(16*m)==0 and pow(3,16*m,q)==1 and
             all(gcd(pow(3,(16*m)//l,q)-1,q)==1 for l in (2,*prime_factors(m))),
             "primitive stock order fails")
    nested=[]
    for i,j in combinations(M_ODD,2):
        u=stock[i]*stock[j]
        a,b=M_ODD[i],M_ODD[j]
        need(gcd(stock[i],stock[j])==1 and select(u,a)==stock[i] and select(u,b)==stock[j],
             "authentic mixed stock selector fails")
        ra,rb=saturated(u,a),saturated(u,b)
        need(ra==(u if a%b==0 else stock[i]) and rb==(u if b%a==0 else stock[j]),
             "inclusion lattice does not match the exact mixed gcds")
        if ra==u or rb==u:
            nested.append([i,j])
    c=149873
    need(pow(3,2584,c)==c-1 and select(c*c,323)==c*c and
         gcd(c,stock[31])==1,"multiplicity or removed-stock-prime control")
    return dict(mixed_stock_controls=15,proper_divisor_pairs=nested,
                removed_cofactor=dict(p=c,multiplicity=2,selected=select(c*c,323),
                                     gcd_with_reduced_stock=gcd(c,stock[31])))

def classes(m):
    return [v for v in range(1,D,16*m) if gcd(v,D)==1 and
            ((v%3==1)==(v%32==1))]

def compile_join(ca,cb,u):
    return [(x,u*pow(x,-1,D)%D) for x in ca if u*pow(x,-1,D)%D in cb]

def real_p1(U,p_floor,c,q_floor,a):
    # p is the smaller factor. The lowest q in its class that exceeds p
    # differs by the fixed offset eta. Thus require p*q_floor <= U and
    # p*(p+eta) <= U. The checked width makes ceil(L/p) harmless.
    eta=(a-c)%D or D
    return last(min(U//q_floor,(isqrt(eta*eta+4*U)-eta)//2),c,D)

def exact_stock_order(p,b,stock):
    m=M_ODD[b]
    need(p>max(149873,34226703361,3**8+1),
         "small cofactor passed to high-prime stock test")
    proper=all(pow(3,8*(m//l),p)!=p-1 for l in prime_factors(m))
    # On a prime that passed the half-power, exact order is equivalent
    # to membership in each of these two pinned reduced stocks: their
    # explicit cyclotomic quotients remove only the stated small cofactor.
    need(proper==(stock[b]%p==0),"half-order / literal stock equivalence")
    return proper

def sieve_ap(lo,hi,ps):
    n=(hi-lo)//D+1
    mask=bytearray(b"\1")*n
    for l in ps:
        if D%l==0:
            need(lo%l!=0,"entire AP is composite")
            continue
        i=-lo*pow(D,-1,l)%l
        need((lo+i*D)%l==0,"segmented witness mismatch")
        if i<n:
            mask[i::l]=b"\0"*((n-1-i)//l+1)
    return mask

def check31(lo,hi,stock,ps):
    need(lo>isqrt(hi),"segmented mask hits its own prime")
    mask=sieve_ap(lo,hi,ps)
    projected=[]
    hits=[]
    for i,v in enumerate(mask):
        if not v:
            continue
        p=lo+D*i
        if pow(3,8*M_ODD[31],p)==p-1:
            projected.append(p)
            if exact_stock_order(p,31,stock):
                hits.append(p)
    return dict(owner=31,first=lo,last=hi,terms=len(mask),prime_terms=mask.count(1),
        mask_sha256=digest(mask),half_hits=projected,stock_hits=hits),mask

def check33(lo,hi,stock,ps):
    # Independent of the owner31 sieve. Evaluate the owner33 exponent on
    # every member of the physically smaller owner's descending AP.
    need(hi<=P1,"trial-prime bound does not cover reverse projection")
    n=(hi-lo)//D+1
    visits=0
    half=[]
    hits=[]
    for q in range(hi,lo-1,-D):
        visits+=1
        if pow(3,8*M_ODD[33],q)==q-1:
            half.append(q)
            if trial_prime(q,ps,isqrt(P1)) and exact_stock_order(q,33,stock):
                hits.append(q)
    need(visits==n,"reverse owner33 path has wrong terminal coverage")
    return dict(owner=33,first=lo,last=hi,terms=n,half_hits=half,stock_hits=hits)

def adverse(band,E,native,stock,mask):
    _,_,N,_,_,_=native
    L,U=band["height"]
    qa=band["owner33_residue"]
    q0=band["owner33_start"]
    size=band["owner31_any_last"]
    cap=isqrt(U//P0)
    psmall=prime_sieve(cap)
    r=[]
    for before in (True,False):
        slots=range(0,250) if before else range((size-P0)//D,(size-P0)//D-1000,-1)
        found=None
        for i in slots:
            if not mask[i]:
                continue
            p=P0+D*i
            firstq=first(max(q0,ceil(L,p)),qa,D)
            for q in range(firstq,min(U//p+1,firstq+128*D),D):
                if p==q or (p<q)!=before or not trial_prime(q,psmall,cap):
                    continue
                u=p*q
                need(L<=u<=U and u%D==band["u_residue"] and (E*u)%32==17,
                     "projected control misses native signed band")
                need(N%(E*u)!=0 and gcd(p,stock[31])==gcd(q,stock[33])==1,
                     "projected control unexpectedly has true stock")
                need(select(u,M_ODD[31])!=p or select(u,M_ODD[33])!=q,
                     "projection adverse passes owner-order selectors")
                found=dict(owner31=p,owner33=q,owner31_smaller=before,u=u,
                     square_gates=native_square_gates(E*u,native),N_mod_e=N%(E*u))
                break
            if found:
                break
        need(found is not None,"bounded concrete adverse failed")
        r.append(found)
    return r

def run(inputs,base,floor_path,receiver_path,root):
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    tile=json.loads(pin(root/"d13-j1-owner31-55969-17-tile-receipt.json",LAST_TILE_SHA))
    predecessor=json.loads(pin(root/"d13-j1-148417-17-local-order-receipt.json",PREDECESSOR_SHA))
    stock,archived,old,live,phase=recover(inputs,base,floor_path,KEY)
    native=native_receiver(inputs,receiver_path)
    g,h,N,A,C,tags=native
    need(tuple(predecessor["key"])==(148417,17) and predecessor["excluded"] and
         predecessor["signed_keys_open"]==46 and tuple(predecessor["key"])!=KEY and
         tile["gcd"]==1 and tile["residue"]!=R31 and
         all(tuple(a["key"])!=KEY for a in tile["applied"]),
         "latest proven updates differ")
    typed=next(v for k,v in atlas["by_key"] if tuple(k)==KEY)
    need(tags[0]==atlas["receiver"] and old==live and typed["non31"]==0 and
         typed["after"]=={str(R31):[[P0,P1]]} and
         [(z,h) for z,h,*_ in live]==[(z,r) for z in STATES for r in ((31,33),(33,31))],
         "unexpected shallow allocation inventory")
    F,B=archived["original_denominator"],archived["source_floor"]
    EL,EU=archived["original_height"]
    E=F*KEY[0]
    Q=exact(N,E)
    physical=(ceil(EL,E),EU//E)
    need(F*B**3>EU and E<EL and B>34226703361 and
         gcd(exact(Q,stock[31]),stock[31])==gcd(exact(Q,stock[33]),stock[33])==1
         and g*N>13*h*EU**2 and (g*N-13*h*EL**2)**2<C*EL**2,
         "native two-factor hypothesis, height or exact stock ownership")
    results=stock_controls(stock)
    res_classes={j:classes(m) for j,m in M_ODD.items()}
    bands=[]
    for x,y in zip(live[::2],live[1::2]):
        z,_,L,U,D0=x
        v=L%D
        need((z,*x[2:])==(y[0],*y[2:]) and D0==D and
             L==first(physical[0],v,D) and U==last(physical[1],v,D)
             and E*v%32==17 and g%27==0 and (C-(13*h*E*v)**2)%27==9,
             "both original signed cuts and shallow phase")
        ca=compile_join(res_classes[31],res_classes[33],v)
        cb=compile_join(res_classes[33],res_classes[31],v)
        need(len(ca)==len(cb)==1 and ca==[(cb[0][1],cb[0][0])] and ca[0][0]==R31,
             "compiled distinct-order CRT classes disagree")
        p,a=ca[0]
        pp,qq=first(B,p,D),first(FLOOR,a,D)
        wide_end=last(U//qq,p,D)
        small_end=real_p1(U,pp,p,qq,a)
        small_qend=real_p1(U,qq,a,pp,p)
        need(pp==P0 and U-L>=(D+1)*(U//B) and
             wide_end>=small_end>=pp and small_qend>=qq,
             "a compiled band lacks a width or order condition")
        actual=[]
        for (a0,b0,c,d) in ((pp,small_end,qq,a),(qq,small_qend,pp,p)):
            for t in (a0,b0):
                partner=first(max(c,t+1,ceil(L,t)),d,D)
                u=t*partner
                need(L<=u<=U and t<partner and u%D==v and EL<=E*u<=EU,
                     "ordered endpoint fails native chart")
                actual.append([t,partner,native_square_gates(E*u,native)])
            next_t=b0+D
            qnext=first(max(c,next_t+1,ceil(L,next_t)),d,D)
            need(next_t*qnext>U,"ordered endpoint is not maximal")
        wide_q=first(max(qq,ceil(L,wide_end)),a,D)
        need(L<=wide_end*wide_q<=U and (wide_end+D)*qq>U,
             "unified owner31 endpoint control")
        bands.append(dict(state=z,height=[L,U],u_residue=v,
            owner31_residue=p,owner33_residue=a,owner31_start=pp,owner33_start=qq,
            owner31_any_last=wide_end,owner31_smaller_last=small_end,
            owner33_smaller_last=small_qend,ordered_controls=actual))
    need(max(b["owner31_any_last"] for b in bands)==P1
         and len({b["owner33_residue"] for b in bands})==len(bands)==4,
         "actual full union or reverse role incidence")
    ps=prime_sieve(isqrt(P1))
    primary,mask=check31(P0,P1,stock,ps)
    qarms=[check33(b["owner33_start"],b["owner33_smaller_last"],stock,ps) for b in bands]
    small_hi=max(b["owner31_smaller_last"] for b in bands)
    need(all(b["owner31_start"]==P0 and b["owner31_smaller_last"]<=P1 for b in bands),
         "owner31 forward restrictions escape the certified union")
    small_hits31=[p for p in primary["stock_hits"] if p<=small_hi]
    independent_clear=not small_hits31 and all(not v["stock_hits"] for v in qarms)
    covered=not primary["stock_hits"]
    return dict(key=KEY,j=1,receiver=tags[0],anchors=tags,E=E,signed_physical=physical,
        generic=dict(odd_parts={str(j):v for j,v in M_ODD.items()},
                     crt_set_sizes={str(j):len(a) for j,a in res_classes.items()},**results),
        bands=bands,all_native_arms=8,other_arms=0,
        finite_owner31=primary,owner31_smaller_reuses_checked_subset=[P0,small_hi],
        finite_reverse_owner33=qarms,orientation_split_also_clear=independent_clear,
        projected_adverse=adverse(bands[0],E,native,stock,mask),
        covered_bands=list(STATES) if covered else [],excluded=covered,
        signed_keys_open=predecessor["signed_keys_open"]-int(covered),
        traversals="fresh owner31 sieve and reverse owner33 modular paths; no progression product")

if __name__=="__main__":
    need(len(sys.argv)==5,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(*map(Path,sys.argv[1:]),root)).decode(),end="")
