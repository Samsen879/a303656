#!/usr/bin/env python3
"""Audit the fixed-receiver, narrow-bridge tau=0, J=1 signed phase-9 cell."""
from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from subprocess import run

W451 = "2b3843ba501940f635985fe1e062ba69ba9084c27d1301c1b6bc7f95ec54d19f"
W452 = "af714d1a2051bb7937ba7e8ae5a81d607ee0ac5ae189c437d9b333ee2271c237"
HEIGHT = (
    234051456706615291639578074004352521644545954588664249134953,
    239085051015062348732344062528743825803410634621219113116878,
)
PHASE = (3909316993,21660435281)
PHASE_MOD = 32*3**19
NEAR = 237685399589062210150240082684573094316238411595495420519649
FLOOR_CAP = 2**42
COFACTOR_CAP = 2**48
FLOOR_RECEIPTS = {
    29:(1796587627,652069364,"c1edce4df2749bb2dabe085bf7cc3b60cb8e39f237d1a758895a706e0f313340"),
    30:(1607473140,579617324,"c28698b09536ef2590184746ba9ceece6658c2b69fe17792e6099c58be2528e1"),
    31:(851015191,217356404,"87b562813a3f95b4b2107204be6f306afcc582ce333a51902276d8885eaecd7e"),
    32:(598862542,217356317,"05f4abdd9d5f51a5dc28e72464519790c4c24b6dadafc0e570ee8a8797ddd8ab"),
    33:(535824380,193205852,"e0ba523fd40da77eefc9c62c1accc4ed8337aa1977276495a4aa3d4740f47983"),
    35:(94557243,36225963,"62330da40f102769365bee8b14c508258358f4da57b7d25263152341dd0bd4cb"),
}


