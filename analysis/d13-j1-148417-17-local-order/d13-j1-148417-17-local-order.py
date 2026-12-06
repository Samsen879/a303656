#!/usr/bin/env python3
"""
Original signed (148417,17), j=1, owner31 local order certificate.

From the pinned replay directory:
  python3 -I -B d13-j1-148417-17-local-order.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

The arguments are the same exact original inputs as the earlier atlas.
The current atlas and latest stock-prefix receipt are pinned in this directory.
No progression product is computed.

Mixed stock allocation: a genuine pair u=p*q with owner31 factor p and
owner33 factor q must have gcd(u,3**5168-1)=p. This follows from the exact
orders 5168,8208, disjoint stock ownership and the original two-prime cap.
For a high prime p, owner31 membership is equivalent to
  3**2584 == -1 mod p and 3**152, 3**136 != -1 mod p.
Indeed Phi_5168(3)=(3**2584+1)*(3**8+1)/((3**152+1)*(3**136+1)).
For original p>B the small factor 3**8+1 and removed factor 149873 are
units. Exact stock order makes both denominator tests necessary.
The exact AP of possible p is obtained before evaluating this obstruction.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (148417, 17)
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

from collections import Counter
ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
CURRENT_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"
STOCK31_H="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
STATES=(58,77,229,248)
D,R,LO,HI,NTERMS=279072,25841,296728632209,1177869727793,3157398

def prime_sieve(B):
    bits=bytearray(b"\1")*(B+1)
    bits[0:2]=b"\0\0"
    for j in range(2,isqrt(B)+1):
        if bits[j]:
            bits[j*j::j]=b"\0"*((B-j*j)//j+1)
    return [p for p in range(2,B+1) if bits[p]]

def prime_mask(ps):
    # For every prime l<=sqrt(HI), the sole AP class divisible by l
    # is the inverse-offset class mod l, unless l divides the step.
    mask=bytearray(b"\1")*NTERMS
    for l in ps:
        if D%l==0:
            need(LO%l!=0,"an excluded small divisor divides the entire progression")
            continue
        i=-LO*pow(D,-1,l)%l
        need((LO+i*D)%l==0,"wrong factor-zero address")
        if i<NTERMS:
            mask[i::l]=b"\0"*((NTERMS-1-i)//l+1)
    return mask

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

def projected_adverses(row,native,owner31,owner33,E,mask):
    _,_,N,A,C,_=native
    L,U=row["physical"]
    S=row["owner33_first"]
    a=row["owner33_residue"]
    p_end=row["last"]
    cap=isqrt(U//LO)
    ps=prime_sieve(cap)
    result=[]
    for small in (True,False):
        slots=range(0,200) if small else range((p_end-LO)//D,(p_end-LO)//D-1000,-1)
        accepted=None
        for i in slots:
            if not mask[i]:
                continue
            p=LO+i*D
            q0=first(max(S,ceil(L,p)),a,D)
            for q in range(q0,min(U//p+1,q0+128*D),D):
                if (p<q)!=small or p==q or not trial_prime(q,ps,cap):
                    continue
                u=p*q
                need(L<=u<=U and u%D==row["residue"] and p%D==R and q%16416==1
                     and q>=800000008705 and E*u%32==17,"adverse range mismatch")
                r=native_square_gates(E*u,native)
                need(N%(E*u)!=0 and gcd(p,owner31)==gcd(q,owner33)==1 and
                     pow(3,2584,p)!=p-1,"adverse unexpectedly has stock order/divisibility")
                accepted=dict(owner31=p,owner33=q,owner31_smaller=small,u=u,
                    square_gates=r,stock_halfpow=pow(3,2584,p),N_mod_e=N%(E*u))
                break
            if accepted:
                break
        need(accepted is not None,"no native adverse within the bounded control")
        result.append(accepted)
    return result

def run(inputs,base,floor_path,receiver_path,directory):
    atlas=json.loads(pin(directory/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    current=json.loads(pin(directory/"d13-j1-owner31-55969-17-tile-receipt.json",CURRENT_SHA))
    stock,archived,old,live,phase=recover(inputs,base,floor_path,KEY)
    native=native_receiver(inputs,receiver_path)
    g,H,N,A,C,tags=native
    owner31,owner33=stock[31],stock[33]
    need(owner31==exact((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
         and hnum(owner31)==STOCK31_H and pow(3,5168,owner31)==1
         and all(gcd(pow(3,5168//p,owner31)-1,owner31)==1 for p in (2,17,19))
         and pow(3,8208,owner33)==1 and
             all(gcd(pow(3,8208//p,owner33)-1,owner33)==1 for p in (2,3,19)),
         "incorrect primitive stock or projection order")
    need(current["gcd"]==1 and current["residue"]==62017 and
         current["stock31_sha256"]==STOCK31_H and current["signed_keys_open"]==47
         and tuple(current["target"])!=(148417,17) and
         all(tuple(a["key"])!=KEY for a in current["applied"]),
         "latest signed receipt changes this key")
    before=next(v for k,v in atlas["by_key"] if tuple(k)==KEY)
    need(before["after"]=={str(R):[[LO,HI]]} and before["non31"]==0
         and old==live and [(z,h) for z,h,*_ in live]==
         [(z,h) for z in STATES for h in ((31,33),(33,31))],
         "unaccounted native allocation")
    F,B=archived["original_denominator"],archived["source_floor"]
    EL,EU=archived["original_height"]
    E=F*KEY[0]
    Q=exact(N,E)
    lower,upper=ceil(EL,E),EU//E
    need(F*B**3>EU and E<EL and B>max(149873,3**8+1) and gcd(owner31,owner33)==1
         and gcd(exact(Q,owner31),owner31)==1 and gcd(exact(Q,owner33),owner33)==1
         and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
         "wrong two-prime cap, signed height, or quotient")
    bands=[]
    for x,y in zip(live[::2],live[1::2]):
        z,_,L,U,step=x
        need((z,*x[2:])==(y[0],*y[2:]),"native bands disagree across ordering")
        residue=L%D
        a=1+864*((z-1)*pow(864,-1,323)%323)
        r=1+323*((residue-1)*pow(323,-1,864)%864)
        need(step==D and r==R and (r*a)%D==residue and a%16416==1 and
             E*residue%32==17 and (C-(13*H*E*residue)**2)%27==9 and g%27==0
             and L==first(lower,residue,D) and U==last(upper,residue,D),
             "native residue, projection CRT, or signed endpoints differ")
        q0=first(FLOOR,a,D)
        p0,p1=first(B,r,D),last(U//q0,r,D)
        need(p0<q0<p1 and p0==LO and U-L>=(D+1)*p1,"projection endpoint width")
        controls=[]
        for p in (p0,p1):
            q=first(max(q0,ceil(L,p)),a,D)
            u=p*q
            need(L<=u<=U and u%D==residue and EL<=E*u<=EU and
                 (C-(13*H*E*u)**2)%27==9,
                 "actual endpoints fail height or sign")
            controls.append((p,q,u,native_square_gates(E*u,native)))
        need(controls[0][0]<controls[0][1] and controls[1][0]>controls[1][1]
             and (p1+D)*q0>U,"original ordering or inclusive cap")
        bands.append(dict(state=z,physical=[L,U],residue=residue,
            owner33_residue=a,owner33_first=q0,first=p0,last=p1,
            endpoints=controls,owner_shapes=[(31,33),(33,31)]))
    need(max(b["last"] for b in bands)==HI and (HI-LO)//D+1==NTERMS,
         "full native projection has different coverage")

    ps=prime_sieve(isqrt(HI))
    need(LO>isqrt(HI),"prime mask may strike its own prime")
    mask=prime_mask(ps)
    prime_half=[]
    for i,v in enumerate(mask):
        if v:
            p=LO+D*i
            if pow(3,2584,p)==p-1:
                prime_half.append(i)
    # Independent reverse modular path checks all addresses, even composites.
    # It has no dependency on the primality sieve during the modular test.
    half_hits=[]
    visits=0
    for p in range(HI,LO-1,-D):
        visits+=1
        if pow(3,2584,p)==p-1:
            half_hits.append((p-LO)//D)
    half_hits.reverse()
    need(visits==NTERMS and [i for i in half_hits if mask[i]]==prime_half,
         "independent half-order traversal disagrees")
    proper,stock_hits=[],[]
    for i in prime_half:
        p=LO+i*D
        assert p>B
        pass_order=all(pow(3,n,p)!=p-1 for n in (152,136))
        need(pass_order==(owner31%p==0),"local cyclotomic equivalence fails")
        (stock_hits if pass_order else proper).append(p)

    t=149873
    need(trial_prime(t,ps,isqrt(HI)) and pow(3,2584,t)==t-1 and
         all(pow(3,k,t)!=t-1 for k in (152,136)) and owner31%t!=0,
         "reduced-stock cofactor adverse changed")
    adverse=projected_adverses(bands[0],native,owner31,owner33,E,mask)
    closed=not stock_hits
    return dict(key=KEY,j=1,receiver=tags[0],anchors=tags,E=E,original_height=[EL,EU],
        u_physical=[lower,upper],bands=bands,native_arms=8,other_arms=0,
        r=R,stride=D,first=LO,last=HI,terms=NTERMS,
        prime_sieve_limit=isqrt(HI),sieve_basis_count=len(ps),
        prime_terms=mask.count(1),prime_mask_sha256=digest(mask),
        half_power_all_hits=len(half_hits),prime_half_hits=len(prime_half),
        half_power_hits_sha256=digest(canonical(half_hits)),
        proper_order_rejections=proper,exact_stock_hits=stock_hits,
        cofactor_adverse=dict(p=t,owner31_mod_p=owner31%t),
        paired_projection_adverses=adverse,excluded=closed,
        independently_covered_bands=list(STATES) if closed else [],
        signed_keys_open=atlas["live_keys"]-int(closed),
        traversal="AP prime sieve plus independent reverse half-power; no progression product")

if __name__=="__main__":
    need(len(sys.argv)==5,"see usage in verifier docstring")
    directory=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(*map(Path,sys.argv[1:]),directory)).decode(),end="")
