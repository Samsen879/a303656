#!/usr/bin/env python3
"""Retain the actual signed good factors under a hypothetical odd division."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads,dumps
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path

PINS = {
    "a303656-r7-02-synchronized-pr-candidate": {
        "replay.py": "991efa114abb20eec8dad8ea90e275dce58f4db8f268ca9e5fbf39703cba071d",
        "receipt.json": "25f3088f23ba18d56325787a67f86e05a612c2fade7d3eea547f6db933f6ca96",
    },
    "a303656-r7-02-odd-index-bound": {
        "replay.py": "d009fcba599bd748ab4c8cc0b6049dabbdc29091159b8465253ad7744e454f53",
        "receipt.json": "7963c8beef278fb1f040aee28b3533063de1554bd54fbcbf92dcf2c2b7e1a220",
    },
    "a303656-r7-02-native-odd-local-obstruction": {
        "receipt.json": "00f8518196379b02a2b3b832b4c7b419701abc6cda20bc44ba37603a4fb91a3a",
    },
}


def need(ok,why):
    if not ok:
        raise ValueError(why)


def hx(x):
    return sha256(format(x,"x").encode()).hexdigest()


def pin(path,expect):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==expect,f"wrong input {path.name}")
    return data


def exact(a,b):
    c,r=divmod(a,b)
    need(r==0,"native division is not exact")
    return c


def ceil(a,b):
    return -(-a//b)


def summary(n,wide):
    out={"bits":n.bit_length(),"hex_sha256":hx(n)}
    if wide:
        out["hex"]=format(n,"x")
    return out


def hasse_bound(r):
    return r+1+isqrt(4*r)


def packet_row(i,b,packets,lock_prime,wide):
    W,T,V=packets
    H=isqrt(b-1)
    need(all(gcd(x,y)==1 for x,y in ((W,T),(W,V),(T,V))) and
         all(x*y>H for x,y in ((W,T),(W,V),(T,V))) and
         lock_prime*W>H,"retention or signed determinant size premise")
    omission=ceil(W*T*V,H)
    return dict(curve=i,b=b.bit_length(),sqrt_bound=summary(H,wide),
                retained_small_prime=lock_prime,
                least_retained_factor_to_force_W_loss=H//W+1,
                least_removed_product=summary(omission,wide),
                exact_two_losses_if_T_remains=summary(H//T,wide),
                exact_two_losses_if_V_remains=summary(H//V,wide),
                boundary_packet_sqrt=summary(isqrt(max(packets)),wide))


def run(root,wide=False):
    read={}
    for folder,files in PINS.items():
        read[folder]={name:pin(root/folder/name,h) for name,h in files.items()}
    up_key="a303656-r7-02-synchronized-pr-candidate"
    ind_key="a303656-r7-02-odd-index-bound"
    obs_key="a303656-r7-02-native-odd-local-obstruction"
    up=run_path(str(root/up_key/"replay.py"))
    old=loads(read[up_key]["receipt.json"])
    ind=run_path(str(root/ind_key/"replay.py"))
    older=loads(read[ind_key]["receipt.json"])
    obs=loads(read[obs_key]["receipt.json"])
    fixed=root/up_key/"fixed_inputs"
    raw={name:pin(fixed/name,h) for name,h in up["PINS"].items()}

    B,g=3**92378,3**22610
    A,S=exact(B-g,2),exact(B+g,2)
    F=up["cyclo"](15504)
    G=exact(up["cyclo"](139536),5302369)
    H=F*G
    N=exact(S,g*H)
    anchors=[up["reconstruct"](row,B,g,A,S,H,F) for row in loads(raw["axes.json"])]
    U,(L,T,M,V),(_,_,d,t),_=anchors[0]
    tags=[a[0]%2**32 for a in anchors]
    need(tags==old["anchors"]==older["anchors"]==obs["anchor_tags"] and
         U%2**32==1694572635 and hx(U)==old["receiver_digest"],"wrong anchors")

    a,b2,alpha=52*S,26*(U-B),52*A
    b4=b2+alpha
    gamma=b2+a
    H0=17*3**3124
    need(gcd(t,13*d)==H0 and 0<T<V and L<0<M,"signed common factor")
    u,v=exact(t,H0),exact(13*d,H0)
    Lg,Tg,Mg,Vg=exact(abs(L),2),exact(T,116*H0),exact(M,34),exact(V,38*H0)
    need(u==58*Tg+19*Vg and v==19*Vg-58*Tg and gcd(u,v)==1 and
         v%3**16362==0 and v%3**16363!=0,"wrong normalized T/V split")
    need([hx(z) for z in (Lg,Tg,Vg)]==obs["normalized_ordinates"] and
         gcd(Lg*Tg*Vg,2*a*b2*(a+b2))==gcd(Mg*Tg*Vg,2*a*b4*(a+b4))==1,
         "bad reduction in a retained support")
    need(L*L+T*T==b2 and M*M+T*T==b4 and V*V-T*T==a,
         "native square identities changed")
    # Small retained factors in the *other* coordinate force an omission
    # in the L or M packet. Their absolute point orders need not be counted.
    need(V%19==0 and V%(19*19)!=0 and gcd(19,2*a*b2*(a+b2))==1
         and Tg%101==0 and Tg%(101*101)!=0 and gcd(101,2*a*b4*(a+b4))==1 and
         all(hasse_bound(r)<4*37 for r in (19,101)), "small mandatory retention")
    curves=[packet_row(2,b2,(Lg,Tg,Vg),19,wide),
            packet_row(4,b4,(Mg,Tg,Vg),101,wide)]

    P=max(Tg,Vg)
    Hasse=hasse_bound(P)
    cutoff=max(Hasse//4,isqrt(P))
    need(cutoff*4<=Hasse<4*(cutoff+1) and
         (cutoff+1)**2>P and cutoff>=37,"wrong saturated prime cap")
    need(cutoff.bit_length()==68248 and
         all(r["index_upper_bits"]==73218 for r in older["bounds"] if r["i"] in (2,4)),
         "new cutoff or comparison with predecessor differs")

    endpoints=[int(s,16) for s in loads(raw["bridge_case.json"])["bridge"]]
    L0,L1=endpoints
    _,t0,_=up["tbound"](b2-L0*L0,S)
    t1,_,_=up["tbound"](b2-L1*L1,S)
    cuts=dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    need(cuts==older["original_cuts"]==obs["original_cuts"],"native closed cuts")
    stock=[]
    for state in ((F,4717,"k",23229617,31,(11,29)),
                  (G,17895,"e",5410369,37,(2,2))):
        J,tau,role,w,p,rr=state
        control=ind["stock_control"](A,S,F,G,N,alpha,b2,gamma,t0,t1,L0,L1,state)
        ec,k=(exact(N,w),w) if role=="k" else (w,exact(N,w))
        dd,tt=3**(22610-tau)*J*ec,3**tau*(H//J)*k
        T1,V1=tt-13*dd,tt+13*dd
        dT,dV=gcd(Tg,T1),gcd(Vg,V1)
        diff=T1*T1-T*T
        need(k==exact(N,ec) and V1*V1-V*V==diff and 0<abs(diff)<b2 and
             (dT,dV)==(1,1),"wrong genuine stock loss control")
        control.update(retained_TV=[dT,dV],square_difference_nonzero=True,
                       exact_loss=summary(Tg*Vg,wide))
        stock.append(control)

    return dict(receiver=U%2**32,anchors=tags,original_cuts=cuts,
                signed_origins=dict(common_factor=[17,3124],plus_minus_left=[116,38],
                                    v3_of_13d_divided_by_common_factor=16362),
                good_packets={k:summary(v,wide) for k,v in
                              zip(("L","T","M","V"),(Lg,Tg,Mg,Vg),strict=True)},
                prime_cutoff=summary(cutoff,wide),previous_coarse_index_bits=73218,
                bounds=curves,original_stock_loss_controls=stock)


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    cli.add_argument("--wide",action="store_true")
    args=cli.parse_args()
    print(dumps(run(args.dependencies,args.wide),sort_keys=True,separators=(",",":")))
