#!/usr/bin/env python3
"""
D13 fixed-U receiver 1694572635, j=1, low-s (279089,17).

Usage:
  python3 -I -B d13-j1-279089-17-owner31.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

INPUTS is the byte-pinned public dependency directory of #3021, with
scope-replay.py from #3021 and singleton-replay.py from #3024.
PR3158 is its public analysis directory containing replay.py and receipt.json.
PR3285_PROOF is that commit's PROOF.md for the authentic stock floor.
PR3038_REPLAY is the public receiver verifier. All needed pins are checked.

Immutable source commits:
  #3021 afce35094cbf8d84491ebf1eda56d9ed6b516f84
  #3024 f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5
  #3038 cb142b18c2ef21124aa16a7814f331f4ce094673
  #3158 40a449374cda7627e899ea4259c0c81f906e428b
  #3214 20a6a2ee0fdcf9dde872c3e5a2a74eb1f6a22c51
  #3285 d92dd047874722ffc07c0d06e0152343e672473d

This is one signed low-s key. No stock-floor computation is repeated.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

FLOOR = 800000008705
KEY_31 = (279089, 17)
KEY_33 = (222241, 1)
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

P_H = "77f06eb15c3ab100dabd02ac57503bf96a643c730de96325844f1fa9c1eb652a"
OMIT_H = "0fcdc9e6c471066388cd099208c58403aab08ce64c74f7471ae07f71c50583ad"
LANE_H = ["d9c4aaa96c6d67051c9701c18c442c6b60cf0f5592a1c054069d91bc1e087da4","51e608ae29314745fe89d19fc6cae3ff5ad888dc99c2e4d990738bc6f90d9a26","950c3cb3e85030149675b87ec9470b01a29bf627ce58f3bd7425533013dd8297","0de3c635e5d0c9a4b9156aa0beb674c7e19e0e00690aea3530e27d595cfdd51b"]
STOCK_H = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
STATES = (58,77,96,210,229,248)

def literal(e, native):
    g,H,N,A,C,_ = native
    k,rem = divmod(N,e)
    if rem:
        return {"N_mod_e":rem}
    trace = g*k-13*H*e
    radicands = [C-trace*trace,C+52*A-trace*trace]
    return {"k":k,
            "radicands":radicands,
            "squares":[v>=0 and isqrt(v)**2==v for v in radicands]}

def lane_product(p0, step, n, lane, M):
    hi = n-1-(n-1-lane)%4
    ans = 1
    count = 0
    for i in range(hi,lane-1,-128):
        local = list(range(i,max(lane-1,i-128),-4))
        need(all(k%4==lane for k in local), "mixed traversal lane")
        ans = ans*prod(p0+step*k for k in local)%M
        count += len(local)
    need(count==(hi-lane)//4+1 and hi<n<=hi+4, "incomplete residue class")
    return ans,(lane,hi,count)

def run(inputs, base, floor_path, receiver_path):
    stock,archived,old,live,phase = recover(inputs,base,floor_path,KEY_31)
    native = native_receiver(inputs,receiver_path)
    M = stock[31]
    expected = exact((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
    need(M==expected and M.bit_length()==3635 and hnum(M)==STOCK_H
         and pow(3,5168,M)==1
         and all(gcd(pow(3,5168//j,M)-1,M)==1 for j in (2,17,19)),
         "wrong reduced owner31 stock")
    need([(z,role) for z,role,*_ in old]==
         [(z,role) for z in STATES for role in ((31,33),(33,31))]
         and [(z,role) for z,role,*_ in live]==[(z,(31,33)) for z in STATES],
         "signed stock allocations changed")
    F = archived["original_denominator"]
    EL,EU = archived["original_height"]
    B = archived["source_floor"]
    E = F*KEY_31[0]
    L0,U0 = ceil(EL,E),EU//E
    need((E,L0,U0)==(12337758759026282617996686547423793,
         490554324477291210043541,501104361167591340659064),
         "wrong original quotient or physical height")
    Q = exact(native[2],E)
    need(gcd(exact(Q,M),M)==1 and gcd(exact(Q,stock[33]),stock[33])==1
         and F*B**3>EU and E<EL, "wrong native quotient stock or multiplicity cap")
    rows = []
    for z,_,L,U,D in live:
        r = L%D
        # p=1 mod 323 from owner31's order. q=1 mod 864 from owner33's
        # order and reciprocity. Their product has the native band residue r.
        a = 1+864*((z-1)*pow(864,-1,323)%323)
        c = 1+323*((r-1)*pow(323,-1,864)%864)
        need(D==279072 and c==124033 and r==(a*c)%D and r%32==1 and r%27==22
             and a%16416==1 and a%323==z and a%17 in range(6,12)
             and L==first(L0,r,D) and U==last(U0,r,D) and (E*r)%32==17,
             "wrong literal band, orientation, or canonical residue")
        q0 = first(FLOOR,a,D)
        p0,p1 = first(B,c,D),last(U//q0,c,D)
        need(p0<=p1<q0 and isqrt(U)<FLOOR and U-L>=(D+1)*p1,
             "height projection is insufficient")
        num = (p1-p0)//D+1
        # For any p in the interval, q0 works if p*q0>=L. Otherwise
        # the interval [ceil(L/p), floor(U/p)] has at least D integers.
        for p in (p0,p1):
            q = first(max(q0,ceil(L,p)),a,D)
            need(p<q and L<=p*q<=U and (p*q)%D==r and q%16416==1,
                 "inclusive endpoint has no matching partner")
        need((p1+D)*q0>U,"next smaller-factor address should fail")
        rows.append((z,p0,p1,num,q0))
    n = max(r[3] for r in rows)
    need({r[1] for r in rows}=={296728730401} and n==1181243
         and [(z,n-count) for z,_,_,count,_ in rows]==
         [(z,int(z==77)) for z in STATES], "wrong exact six-band union")
    p0 = rows[0][1]
    pn = p0+(n-1)*D
    need(pn == 626380297825, "wrong actual last address")
    # Independent forward modular and reverse four-class chunk products.
    full = 1
    for i in range(n):
        if i==n-1:
            omit = full
        full = full*(p0+D*i)%M
    lanes = [lane_product(p0,D,n,l,M) for l in range(4)]
    need(sum(span[2] for _,span in lanes)==n and
         prod(v for v,_ in lanes)%M==full and [hnum(v) for v,_ in lanes]==LANE_H,
         "complete independent folds differ")
    omit_lanes = [lane_product(p0,D,n-1,l,M) for l in range(4)]
    need(sum(span[2] for _,span in omit_lanes)==n-1 and
         prod(v for v,_ in omit_lanes)%M==omit and
         full!=omit and omit*pn%M==full and hnum(omit)==OMIT_H,
         "omitted final address failed independent comparison")
    need(hnum(full)==P_H and gcd(full,M)==gcd(omit,M)==1, "stock nonunit or product mismatch")
    # Actual arithmetic projection with two prime factors and no stock ownership.
    p,q = 296732358337,1653188743873
    u = p*q
    need(all(t%2 and all(t%d for d in range(3,isqrt(t)+1,2)) for t in (p,q))
         and u==490554594745617949219201 and live[0][2]<=u<=live[0][3]
         and (u-live[0][2])%D==0 and p%279072==124033
         and gcd(p,M)==gcd(q,stock[33])==1
         and literal(E*u,native)=={
             "N_mod_e":3435916675347373799924571703255962575731919607722866034967},
         "original adverse changed")
    return dict(j=1,key=KEY_31,receiver=1694572635,anchors=native[-1],
        E=E,physical=[L0,U0],allocation=[31,33],bands=rows,
        n=n,step=D,first=p0,last=pn,product_sha256=P_H,
        lane_sha256=LANE_H,stock31_sha256=STOCK_H,gcd=1,nonunits=[],
        omit=dict(covered=[0,n-1],gap=[n-1,n],partial_gcd=1,
                  whole_gcd=None,product_sha256=OMIT_H),
        adverse=dict(p=p,q=q,u=u,**literal(E*u,native)),excluded=True)

if __name__=="__main__":
    need(len(sys.argv)==5, "see usage in verifier docstring")
    print(canonical(run(*map(Path,sys.argv[1:]))).decode(),end="")
