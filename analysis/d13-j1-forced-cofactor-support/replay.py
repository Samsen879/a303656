#!/usr/bin/env python3
"""A two-tail stock-support certificate for the forced owner-31 cofactor."""
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

PACK="d13-j1-owner31-prime-packing/receipt.json"
CAP="d13-j1-singleton-stock-capacity/"
ATLAS="d13-j1-111361-17-cross-owner-order.py"
GATES="d13-j1-joined-floor-square/replay.py"
PINS={
    PACK:"763fa4fda06978d619ad3fea989db7f14df0f4b932abc02896de68c5a1769240",
    CAP+"receipt.json":"3523a29d327cb3f0ab82ba33284502e72747e3f2f008bde020ede5fb0aa12965",
    CAP+"replay.py":"379d5bc5cbef5d16ff4ef5c58cb3aafe82145db1ffb82ad9e0c605515be251ee",
    ATLAS:"63da0f66901482121db6b03b020d758260c7e66e4cd7a7dc176ff7184c7cc04a",
    GATES:"c7421a3aba0bb1d576bccf077d257f26b117511f602914583e3af1ee023d69e2",
}
OWNER=5168
STEP=OWNER*54
KEY=(633313,17)
SMALL=350000
CUT=2**22
ORDER_CAP=2**28
TILE_SHA=(
    "213f4c97779f72477fa0b2d99ff5a26a44135a4d238fce6c855d3e801c66efaa",
    "6b80881458598f7bece4873802251fb09692f92953a46a96ed37d111e101620b",
    "4504d6a53de616eb80f0d275a7b4b4c536e25dd68b84033135752feb05351d4c",
    "c0d5f7115e065c30619e8f03fb948d2f200693e983cd94b93c8cc0bd3e285c48",
)
FOLD_SHA="523217b683e51c8bd48df6afabffe47ffc5b632faf4ed602399bac17aa273cdc"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(root, name):
    raw=(root/name).read_bytes()
    need(sha256(raw).hexdigest()==PINS[name], f"wrong dependency {name}")
    return raw


def up(lo, r, d):
    return lo+(r-lo)%d


def down(hi, r, d):
    return hi-(hi-r)%d


