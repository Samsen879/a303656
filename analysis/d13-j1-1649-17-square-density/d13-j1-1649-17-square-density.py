#!/usr/bin/env python3
"""
Exact odd-prime square densities and finite signed AP counts.
Native transfer: shallow j=1 (1649,17), auxiliary prime 4297.

Usage in the pinned replay directory:
 python3 -I -B d13-j1-1649-17-square-density.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

Density is Haar probability on the AP index x in Z_p. Substitute the
actual signed AP into the polynomial first. Normalize its common p^c
content and keep the parity c mod 2. A nonzero residue has fixed
valuation and square character. At a simple root mod p, valuation n>=1
has conditional probability (p-1)/p**n; exactly half its leading
units are squares. The conditional square probabilities are
1/(2*(p+1)) for even external parity and p/(2*(p+1)) for odd parity.

For a primitive quadratic with unit leading coefficient A, use
y=2*A*x+B and delta=B^2-4*A*C. Then 4*A*f(x)=y^2-delta and the
affine map preserves Haar measure. If delta has valuation d, split at
2*v(y)<d, >d, and =d. In the first region the unit character is
chi(A); in the second the valuation is d and unit character is
chi(-delta/p^d)*chi(A). At equality (d even), divide out p^d and
apply the nonsingular z^2-delta_unit formula on units. If delta=0,
all nonzero points have even intrinsic valuation and character chi(A).
The isolated zero contributes no Haar mass. For delta_unit !=0,
sum chi(z*z-delta_unit)=-1 by counting
(z-w)*(z+w)=delta_unit, so the ordinary unit branch size is exact.

Finite count: substitute the signed AP into each polynomial, split the
integer index interval by residues modulo p, and normalize the content
on unresolved root branches. Plain unit branches are accepted/rejected
wholesale. A residue r takes the index interval
[ceil((lo-r)/p), floor((hi-r)/p)] inclusively. Every nonempty recursive
child is shorter until it reaches one index, where literal zero is
accepted. Thus real endpoints and equality cases are exact. Multiple
radicands are carried jointly; their densities are not multiplied.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (1649, 17)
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


from fractions import Fraction
from itertools import product
from math import comb

D=279072
P_NATIVE=4297
ATLAS_SHA="5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
CURRENT_SHA="9f3684ab30566534272e2b736c2d17a65f3c89074190045733fe4a2d08d2fb8c"
TILE_SHA="8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"
STATES=(58,77,96,210,229,248)

def vp(n,p):
    need(n!=0,"zero has separate valuation handling")
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def chi(x,p):
    y=pow(x%p,(p-1)//2,p)
    return -1 if y==p-1 else y

def value(f,x,mod=None):
    a=0
    for c in reversed(f):
        a=a*x+c
        if mod is not None:
            a%=mod
    return a

def shift(f,a,d):
    return tuple(sum(f[j]*comb(j,i)*a**(j-i) for j in range(i,len(f)))*d**i
                 for i in range(len(f)))

def trim(f):
    j=len(f)
    while j and f[j-1]==0:
        j-=1
    return tuple(f[:j])

def primitive(f,p,power=0):
    f=trim(f)
    if not f:
        return (),power
    m=min(vp(c,p) for c in f if c)
    return tuple(c//p**m for c in f),(power+m)%2

def local_square(n,p,parity=0):
    if n==0:
        return True
    v=vp(n,p)
    return (v+parity)%2==0 and chi(n//p**v,p)==1

def simple_density(p,parity):
    return Fraction(p if parity else 1,2*(p+1))

def density(f,p,parity=0):
    # Coefficients in increasing degree. Parity tracks a removed constant
    # power of p. Density of an identically zero polynomial is one.
    f,parity=primitive(f,p,parity)
    if not f:
        return Fraction(1)
    c,b,a=(*f,0,0)[:3]
    need(len(f)<=3,"density formula is for degree at most two")
    if a%p==0:
        if b%p==0:
            return Fraction(int(parity==0 and chi(c,p)==1))
        return Fraction((p-1)//2 if parity==0 else 0,p)+simple_density(p,parity)/p
    delta=b*b-4*a*c
    char=chi(a,p)
    if not delta:
        return Fraction(int(parity==0 and char==1))
    d=vp(delta,p)
    unit=delta//p**d
    out=Fraction(0)
    if parity==0 and char==1:
        out+=1-Fraction(1,p**((d+1)//2))
    if (d+parity)%2==0 and chi(-unit,p)==char:
        out+=Fraction(1,p**(d//2+1))
    if d%2==0:
        roots=1+chi(unit,p)
        nonzero=0 if parity else (p-roots-char)//2-int(chi(-unit,p)==char)
        out+=Fraction(nonzero,p**(d//2+1))+roots*simple_density(p,parity)/p**(d//2+1)
    return out

def progression_density(f,p,a,d):
    need(d,"zero AP stride")
    return density(shift(f,a,d),p)

def ap_bounds(a,d,L,U):
    d=abs(d)
    need(d,"zero AP stride")
    return ceil(L-a,d),(U-a)//d

def congruence_count(a,d,L,U,r,m):
    d=abs(d)
    lo,hi=ap_bounds(a,d,L,U)
    if lo>hi:
        return 0
    g=gcd(d,m)
    if (r-a)%g:
        return 0
    q=m//g
    i=((r-a)//g)*pow(d//g,-1,q)%q
    return (hi-i)//q-(lo-1-i)//q

def square_count(polys,p,a,d,L,U):
    d=abs(d)
    lo,hi=ap_bounds(a,d,L,U)
    def rec(fs,lo,hi):
        if lo>hi:
            return 0
        if lo==hi:
            return int(all(local_square(value(f,lo),p,e) for f,e in fs))
        fs=[primitive(f,p,e) for f,e in fs]
        pending=[]
        for f,e in fs:
            if not f:
                continue
            r=tuple(c%p for c in f)
            if not any(r[1:]):
                if e or chi(r[0],p)!=1:
                    return 0
            else:
                pending.append((f,e,r))
        if not pending:
            return hi-lo+1
        out=0
        for r in range(p):
            lo1,hi1=ceil(lo-r,p),(hi-r)//p
            if lo1>hi1:
                continue
            unresolved=[]
            for f,e,reduced in pending:
                v=value(reduced,r,p)
                if v==0:
                    unresolved.append((shift(f,r,p),e))
                elif e or chi(v,p)!=1:
                    break
            else:
                out+=rec(unresolved,lo1,hi1)
        return out
    return rec([(shift(f,a,d),0) for f in polys],lo,hi)

def e_square_poly(q):
    c,b,a=q
    return (c,0,b,0,a)

def fixtures():
    dc,cc=0,0
    for p in (3,5,7):
        M=p**3
        for f in product(range(-2,3),repeat=3):
            low,undecided=0,0
            square={x*x%M for x in range(M)}
            for x in range(M):
                v=value(f,x,M)
                if v==0:
                    undecided+=1
                elif v in square:
                    low+=1
            actual=density(f,p)
            need(Fraction(low,M)<=actual<=Fraction(low+undecided,M),
                 "closed density disagrees with finite precision bounds")
            dc+=1
            for a,d,L,U in ((-5,-2,-9,8),(1,p,-7,15),(0,-p,-1,0),(7,3,5,2)):
                mixed=[f,(-1,1,0)]
                need(square_count(mixed,p,a,d,L,U)==sum(
                    int(all(local_square(value(t,x),p) for t in mixed))
                    for x in range(L,U+1) if (x-a)%abs(d)==0),"exact signed brute check")
                cc+=1
    need(density((0,1),5)==Fraction(5,12) and density((-5,0,1),5)==Fraction(4,5)
         and density((-25,0,1),5)==Fraction(127,150)
         and density((-125,0,1),5)==Fraction(24,25)
         and progression_density((0,1),5,0,5)==Fraction(1,12)
         and progression_density((0,1),5,0,-25)==Fraction(5,12)
         and density((0,0,-1),3)==0
         and square_count([(0,0,-1)],3,0,3,-12,0)==1
         and square_count([(0,0,-1)],3,0,-3,0,12)==1
         and square_count([(0,0,-1)],3,0,3,3,12)==0
         and square_count([(0,1)],3,0,1,0,0)==1
         and square_count([(0,1)],3,0,1,-1,-1)==0,
         "closed singular, simple, or literal equality control")
    return dict(density_enclosure_tests=dc,signed_joint_tests=cc,
                zero_left=True,zero_right=True)

def run(inputs,base,floor_path,receiver_path,root):
    predecessor=json.loads(pin(root/"d13-j1-633313-17-valuation-sieve-receipt.json",
                               "9f3684ab30566534272e2b736c2d17a65f3c89074190045733fe4a2d08d2fb8c"))
    atlas=json.loads(pin(root/"d13-j1-owner31-projection-atlas-receipt.json",
                         "5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"))
    current=json.loads(pin(root/"d13-j1-owner31-55969-17-tile-receipt.json",
                            "8b30122e6ad534670baffa06243a1488f8932cb55ab9ff4d18afe4db5bd99835"))
    stock,orig,old,live,phase=recover(inputs,base,floor_path,KEY)
    g,H,N,A,C,tags=native_receiver(inputs,receiver_path)
    p=P_NATIVE
    need(all(p%c for c in range(2,isqrt(p)+1)) and tags[0]==atlas["receiver"]
         and predecessor["signed_keys_open"]==45 and not predecessor["whole_key_excluded"]
         and tuple(predecessor["key"])!=KEY and old==live
         and [(z,t) for z,t,*_ in live]==[(z,t) for z in STATES for t in ((31,33),(33,31))],
         "p, predecessor, or original live bands differ")
    prefix=next(v for v in current["applied"] if tuple(v["key"])==KEY)
    need(not prefix["cleared_classes"] and current["gcd"]==1,
         "actual signed projection was already retired")
    F,B=orig["original_denominator"],orig["source_floor"]
    EL,EU=orig["original_height"]
    E=F*KEY[0]
    Q=exact(N,E)
    G,J=g*N,13*H # e variable, unit at p
    S=exact(3**92378+g,2)
    Bbig=3**92378
    Uhead=Bbig+exact(C,26)
    C1=C+52*A
    need(g*H*N==S and gcd(E*D,p)==1 and p<B and gcd(G*J,p)==1 and
         F*B**3>EU and E<EL and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2
         and gcd(exact(Q,stock[31]),stock[31])==gcd(exact(Q,stock[33]),stock[33])==1,
         "original signed chart, unit status or exact stock quotient fails")
    quad=[(-G**2,c+2*G*J,-J**2) for c in (C,C1)]
    discs=[f[1]**2-4*f[0]*f[2] for f in quad]
    need(discs==[26**2*(Uhead-Bbig)*(Uhead+g),26**2*(Uhead-g)*(Uhead+Bbig)]
         and discs[0]%p**2==p*148 and vp(discs[0],p)==1 and chi(-J**2,p)==1,
         "receiver discriminants or singular depth")
    pol=[e_square_poly(q) for q in quad]
    ordinary=[]
    singular=[]
    reduced=[tuple(v%p for v in f) for f in pol]
    for e in range(1,p):
        r=[value(f,e,p) for f in reduced]
        if not all(chi(a,p)>=0 for a in r):
            continue
        if 0 in r:
            need(r==[0,225],"another square lift is unresolved")
            singular.append(e)
        else:
            ordinary.append(e)
    need(singular==[1339,2958] and len(ordinary)==2156,
         "exact native unit residue sieve differs")
    for e in singular:
        y=(2*quad[0][2]*e*e+quad[0][1])%p
        need(y==0 and value(pol[0],e,p*p)!=0 and value(pol[0],e,p*p)%p==0,
             "singular branch has a different odd valuation")
    results=[]
    for x,y in zip(live[::2],live[1::2]):
        z,_,L,U,d=x
        r=L%D
        need((z,*x[2:])==(y[0],*y[2:]) and d==D and
             ceil(EL,E)<=L<=U<=EU//E and E*r%32==17 and g%27==0 and
             (C-(13*H*E*r)**2)%27==9,"native cuts or states differ")
        # Count e in the original signed progression, without assuming
        # that e or u has an authentic stock factorization.
        l,h=E*L,E*U
        ed=E*d
        count=lambda R:sum(congruence_count(l,ed,l,h,u,p) for u in R)
        direct=count(ordinary)
        reject=count(singular)
        nonunit=count([0])
        # Generic exact joint counter includes e=0 mod p. Both radicands
        # are square units on that residue, so remove it for true u units.
        need(all(chi(value(f,0,p),p)==1 for f in pol) and
             square_count(pol,p,l,ed,l,h)==direct+nonunit,
             "exact signed finite count disagrees with singular compilation")
        rejected_intervals=[]
        for e in singular:
            i=(e-l)*pow(ed,-1,p)%p
            start=L+D*i
            terms=congruence_count(l,ed,l,h,e,p)
            end=start+(terms-1)*p*D
            need(terms>0 and L<=start<=end<=U and
                 start-p*D<L and U<end+p*D and
                 all(E*u%p==e and value(pol[0],E*u,p*p)%p==0
                     and value(pol[0],E*u,p*p)!=0 for u in (start,end)),
                 "literal prohibited class endpoints differ")
            rejected_intervals.append(dict(e_mod_p=e,u_mod_p=e*pow(E,-1,p)%p,
                first_u=start,last_u=end,step=p*D,count=terms))
        results.append(dict(state=z,original_u=[L,U,D],base_unit_addresses=(U-L)//D+1-nonunit,
            coarse_pass=direct+reject,exact_local_pass=direct,
            singular_removed=reject,rejected_intervals=rejected_intervals))
    return dict(key=KEY,j=1,receiver=tags[0],anchors=tags,aux_prime=p,stock_order_inventory=[[31,33],[33,31]],
        lower_discriminant_valuation=1,lower_discriminant_mod_p2=discs[0]%(p*p),
        lower_X_haar_density=str(density(quad[0],p)),
        exact_joint_e_density=str(Fraction(len(ordinary),p)),
        conditional_unit_density=str(Fraction(len(ordinary),p-1)),
        native_bands=results,total_singular_removed=sum(v["singular_removed"] for v in results),
        total_exact_local_pass=sum(v["exact_local_pass"] for v in results),
        source_counts_scope="original signed u-addresses, before separate stock projections",
        whole_key_excluded=False,signed_keys_open=predecessor["signed_keys_open"],fixtures=fixtures())

if __name__=="__main__":
    need(len(sys.argv)==5,"see replay docstring")
    root=Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    print(canonical(run(*map(Path,sys.argv[1:]),root)).decode(),end="")
