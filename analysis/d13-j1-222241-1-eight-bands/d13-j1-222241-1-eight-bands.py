#!/usr/bin/env python3
"""
D13 fixed-U receiver 1694572635, shallow (222241,1) floor accounting only.

Usage:
  python3 -I -B d13-j1-222241-1-eight-bands.py INPUTS PR3158 PR3285_PROOF PR3038_REPLAY

INPUTS is the byte-pinned public dependency directory of #3021, plus
scope-replay.py from #3021 and singleton-replay.py from #3024.
PR3158 is its public analysis directory containing replay.py and receipt.json.
PR3285_PROOF is that commit's PROOF.md for the reduced owner33 stock floor.
PR3038_REPLAY authenticates the original two receivers and squares.

Immutable commits:
  #3021 afce35094cbf8d84491ebf1eda56d9ed6b516f84
  #3024 f7374a6c5d7aff25f8ce552fa571e3fcb684a1b5
  #3038 cb142b18c2ef21124aa16a7814f331f4ce094673
  #3158 40a449374cda7627e899ea4259c0c81f906e428b
  #3200 03bb3a387bfc74ae691a19a558b9770d0f2b9a04
  #3285 d92dd047874722ffc07c0d06e0152343e672473d

No singleton is tested or retired. This is one original signed key.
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

STATES = (20,39,115,134,172,191,267,286)
AFTER = "521c37cf8f8541fbdb8167576554c509a4be4da8bb44e937113f365b569abf52"

def run(inputs, base, floor_path, receiver_path):
    stock,archived,old,live,phase = recover(inputs,base,floor_path,KEY_33)
    g,H,N,A,sigma,tags = native_receiver(inputs,receiver_path)
    F = archived["original_denominator"]
    EL,EU = archived["original_height"]
    E = F*KEY_33[0]
    L0,U0 = ceil(EL,E),EU//E
    need((E,L0,U0)==(9824664692498665570145013293200417,
         616035366399731492028212,629284043240904692082908),
         "wrong original denominator or inclusive physical height")
    Q = exact(N,E)
    need(all(gcd(exact(Q,stock[b]),stock[b])==1 for b in (30,33))
         and gcd(stock[30],stock[33])==1 and E<EL
         and F*archived["source_floor"]**3>EU and g%27==0,
         "wrong native stock ownership, phase, or multiplicity")
    need(FLOOR*FLOOR>U0, "stock floor too small for whole original signed key")
    need([(z,role) for z,role,*_ in old]==
         [(z,role) for z in STATES for role in ((30,),(33,),(33,33))]
         and [(z,role) for z,role,*_ in live]==
         [(z,role) for z in STATES for role in ((30,),(33,))]
         and digest(canonical([[z,list(role)] for z,role,*_ in live]))==AFTER,
         "native owner census differs")
    bands, removed, omission = [], [], []
    for (z,b,L,U,D),(w,c,Lo,Hi,step),pair in zip(live[::2],live[1::2],old[2::3]):
        az,role,a,bound,d = pair
        need((z,b,w,c,L,U,D)==(w,(30,),z,(33,),Lo,Hi,step)
             and (az,role,a,bound,d)==(z,(33,33),L,U,D)
             and L0<=L<=U<=U0 and L-D<L0 and U+D>U0
             and D==279072 and (U-L)%D==0,
             "band mismatch, including pair accounting")
        for v in (L,U):
            need(v%27==1 and v%323==z and v%16416==1 and E*v%32==1
                 and (sigma-(13*H*E*v)**2)%27==9,
                 "original phase or sign at closed endpoint")
        P = [(i,j) for i in range(6,12) for j in range(6,12) if i*j%17==z%17]
        if z==191:
            need(P==[(8,9),(9,8)],"wrong state191 physical roles")
        if z==115:
            need(P==[(8,8),(9,9)],"wrong state115 physical classes")
        need(FLOOR*FLOOR>U,"band pair not excluded by stock floor")
        bands.append((z,L,U,D,(U-L)//D+1,[30,33]))
        removed.append((z,[33,33],P))
    count = sum(b[4] for b in bands)
    need(count==379792364441382870 and len(live)==16 and len(removed)==8,
         "wrong numerical union or owner count")
    expected = {(z,h) for z in STATES for h in (30,33)}
    for item in sorted(expected):
        z,b=item
        remaining = expected-{item}
        need(expected-remaining=={item} and (z,63-b) in remaining,
             "omission should reopen exactly its stock-labelled branch")
        omission.append((z,b))
    row = next(w for w in phase["windows"] if tuple(w["key"])==KEY_33)
    need(row["open_orientation_count"]==16 and row["refined"]==count,
         "signed key must remain open")
    return dict(j=1,key=KEY_33,receiver=1694572635,anchors=tags,E=E,
        physical=[L0,U0],floor33=FLOOR,min_pair=FLOOR*FLOOR,
        excluded_pair_rows=removed,open_singleton_bands=bands,
        distinct_projected_integers=count,open_typed=16,
        missing_singleton_controls=omission,open_sha256=AFTER,key_excluded=False)

if __name__=="__main__":
    need(len(sys.argv)==5, "see usage in verifier docstring")
    print(canonical(run(*map(Path,sys.argv[1:]))).decode(),end="")