def pinned(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data


def ceil(n, d):
    return -(-n//d)


def certify_markers(markers):
    data = (
        (14,((2,6),(3,2),(5,1),(17,1),(16288673,1))),
        (5,((2,5),(3,2),(17,1),(35839,1),(14022781,1),(7717664509,1))),
        (10,((2,6),(3,3),(7,1),(17,1),(269572596143,1))),
    )
    for p, (a,factors) in zip(markers,data):
        assert p-1 == prod(q**v for q,v in factors)
        for q,_ in factors:
            assert q>=2 and all(q%d for d in range(2,isqrt(q)+1))
            assert gcd(pow(a,(p-1)//q,p)-1,p)==1
        assert pow(a,p-1,p)==1


def table(rows):
    result = defaultdict(list)
    for v in rows:
        result[v%PHASE_MOD].append(v)
    return result


def pure_join(left, right):
    rows = table(right)
    hits = []
    for x in left:
        inverse = pow(x,-1,PHASE_MOD)
        lo,hi = ceil(HEIGHT[0],x),HEIGHT[1]//x
        for phase in PHASE:
            candidates = rows.get(phase*inverse%PHASE_MOD,())
            a = bisect_left(candidates,lo)
            b = bisect_right(candidates,hi)
            hits.extend(x*y for y in candidates[a:b])
    return tuple(sorted(hits))


def full_square(k,N,H,g,A,sigma):
    e,remainder = divmod(N,k)
    assert remainder == 0
    t,d = H*k,g*e
    assert t*d == H*g*N and gcd(d,H)==1
    T=t-13*d
    lower=sigma-T*T
    upper=lower+52*A
    assert T>0 and lower>0
    L,M=-isqrt(lower),isqrt(upper)
    roots = L*L==lower,M*M==upper
    return roots, lower, (M-L)%26==0 and (M+L)%2==0


def residual_scan(left,right,R,cap,direct):
    smallest_s = ceil(HEIGHT[0],cap)
    maximum_s = HEIGHT[1]//2
    counts=[0,0]
    shares=0
    hits=[]
    for x in left:
        a=bisect_left(right,ceil(smallest_s,x))
        b=bisect_right(right,maximum_s//x)
        for y in right[a:b]:
            s=x*y
            lo,hi=max(2,ceil(HEIGHT[0],s)),min(cap,HEIGHT[1]//s)
            if lo>hi:
                continue
            shares+=1
            inverse=pow(s,-1,PHASE_MOD)
            for tag,phase in enumerate(PHASE):
                first=lo+(phase*inverse-lo)%PHASE_MOD
                if first>hi:
                    continue
                counts[tag]+=(hi-first)//PHASE_MOD+1
                for u in range(first,hi+1,PHASE_MOD):
                    if (direct or pow(3,69768,u)==u-1) and R%u==0:
                        hits.append((s*u,s,u))
    return shares,tuple(counts),hits


def stock_floor(R,orders,binary,batch):
    def check(row):
        owner,order=row
        stdout=run(
            [str(binary),str(order),str(FLOOR_CAP),str(batch)],
            input=format(R[owner],"x"),capture_output=True,text=True,check=True,
        ).stdout
        count,kept,residue,common=stdout.split()
        receipt=(int(count),int(kept),sha256(residue.encode()).hexdigest())
        assert receipt==FLOOR_RECEIPTS[owner]
        assert int(count)==(FLOOR_CAP-1)//order
        assert int(common,16)==gcd(int(residue,16),R[owner])==1
        return owner,receipt
    with ThreadPoolExecutor(max_workers=6) as pool:
        for owner, receipt in pool.map(check,orders.items()):
            print("primitive-stock floor",owner,*receipt,flush=True)


def verify_open_projection(R,orders,sigma,N,H,g,A):
    for phase,expect in zip(PHASE,(1491603994753,393584104721)):
        owners=[i for i,o in orders.items() if (phase-1)%gcd(o,PHASE_MOD)==0]
        assert owners==[31]
        o=orders[31]
        common=gcd(o,PHASE_MOD)
        period=PHASE_MOD*(o//common)
        r=(phase+PHASE_MOD*((1-phase)//common)
           *pow(PHASE_MOD//common,-1,o//common))%period
        k=HEIGHT[0]+(r-HEIGHT[0])%period
        assert r==expect and period==12013134522912
        assert HEIGHT[0]<=k<=HEIGHT[1] and gcd(k,R[31])==1
        assert k%o==1 and k%PHASE_MOD==phase and N%k!=0
        for p in (17,19):
            T=(H*k-13*g*N*pow(k,-1,p))%p
            squares={i*i%p for i in range(p)}
            assert (sigma-T*T)%p in squares and (sigma+52*A-T*T)%p in squares
        print("open single-owner projection",phase,r,k,flush=True)


def rank_four_projection(known_menu,orders,N,H,g,A,sigma):
    assert len(known_menu)==131 and known_menu[-1]==602516737
    counts=Counter()
    for s in known_menu:
        lo=max((FLOOR_CAP+1)**4,ceil(HEIGHT[0],s))
        hi=HEIGHT[1]//s
        inverse=pow(s,-1,PHASE_MOD)
        for owners in combinations_with_replacement(orders,4):
            order=gcd(*(orders[o] for o in owners))
            common=gcd(PHASE_MOD,order)
            stride=PHASE_MOD*(order//common)
            for phase in PHASE:
                r=phase*inverse%PHASE_MOD
                if (r-1)%common:
                    continue
                a=r+PHASE_MOD*(((1-r)//common)*
                               pow(PHASE_MOD//common,-1,order//common)%(order//common))
                first=lo+(a-lo)%stride
                if first>hi:
                    continue
                counts[phase,"crt"]+=1
                passed=True
                for p in (17,19):
                    if order%p:
                        continue
                    s0,N0=s,N
                    while s0%p==0:
                        s0//=p
                        N0,remainder=divmod(N0,p)
                        assert remainder==0
                    d=g*N0*pow(s0,-1,p)
                    T=(H*s-13*d)%p
                    squares={i*i%p for i in range(p)}
                    passed &= ((sigma-T*T)%p in squares and
                               (sigma+52*A-T*T)%p in squares)
                if passed:
                    counts[phase,"square"]+=1
    assert [counts[r,test] for r in PHASE for test in ("crt","square")]==[
        8926,7246,8131,6704]
    print("rank-four projected lanes",sorted(counts.items()),flush=True)


def main():
    arg=ArgumentParser(description=__doc__)
    arg.add_argument("root",type=Path)
    arg.add_argument("--binary",type=Path)
    arg.add_argument("--batch",type=int,default=128)
    arg.add_argument("--direct-control",action="store_true")
    opt=arg.parse_args()
    root=opt.root
    wave451=root/"A303656_Wave451.py"
    wave452=root/"A303656_Wave452.py"
    pinned(wave451,W451)
    pinned(wave452,W452)
    w=run_path(str(wave452))
    old=run_path(str(wave451))
    source=root/"d13-qp3-j9-composition-pub/A303656_Wave450.py"
    pinned(source,w["COMPOSITION"])
    m=run_path(str(source))
    raw=pinned(root/"D13_fixed_U_mixed_q_order_caps.zip",w["CAPS"])
    hand=loads(pinned(root/"D13_j9_factor33_final/handoff.json",old["HANDOFF"]))
    bag,P,R,_,N,A,H,g,sigma,_,_=m["read_native"](raw,hand)
    f,axes,(L0,L1)=w["archives"](raw,m)
    tag,sig,L,_,tau,J,_=w["rebuild"](axes[0],m["phi3"],m["hx"],H,N,f)
    assert (tag,sig,tau,J)==(1694572635,sigma,3124,f[34]) and L<L0
    t0,t1=w["signed_cut"](L0,L1,sigma)
    assert w["cell_cut"](t0,t1,0,1,H,N)==HEIGHT
    assert H%96==1 and N%96==17
    roots,power=w["ternary_roots"](sigma-3**18,19)
    assert sorted(roots)==[566299870,595961597] and power==3**19
    assert all((H*k)%power in roots and k%96==tag for k,tag in zip(PHASE,(1,17)))
    old["primality_28"](raw,f[28],HEIGHT[1])

    markers=m["MARKS"]
    certify_markers(markers)
    known=bag+[(p,1) for p in markers]
    D=P*prod(markers)
    Rprod=prod(R.values())
    assert D==prod(p**v for p,v in known)
    assert len({p for p,_ in known})==36 and sum(v for _,v in known)==37
    assert gcd(D,Rprod)==gcd(D*Rprod,f[28])==1 and N==D*Rprod*f[28]
    left,right=[m["menu"](p,1,HEIGHT[1]) for p in (known[::2],known[1::2])]
    assert (len(left),len(right))==(27339,14537) and pure_join(left,right)==()
    a,b=[m["menu"](p,1,HEIGHT[1]) for p in (known[:18],known[18:])]
    assert pure_join(a,b)==()
    in_height=sum(bisect_right(right,HEIGHT[1]//x)-bisect_left(right,ceil(HEIGHT[0],x))
                  for x in left)
    assert in_height==10519
    assert D%NEAR==0 and HEIGHT[0]<=NEAR<=HEIGHT[1] and NEAR%96==1
    sq,lower,_=full_square(NEAR,N,H,g,A,sigma)
    assert sq==(False,False) and lower%power==1012277007 and w["v3"](lower)==10
    print("pure stock",in_height,"in height, zero phase-9 in both joins",flush=True)
    print("native divisor control",NEAR,sq,lower%power,flush=True)

    left,right=[m["menu"](p,1,HEIGHT[1]//2) for p in (known[::2],known[1::2])]
    cap=2**44 if opt.direct_control else COFACTOR_CAP
    shares,counts,hits=residual_scan(left,right,Rprod,cap,opt.direct_control)
    print("bounded residual",cap,shares,counts,"exact hits",len(hits),flush=True)
    for k,_,_ in hits:
        print("exact divisor and square results",k,full_square(k,N,H,g,A,sigma)[0])
    expected=(6435393,(1072203,1072059)) if opt.direct_control else (6691508,(14541239,14541228))
    assert (shares,counts)==expected and not hits
    verify_open_projection(R,m["ORD"],sigma,N,H,g,A)

    if opt.binary is not None:
        stock_floor(R,m["ORD"],opt.binary.resolve(),opt.batch)
        assert HEIGHT[1]<(FLOOR_CAP+1)**5
        assert HEIGHT[1]//(FLOOR_CAP+1)**4==639018087<min(markers)
        rank_four_projection(m['menu'](known,1,639018087),m['ORD'],N,H,g,A,sigma)
    assert D%f[25]==0 and HEIGHT[1]//f[25]==3934
    assert HEIGHT[1]//prod(markers)==284801
    if opt.binary is None:
        print("primitive-stock floor replay not selected")


if __name__=="__main__":
    main()