def certify_prime(p, primes):
    """Pocklington with the certified part of p-1 and the common base 2."""
    part=prod(primes)
    need(len(set(primes))==len(primes) and (p-1)%part==0 and part*part>p
         and pow(2,p-1,p)==1,"projected prime certificate setup")
    for l in primes:
        need(l>2 and l%2 and all(l%d for d in range(3,isqrt(l)+1,2))
             and gcd(pow(2,(p-1)//l,p)-1,p)==1,
             "projected prime Pocklington subcertificate")


def fold_stock(engine, M, a):
    tiles=[]
    n=ORDER_CAP//4
    value=1
    for i in range(4):
        row=engine["exact_band"](a,1+i*n,1,n,4096,8192,M)
        need(row["first"]==1+i*n and row["last"]==(i+1)*n
             and row["product_sha256"]==TILE_SHA[i],
             "retiling gives a different packet or modular product")
        value=value*int(row["product_hex"],16)%M
        tiles.append(row)
    need(sum(row["terms"] for row in tiles)==ORDER_CAP and gcd(value,M)==1
         and engine["dig"](value)==FOLD_SHA,"incomplete stock fold")
    return dict(gcd=1,sha256=FOLD_SHA,tiles=tiles,
                omission=dict(first_missing=tiles[-1]["first"],
                              last_missing=ORDER_CAP,whole_gcd=None))


def screen_literal(p,E,native,band,M):
    L,U,r,d=band
    g,H,N,A,C,_=native
    e=E*p
    need(L<=p<=U and p%d==r and e%32==17 and
         (C-(13*H*e)**2)%27==9,"outside the literal signed singleton")
    k,rem=divmod(N,e)
    common=gcd(M,p)
    if rem:
        return dict(p=p,e=e,stock_gcd=common,N_mod_e=rem,exact_squares=None)
    T=g*k-13*H*e
    rad=[c-T*T for c in (C,C+52*A)]
    return dict(p=p,e=e,k=k,stock_gcd=common,N_mod_e=0,radicands=rad,
                exact_squares=[v>=0 and isqrt(v)**2==v for v in rad])


def validate_native_projection(native,E,band,M,gates):
    p=219025005230123113870193
    tails=(600011,7000057,10090447)
    certify_prime(p,tails)
    need(1+OWNER*prod(tails)==p and SMALL<tails[0]<=CUT<tails[1]<tails[2]<=ORDER_CAP,
         "native three-tail negative control has wrong shape")
    record=screen_literal(p,E,native,band,M)
    local=gates["gates"](native,E,native[2]//E,p)
    frob=pow(3,(p-1)//17,p)
    need(gates["verdict"](local) and p%289==188 and frob!=1 and pow(frob,17,p)==1
         and record["stock_gcd"]==1 and record["N_mod_e"]>0,
         "native projected prime is not the expected nondivisor")
    record.update(tails=tails,smooth_part=1,local=local,formal_order_after=prod(tails[1:]),
                  frobenius_multiplier=frob)
    return record


def validate_cofactor_projection(engine,co,M,Jplus):
    q=290232266016971801777
    tails=(3000017,100105483)
    certify_prime(q,tails)
    need(co["first"]<=q<=co["last"] and q%co["D"]==co["r"]
         and q==1+17*OWNER*11*prod(tails) and SMALL<tails[0]<=CUT<tails[1]<=ORDER_CAP
         and gcd(q,M)==1 and pow(3,OWNER,q)!=1,
         "forced-lane projected prime is not the expected non-stock control")
    root17=50226894634259603586
    linear_norm=pow(root17,17)-3
    old_plus=engine["trace"]((9*Jplus)%(q+1),q)
    need(prod(tails)>ORDER_CAP and pow(root17,17,q)==3 and old_plus!=q-2
         and gcd(M,linear_norm)==1 and gcd(M*149873*q,linear_norm)==q,
         "old/new packet or Kummer norm control differs")
    return dict(q=q,tails=tails,smooth_part=11,formal_order_before=prod(tails),
                formal_order_after=tails[1],stock_gcd=1,stock_order_read=pow(3,OWNER,q),
                root17=root17,norm_gcd=1,norm_gcd_control=q,old_plus_trace=old_plus)


def run(root):
    previous=loads(pin(root,PACK))
    cap=loads(pin(root,CAP+"receipt.json"))
    for name in (ATLAS,GATES,CAP+"replay.py"):
        pin(root,name)
    atlas=run_path(str(root/ATLAS))
    gates=run_path(str(root/GATES))
    engine=run_path(str(root/(CAP+"replay.py")))
    need(previous["signed_keys_open"]==cap["signed_keys_open"]==44 and
         previous["j"]==previous["state"]==1 and previous["stock_sha256"]==cap["stock_sha256"]
         and cap["anchors"]==previous["anchors"]==[1694572635,337744603],
         "wrong prior singleton ledger")

    inputs=root/"D13_j9_mixed1268081_sparse_work"
    base=root/"D13_qp3_lower_phase_transfer"
    stock,original,_,live,_=atlas["recover"](
        inputs,base,root/"d13-owner33-global-floor-pub/PROOF.md",KEY)
    native=atlas["native_receiver"](inputs,root/"D13_j9_951473_two_gates/replay.py")
    g,H,N,A,C,tags=native
    M=stock[31]
    F,B0=original["original_denominator"],original["source_floor"]
    EL,EU=original["original_height"]
    E=F*KEY[0]
    L,U,r,_=previous["singleton_ranges"][1]
    need(tags==previous["anchors"] and [EL,EU]==previous["literal_e_bounds"] and
         engine["dig"](M)==previous["stock_sha256"] and M.bit_length()==3635 and
         F*B0**3>EU and atlas["exact"](N,E)%M==0 and
         EL<=E*L<=E*U<=EU and (E*L)%32==(E*U)%32==17 and
         (C-(13*H*E*L)**2)%27==9 and g*N>13*H*EU**2 and
         (g*N-13*H*EL**2)**2<C*EL**2 and
         [(l,u,d) for z,role,l,u,d in live if z==1 and role==(31,)]==[(L,U,STEP)] and
         pow(3,2584,M)==M-1 and
         all(gcd(pow(3,OWNER//l,M)-1,M)==1 for l in (2,17,19)),
         "reduced owner-31 stock or signed singleton changed")

    sibling=previous["sibling_17"]
    prime_lane=sibling["occupancies"][-1]
    modulus=17*STEP
    need(sibling["mod289"]==188 and prime_lane["occupancy"]==46 and
         prime_lane["D"]==modulus and M%289==222 and prime_lane["r"]==2196401,
         "wrong exact high-17 cofactor lane")
    co_r=prime_lane["r"]
    rawlo,rawhi=(M-1)//U**46+1,M//L**46
    need(1<rawlo<=rawhi<B0**2 and
         co_r%STEP==M*pow(r,-46,STEP)%STEP and co_r%289==M*pow(188,-46,289)%289==1 and
         [up(rawlo,co_r,modulus),down(rawhi,co_r,modulus)]==
         [prime_lane["first"],prime_lane["last"]],"forced cofactor cuts")
    lo=(prime_lane["first"]-1)//(17*OWNER)
    hi=(prime_lane["last"]-1)//(17*OWNER)
    need(prime_lane["first"]==1+17*OWNER*lo and prime_lane["last"]==1+17*OWNER*hi and
         lo%54==hi%54==25 and hi<(SMALL+1)**3 and
         [lo,hi]==[sibling["cofactor_rough_profile"][k] for k in ("first","last")],
         "wrong forced cofactor normalized exponents")
    native_r=r+STEP*(((188-r)//17)*pow(STEP//17,-1,17)%17)
    native_band=(up(L,native_r,modulus),down(U,native_r,modulus),native_r,modulus)
    need(r%17==1 and native_r==4056881 and native_r%289==188 and
         (native_r-1)//OWNER==785 and modulus//OWNER==918,
         "native low-17 class was not reconstructed")
    mlo=(native_band[0]-1)//OWNER
    mhi=(native_band[1]-1)//OWNER
    need([mlo,mhi]==[41830101683235255395,42729714805568551265] and
         mhi<(SMALL+1)**4 and mhi<(CUT+1)**3,"native rough degree bound")

    W=max((v[1]-1)//OWNER for v in cap["singleton_ranges"])
    Y=max((u+1)//(2*d3) for _,u,_,d3 in cap["singleton_ranges"])
    primes=engine["prime_basis"](CUT)
    tiny=[l for l in primes if l<=SMALL]
    repeat=[l for l in primes if l>SMALL]
    J=engine["combine"]([engine["prime_power"](l,W) for l in tiny])
    Jplus=engine["combine"]([engine["prime_power"](l,Y) for l in tiny])
    G=engine["combine"](repeat)
    need(W>=17*hi and W>=mhi and len(repeat)==265970 and G.bit_length()==5543806 and
         engine["dig"](G)=="6959ac10031fa9751aa896d265f7d9fb80da1c2ec519ff5216d75bb02d46193c",
         "wrong exact squarefree prime product")
    a0=engine["power"](2,2584*J,M)
    need(engine["dig"](a0)==cap["smooth"]["minus_power_sha256"] and gcd(a0-1,M)==1
         and cap["powered_order_fold"]["terms"]==ORDER_CAP and
         cap["powered_order_fold"]["gcd"]==1,"wrong inherited order certificate")
    a=engine["power"](a0,G,M)
    need(engine["dig"](a)=="2a425127a172cc036cd857478b80a3c7c142eaa196cf5169f75b6e61424037be"
         and gcd(a,M)==1,"enriched order unit mismatch")
    fold=fold_stock(engine,M=M,a=a)
    limits=dict(one_tail=hi//(ORDER_CAP+1),
                two_smaller=hi//(CUT+1)**2,
                two_larger=hi//((SMALL+1)*(ORDER_CAP+1)))
    native_limits=dict(distinct_three_smaller=mhi//((SMALL+1)*(CUT+1)**2),
                       three_larger=mhi//((SMALL+1)**2*(ORDER_CAP+1)))
    need(limits==dict(one_tail=21765908,two_smaller=332,two_larger=62) and
         native_limits==dict(distinct_three_smaller=6,three_larger=1),
         "wrong strict tail-product envelope")
    forced=validate_cofactor_projection(engine,prime_lane,M,Jplus)
    projected=validate_native_projection(native,E,native_band,M,gates)
    occup=[n for n in range(47) if pow(188,n,289)==M%289]
    need(occup==[12,29,46] and prime_lane["last"]*421<native_band[0],
         "integer displacement or high-only conservation mismatch")
    return dict(receiver=tags[0],anchors=tags,key=KEY,j=1,state=1,signed_keys_open=44,
                stock_sha256=engine["dig"](M),previous_packing_sha256=PINS[PACK],
                original_e_interval=[EL,EU],cofactor_lane=prime_lane,normalized_q=[lo,hi],
                forced_smooth_limits=limits,native_p_interval=native_band,
                native_m_interval=[mlo,mhi,785,918],native_smooth_limits=native_limits,
                stock_m_mod289=M%289,native_v17_p_minus_one=1,
                forced_v17_q_minus_one_min=2,high_only_outside_occupancy=occup,
                primes_absorbed=[SMALL,CUT,len(repeat)],base_sha256=engine["dig"](a),fold=fold,
                projected_cofactor=forced,projected_singleton=projected,
                originals_open=True)


if __name__=="__main__":
    need(len(sys.argv)==2,"usage: replay.py PINNED_DEPENDENCY_DIRECTORY")
    print(dumps(run(Path(sys.argv[1]).resolve()),sort_keys=True,separators=(",",":")))
