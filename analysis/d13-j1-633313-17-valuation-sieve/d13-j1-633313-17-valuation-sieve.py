#!/usr/bin/env python3
"""
Native 17-adic order-depth sieve for the live shallow key (633313,17).

Run:
 python3 -I -B d13-j1-633313-17-valuation-sieve.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

For e=E*u, set Q=N/E, G=g*Q, J=13*H*E. The literal trace is
T=G/u-J*u. On 17-adic units the cleared radicands
P_j(u)=C_j*u^2-(G-J*u^2)^2 (C_0=C, C_1=C+52*A)
are squares if the original radicands are, because multiplication by
u^2 is by a square unit. This remains valid when E is not a unit.

If P_0 has a simple root alpha on a fixed class modulo 17, finite
Hensel lifts of alpha are unique. For u != alpha on this class,
v(P_0(u))=v(u-alpha); after removing this power its leading unit is
P_0'(alpha)*(u-alpha)/17^v modulo 17. This follows by factoring the
difference P_0(u)-P_0(alpha) in the 17-adic integers. The square gate
requires even valuation and a square leading unit. A unit square
P_1 mod 17 already imposes no further 17-adic condition.

For this signed key the native owner order 5168 fixes each factor
p=1+5168*k. A singleton gives (u-1)/17 = 304*k. A pair gives
(u-1)/17 = 304*(k+l)+17*304^2*k*l. These relations compile the lifted
square gate directly into multiplier CRT classes before any order or
stock test. The replay never evaluates a candidate order progression.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (633313, 17)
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

def prime_sieve(B):
    bits=bytearray(b"\1")*(B+1)
    bits[0:2]=b"\0\0"
    for j in range(2,isqrt(B)+1):
        if bits[j]:
            bits[j*j::j]=b"\0"*((B-j*j)//j+1)
    return [p for p in range(2,B+1) if bits[p]]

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
LATEST_SHA="428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95"
PARTIAL_SHA="aaf15afa0c45358110e1beaac4a2e66d6546b3bb4016a752e1a5eec99611fc8f"
LAST_FLOOR_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"
D,p,M=279072,17,4913
ORDER=5168
Q1=304
STOCK_H="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"

def crt(a,d,b,e):
    g=gcd(d,e)
    need((a-b)%g==0,"incompatible congruence lift")
    t=e//g
    return (a+d*((b-a)//g*pow(d//g,-1,t)%t))%(d*t),d*t

def val(n,p):
    need(n!=0,"zero valuation must be handled separately")
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

def polynomial(C,G,J,x,mod):
    y=x*x%mod
    return (C%mod*y-((G%mod)-(J%mod)*y)**2)%mod

def derive(C,G,J):
    P=lambda u,d: polynomial(C,G,J,u,d)
    derivative=(2*C+4*J*(G-J))%p
    need(P(1,p)==0 and derivative!=0,"not a simple native lower root")
    a=1
    roots=[a]
    d=p
    for _ in range(2):
        j=(-exact(P(a,d*p),d)*pow(derivative,-1,p))%p
        a+=j*d
        d*=p
        need(P(a,d)==0,"Hensel child is not an exact root")
        roots.append(a)
    return roots,derivative

def prove_order(P1,stock):
    need(hnum(stock)==STOCK_H and pow(3,ORDER,stock)==1 and
         all(gcd(pow(3,ORDER//r,stock)-1,stock)==1 for r in (2,17,19)),
         "primitive owner31 order")
    need(P1%p==8 and (ORDER//p)==Q1 and gcd(p,Q1)==1,"unit upper radicand or order factor")

def two_projection_controls(E,N,C,C1,G,J,stock,L,U,r,lifts):
    B=296728550909
    ca=31009
    cb=r*pow(ca,-1,D)%D
    classes=lambda a: a%323==1 and (a%32==1)==(a%3==1)
    need(classes(ca) and classes(cb),"expected actual owner31 local classes")
    # Force both normalized multipliers to be zero mod 17.
    pa,dp=crt(ca,D,1,p*p)
    qa,dq=crt(cb,D,1,p*p)
    cap=isqrt(U//B)
    basis=prime_sieve(cap)
    pair=None
    for x in range(first(B,pa,dp),first(B,pa,dp)+100*dp,dp):
        if not trial_prime(x,basis,cap):
            continue
        z=first(max(B,x+1,ceil(L,x)),qa,dq)
        for y in range(z,min(z+100*dq,U//x+1),dq):
            if trial_prime(y,basis,cap):
                pair=x,y
                break
        if pair:break
    need(pair is not None,"bounded two-prime native adverse failed")
    x,y=pair
    u=x*y
    f=polynomial(C,G,J,u,p*p)
    need(L<=u<=U and u%D==r and E*u%32==17 and u%289==1 and
         x%289==y%289==1 and f%17==0 and f!=0 and N%(E*u)!=0 and
         gcd(x,stock)==gcd(y,stock)==1,
         "literal native high-depth adverse mismatch")
    # Keep the same first factor and replace its partner by an allowed unit
    # lift whose lower square has valuation exactly two.
    target=lifts[0]
    need(target!=1344,"positive local control must be off the root child")
    qb,dq=crt(cb,D,target*pow(x,-1,M)%M,M)
    z=first(max(B,x+1,ceil(L,x)),qb,dq)
    ok=None
    for t in range(z,min(z+128*dq,U//x+1),dq):
        if trial_prime(t,basis,cap):
            ok=t
            break
    need(ok is not None,"bounded locally feasible projection control failed")
    v=x*ok
    residue=[polynomial(q,G,J,v,M) for q in (C,C1)]
    squares={a*a%M for a in range(M)}
    need(L<=v<=U and v%D==r and E*v%32==17 and v%M==target and
         val(residue[0],17)==2 and all(r in squares for r in residue)
         and val(ok-1,p)==1 and N%(E*v)!=0 and gcd(ok,stock)==1,
         "admitted local lift does not verify")
    return dict(forbidden_high_depth=dict(p=x,q=y,u=u,lower_mod289=f,
                 N_mod_e=N%(E*u)),
                allowed_local_lift=dict(p=x,q=ok,u=v,radicands_mod4913=residue,
                 N_mod_e=N%(E*v)))

def run(inputs,base,floor_path,receiver_path,root):
    latest=json.loads(pin(root/"d13-j1-111361-17-cross-owner-order-receipt.json",LATEST_SHA))
    recent=json.loads(pin(root/"d13-j1-443713-17-capped-order-receipt.json",PARTIAL_SHA))
    floor=json.loads(pin(root/"d13-j1-owner31-55969-17-tile-receipt.json",LAST_FLOOR_SHA))
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",ATLAS_SHA))
    stock,original,old,live,phase=recover(inputs,base,floor_path,KEY)
    g,H,N,A,C,tags=native_receiver(inputs,receiver_path)
    need(latest["excluded"] and latest["signed_keys_open"]==45 and
         tuple(latest["key"])!=KEY and not recent["whole_key_excluded"] and recent["signed_keys_open"]==45
         and floor["gcd"]==1 and all(tuple(a["key"])!=KEY for a in floor["applied"]),
         "current signed inventory changed")
    original_atlas=next(v for k,v in atlas["by_key"] if tuple(k)==KEY)
    need(old==live and [(z,o) for z,o,*_ in live]==[(1,(31,)),(1,(31,31))]
         and original_atlas["rows"]==2 and original_atlas["non31"]==0,
         "unaccounted native signed shape")
    _,_,L,U,d=live[0]
    need(live[0][2:]==live[1][2:],"singleton vs pair signed band differs")
    E=original["original_denominator"]*KEY[0]
    Q=exact(N,E)
    G,J=g*Q,13*H*E
    C1=C+52*A
    EL,EU=original["original_height"]
    B=original["source_floor"]
    r=L%D
    need(d==D and L==first(ceil(EL,E),r,D) and U==last(EU//E,r,D) and
         r%17==1 and E*r%32==17 and g%27==0 and (C-(13*H*E*r)**2)%27==9 and
         F_region(original,E,g,H,N,C) and gcd(exact(Q,stock[31]),stock[31])==1,
         "original physical chart or native stock mismatch")
    prove_order(polynomial(C1,G,J,1,p),stock[31])
    need((G%M,J%M,C%M,C1%M)==(1445,2774,638,289),
         "wrong pinned receiver 17-adic coefficients")
    roots,derivative=derive(C,G,J)
    need(roots==[1,188,1344] and derivative==16,"unexpected simple-root digits")
    beta=(roots[1]-1)//17
    beta_k=beta*pow(Q1,-1,17)%17
    need(beta==11 and beta_k==3,"forced native multiplier depth")
    sq={x*x%M for x in range(M)}
    lifts=[u for u in range(1,M,p) if all(polynomial(c,G,J,u,M) in sq for c in (C,C1))]
    predicted=[x for x in range(188,M,289)
               if derivative*((x-roots[-1])//289)%17 in {u*u%17 for u in range(17)}]
    need(lifts==predicted==[188,766,1055,1344,1633,1922,2500,3656,3945],
         "independent finite lift enumeration disagrees with derivative")
    b=[(u-1)//17 for u in lifts]
    tables=[]
    n=(U-L)//D+1
    for u in lifts:
        i=exact_mod(u-L,17)*pow(D//17,-1,289)%289
        a=L+D*i
        last_i=i+289*((n-1-i)//289)
        q=L+D*last_i
        need(a%M==q%M==u and L<=a<=q<=U and
             n>=i and a-289*D<L and q+289*D>U,
             "CRT index endpoints differ")
        tables.append(dict(u_residue=u,i_residue=i,first=a,last=q,
                          count=(last_i-i)//289+1,deep_root=(u==roots[-1])))
    # Every p=1+5168*k has singleton multiplier k in these nine classes.
    single=[v*pow(Q1,-1,289)%289 for v in b]
    # For a pair, each fixed k yields precisely nine classes for l; use
    # the affine inverse in Z/289Z and compare with the forward relation.
    partner_example=[]
    for k in range(289):
        s=(Q1+17*Q1*Q1*k)%289
        expected={ (t-Q1*k)*pow(s,-1,289)%289 for t in b }
        direct={l for l in range(289) if (Q1*(k+l)+17*Q1*Q1*k*l)%289 in b}
        need(len(expected)==9 and expected==direct and all((k+l)%17==3 for l in direct),
             "order-multiplier affine CRT control")
        if k==0:partner_example=sorted(direct)
    need(all(k%17==3 for k in single) and P_odd_depth_at1(C,G,J),
         "whole forbidden valuation class not detected")
    keep=sum(x["count"] for x in tables)
    need(n==16659502265431423 and keep==518808029027277,"exact original band count")
    return dict(j=1,key=KEY,receiver=tags[0],state=1,anchors=tags,
        whole_key_excluded=False,signed_keys_open=latest["signed_keys_open"],
        owner_shapes=[(31,),(31,31)],band=[L,U,D],E=E,
        native_u_before=n,native_u_passing_17_cubed=keep,native_u_removed=n-keep,
        dyadic_diagonal_impossible=(r%32==17),
        simple_lift=dict(roots=roots,derivative=derivative,allowed_mod4913=tables),
        singleton_order_multiplier_allowed_mod289=sorted(single),
        pair_order_multiplier_sum_mod17=beta_k,example_partner_k0_mod289=partner_example,
        excluded_plain_singleton_depth="v17(p-1)>=2",
        excluded_plain_pair_depth="v17(p-1)>=2 and v17(q-1)>=2",
        controls=two_projection_controls(E,N,C,C1,G,J,stock[31],L,U,r,lifts),
        order_vs_stock="both congruence-lift controls have gcd one with the reduced stock")

def exact_mod(n,d):
    q,r=divmod(n,d)
    need(r==0,"incompatible original AP at auxiliary prime")
    return q

def F_region(a,E,g,H,N,C):
    F=a["original_denominator"]
    B=a["source_floor"]
    EL,EU=a["original_height"]
    return (F*B**3>EU and E<EL and g*N>13*H*EU**2 and
            (g*N-13*H*EL**2)**2<C*EL**2)

def P_odd_depth_at1(C,G,J):
    v=polynomial(C,G,J,1,289)
    return v%17==0 and v!=0

if __name__=="__main__":
    need(len(sys.argv)==5,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(*map(Path,sys.argv[1:]),root)).decode(),end="")
