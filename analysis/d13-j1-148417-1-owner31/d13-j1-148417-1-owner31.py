#!/usr/bin/env python3
"""
Exact shallow D13 (148417,1), j=1, fixed receiver 1694572635.

Usage:
  python3 -I -B d13-j1-148417-1-owner31.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

INPUTS is the public dependency directory of #3021, with scope-replay.py
from #3021 and singleton-replay.py from #3024. PR3158 is its public
analysis directory with replay.py and receipt.json. PR3285_PROOF is the
public PROOF.md. PR3038_REPLAY is that commit's receiver replay.py.

Immutable sources:
  #3021 afce35094cbf8d84491ebf1eda56d9ed6b516f84
  #3024 f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5
  #3038 cb142b18c2ef21124aa16a7814f331f4ce094673
  #3158 40a449374cda7627e899ea4259c0c81f906e428b
  #3214 20a6a2ee0fdcf9dde872c3e5a2a74eb1f6a22c51
  #3285 d92dd047874722ffc07c0d06e0152343e672473d

Only the sign-1 shallow key is closed. Neither the earlier owner31
progression nor the computations establishing the owner33 floor are rerun.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY = (148417, 1)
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

STATES = (58,77,229,248)
STOCK31_H = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
P_H = "7a799716b076a999007b24c4d6a6b1cc9e245cf8b16d55b01e0cd6b0020ee65c"
OMIT_H = "8bc1a3281b45346d35d20d6345985a1122268247c6b830817c097dc7e9c8bba2"
LANE_H = ["2c66fa0777680a691284cabaeff9f81564c04ab6bcca2ef615c687054181968c","2e2e5294f9e9982636615c0be3cd3684867061b8a65416e41559b1ae0649d45b","da22348c3a2fb127a52ba899fc5a216b3e74de18ed17a011bdefeb3970332764","346733a734dadec53cd7adea84a419294f57911c7035697d1cc3af3db75afed1","3355109860801db64b7d7f1498f749143044d5c4283264d5d10c12cf64b4e742","cf4b404bad4704bd631a1eefa25f85d9348a68445a5cbf05dcef2e052824e0dc","c70751fa922d0baac5e992699784e96aa5cd493ad58d02d06659c7425a4da0f3","c7f73943b3570d5719c8f91f50d0df77463a3be43184fbe6e7b371ee68cdc468"]
SOURCE_ROLES = "dc8a2181134ad5d398a458968b71b4e6429a58efa76f6762442eb6b970486784"
CONTROLS = (
    (296729226529,3108750713857,4979180006230188625219110943548005773373953811864682844421),
    (1177865856961,800002569601,116030690809297654372484228111050118972777669074239335587),
)

def literal(e, native):
    g,H,N,A,C,_ = native
    k,rem = divmod(N,e)
    if rem:
        return {"N_mod_e":rem}
    trace = g*k-13*H*e
    r = [C-trace**2,C+52*A-trace**2]
    return {"k":k,"radicands":r,
            "squares":[v>=0 and isqrt(v)**2==v for v in r]}

def square_gates(e, native):
    g,H,N,A,C,_ = native
    out={}
    for p in (17,19):
        need(gcd(e,p)==1, "unit formula used on an invalid denominator")
        trace = (g*N*pow(e,-1,p)-13*H*e)%p
        r = [(b-trace**2)%p for b in (C,C+52*A)]
        need(all(x in {a*a%p for a in range(p)} for x in r),
             "one of the two literal square gates fails")
        out[p]=r
    return out

def prime(n):
    return n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2))

def fore(p,step,n,M):
    value=1
    for j in range(0,n,47):
        end=min(n,j+47)
        block=[p+i*step for i in range(j,end)]
        if end==n:
            without=value*prod(block[:-1])%M
        value=value*prod(block)%M
    return value,without

def reverse_tile(p,step,n,r,M):
    hi=n-1-(n-1-r)%8
    count=0
    value=1
    for j in range(hi,r-1,-8*32):
        stop=max(j-8*32,r-1)
        indices=range(j,stop,-8)
        value=value*prod(p+i*step for i in indices)%M
        count+=len(indices)
    need(hi<n<=hi+8 and count==(hi-r)//8+1, "reverse lane coverage")
    return value,(r,hi,count)

def run(inputs,base,floor_path,receiver_path):
    stock,archived,old,live,phase=recover(inputs,base,floor_path,KEY)
    native=native_receiver(inputs,receiver_path)
    g,H,N,A,C,tags=native
    F, B=archived["original_denominator"],archived["source_floor"]
    EL,EU=archived["original_height"]
    E=F*KEY[0]
    physical=(ceil(EL,E),EU//E)
    need((E,*physical)==(6561108254852050017432482925908929,
         922457103054520213451571,942295795319282155502385),
         "wrong original denominator or physical bounds")
    need(g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
         "wrong signed physical component")
    need(F*B**3>EU and E<EL, "initial multiplicity cap fails")
    Q=exact(N,E)
    M=stock[31]
    expected=exact((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
    need(M==expected and hnum(M)==STOCK31_H and M.bit_length()==3635
         and gcd(M,stock[33])==1 and gcd(exact(Q,M),M)==1
         and gcd(exact(Q,stock[33]),stock[33])==1 and pow(3,5168,M)==1
         and all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19)),
         "wrong reduced primitive stock or original quotient")
    need(old==live and [(z,role) for z,role,*_ in live]==
         [(z,role) for z in STATES for role in ((31,33),(33,31))]
         and digest(canonical([[z,list(role)] for z,role,*_ in live]))==SOURCE_ROLES,
         "original live allocations differ")
    bands=[]
    for x,y in zip(live[::2],live[1::2]):
        z,_,L,U,D=x
        need((z,*x[2:])==(y[0],*y[2:]), "the two roles give different signed cuts")
        r=L%D
        c=1+323*((r-1)*pow(323,-1,864)%864) # owner31: 1 mod 323
        a=1+864*((z-1)*pow(864,-1,323)%323) # owner33: 1 mod 864
        need(D==279072 and c==62017 and r==(c*a)%D and a%16416==1
             and r%27==25 and r%32==1 and r%323==z and E*r%32==1
             and L==first(physical[0],r,D) and U==last(physical[1],r,D),
             "signed band residue or clipped endpoint")
        q0=first(FLOOR,a,D)
        p0,p1=first(B,c,D),last(U//q0,c,D)
        need(p0<q0<p1 and U-L>=(D+1)*p1,
             "cannot project full closed interval")
        controls=[]
        for p in (p0,p1):
            q=first(max(q0,ceil(L,p)),a,D)
            u=p*q
            need(L<=u<=U and u%D==r and EL<=E*u<=EU
                 and (C-(13*H*E*u)**2)%27==9,
                 "an endpoint misses a native cut or the shallow phase")
            controls.append((p,q,u,square_gates(E*u,native)))
        need(controls[0][0]<controls[0][1] and controls[1][0]>controls[1][1]
             and (p1+D)*q0>U, "endpoint orientation or exclusivity differs")
        bands.append(dict(state=z,physical=[L,U],residue=r,
            owner33_residue=a,owner33_first=q0,first=p0,last=p1,
            terms=(p1-p0)//D+1,endpoint_controls=controls))
    p0,pn=296728668385,1177869484897
    n=(pn-p0)//D+1
    need(n==3157397 and {x["first"] for x in bands}=={p0}
         and max(x["last"] for x in bands)==pn
         and [x["terms"] for x in bands]==[n,n-1,n,n-1],
         "unexpected arithmetic progression union")
    need((62017-124033)%D!=0,"prior signed key CRT intersection should be empty")
    full,omitted=fore(p0,D,n,M)
    lanes=[reverse_tile(p0,D,n,j,M) for j in range(8)]
    missing=[reverse_tile(p0,D,n-1,j,M) for j in range(8)]
    need(prod(a for a,_ in lanes)%M==full and sum(v[2] for _,v in lanes)==n
         and [hnum(a) for a,_ in lanes]==LANE_H and hnum(full)==P_H,
         "exact tiling or product disagrees")
    need(prod(a for a,_ in missing)%M==omitted and sum(v[2] for _,v in missing)==n-1
         and hnum(omitted)==OMIT_H and omitted!=full and omitted*pn%M==full,
         "actual last term omission does not replay")
    need(gcd(full,M)==gcd(omitted,M)==1,
         "nonunit found: stop and inspect original N/e and both literal squares")
    projected=[]
    for i,(p,q,v) in enumerate(CONTROLS):
        u=p*q
        band=bands[0]
        need(prime(p) and prime(q) and (p<q)==(i==0) and
             band["physical"][0]<=u<=band["physical"][1] and u%D==band["residue"]
             and p%D==62017 and q%D==band["owner33_residue"] and q>=FLOOR
             and gcd(p,M)==gcd(q,stock[33])==1 and literal(E*u,native)=={"N_mod_e":v},
             "paired arithmetic projection / invalid-stock control changed")
        projected.append(dict(owner31=p,owner33=q,u=u,N_mod_e=v,
                              residues=square_gates(E*u,native)))
    return dict(key=KEY,j=1,receiver=1694572635,anchors=tags,excluded=True,
        signed_physical=physical,E=E,bands=bands,first=p0,last=pn,step=D,terms=n,
        stock31_sha256=STOCK31_H,product_sha256=P_H,gcd=1,nonunits=[],
        prior_crt_intersection="empty",reverse_lanes=[x[1] for x in lanes],
        lane_sha256=LANE_H,role_sha256=SOURCE_ROLES,
        omission=dict(covered=[0,n-1],gap=[n-1,n],sha256=OMIT_H,partial_gcd=1,
                      whole_gcd=None,open_bands=[58,229]),
        projected_adverses=projected)

if __name__=="__main__":
    need(len(sys.argv)==5, "see usage in the verifier docstring")
    print(canonical(run(*map(Path,sys.argv[1:]))).decode(),end="")
