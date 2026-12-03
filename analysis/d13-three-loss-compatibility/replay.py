#!/usr/bin/env python3
"""R7-02 finite-field and reciprocal compatibility of the three losses."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps,loads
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
    "a303656-r7-02-signed-retention-prime-cutoff": {
        "receipt.json": "357e17c80e1bdf5fa357a98e85e7d63b7f680457e67d794004c46d439e34c5d2",
    },
    "a303656-r7-02-phase-11305-signed-loss": {
        "receipt.json": "20b46e493dbfb85378a879624939e0fdbf6e52b9ec53710f8454a5a5b74ce6be",
    },
}
C = 2**7*17**2*3**6249*19**3
T_LOCK = 101*131*139
L_LOCK = 244843
WTV = ("W","T","V")


def need(ok,why):
    if not ok:
        raise ValueError(why)


def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()


def pin(path,expected):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==expected,"wrong dependency "+path.name)
    return data


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral source quotient")
    return q


def jac(a,n):
    need(n>0 and n%2==1,"Jacobi denominator must be positive and odd")
    a%=n
    s=1
    while a:
        v=(a&-a).bit_length()-1
        a>>=v
        if v%2 and n%8 in (3,5):
            s=-s
        if a%4==3 and n%4==3:
            s=-s
        a,n=n%a,a
    return s if n==1 else 0


def split_symbol(a,full,retained):
    # Whole integer products are enough even if a meets retained support.
    # Remove its full primary support before taking the Jacobi quotient.
    lost=exact(full,retained)
    common=gcd(full,pow(a,full.bit_length(),full)) if full>1 else 1
    if retained%common:
        need(gcd(a,lost)>1,"lost nonunit was misidentified")
        return 0
    v=jac(a,exact(full,common))*jac(a,exact(retained,common))
    need(v in (-1,1),"bad reciprocity quotient")
    return v


def half_labels(a,b,p):
    a,b=a%p,b%p
    need(a*b*(a+b)%p!=0,"bad small fixed field")
    roots={"T":0,"V":a,"W":-b%p}
    return [label for label in WTV
            if all(jac(roots[label]-other,p)==1 for name,other in roots.items()
                   if name!=label)]


def crt_in_interval(rt,rv,tv,vv,lo,hi):
    mod=rt*rv
    need(gcd(rt,rv)==1 and lo<=hi and hi-lo<mod,"CRT interval is not injective")
    base=(tv+rt*((vv-tv)*pow(rt,-1,rv)%rv))%mod
    h=lo+(base-lo)%mod
    return h if h<=hi else None


def finite_controls(a,b2,b4,L,T,M,V):
    # These are known sources of the respective root labels. No new prime
    # search or elliptic group count is needed for this 2-primary test.
    need(T%131==V%19==L%L_LOCK==0,"wrong fixed branch controls")
    rows=[dict(curve=i,place=p,anchor_label=label,halvable=half_labels(a,b,p))
          for i,b,p,label in ((2,b2,L_LOCK,"W"),(2,b2,131,"T"),(4,b4,131,"T"),
                              (2,b2,19,"V"),(4,b4,19,"V"))]
    labels=rows[0]["halvable"]
    need(len(labels)==1 and labels[0] in ("T","V") and L_LOCK%4==3,
         "the actual W control did not exhibit the other halvable root")
    p=L_LOCK
    a,b=a%p,b2%p
    roots={"T":0,"V":a,"W":-b%p}
    e=roots[labels[0]]
    u,v=[pow(e-z,(p+1)//4,p) for z in roots.values() if z!=e]
    x,y=(e+u*v)%p,(-u*v*(u+v))%p
    need(y!=0 and (y*y-x*(x-a)*(x+b))%p==0,"bad order-four control")
    s=(3*x*x+2*(b-a)*x-a*b)*pow(2*y,-1,p)%p
    x2=(s*s-(b-a)-2*x)%p
    y2=(s*(x-x2)-y)%p
    need((x2,y2)==(e,0),"wrong doubled root")
    rows[0]["order_four_point"]=[x,y]
    return rows


def run(root):
    data={}
    for folder,parts in PINS.items():
        data[folder]={name:pin(root/folder/name,h) for name,h in parts.items()}
    up_key,ind_key,obs_key,keep_key,phase_key=PINS.keys()
    up=run_path(str(root/up_key/"replay.py"))
    ind=run_path(str(root/ind_key/"replay.py"))
    old=loads(data[up_key]["receipt.json"])
    ind_result=loads(data[ind_key]["receipt.json"])
    obs=loads(data[obs_key]["receipt.json"])
    keep=loads(data[keep_key]["receipt.json"])
    phase=loads(data[phase_key]["receipt.json"])
    raw={name:pin(root/up_key/"fixed_inputs"/name,h) for name,h in up["PINS"].items()}
    B,g=3**92378,3**22610
    A,S=exact(B-g,2),exact(B+g,2)
    F,G=up["cyclo"](15504),exact(up["cyclo"](139536),5302369)
    H=F*G
    N=exact(S,g*H)
    anchors=[up["reconstruct"](row,B,g,A,S,H,F) for row in loads(raw["axes.json"])]
    U,(L,T,M,V),_,_=anchors[0]
    tags=[r[0]%2**32 for r in anchors]
    need(tags==old["anchors"]==phase["anchors"]==keep["anchors"] and
         hx(U)==old["receiver_digest"] and U%2**32==1694572635,"receiver or anchors")
    a,alpha,b2=52*S,52*A,26*(U-B)
    b4,gamma=b2+alpha,b2+a
    base=17*3**3124
    Lg,Tg,Mg,Vg=exact(abs(L),2),exact(T,116*base),exact(M,34),exact(V,38*base)
    need([hx(z) for z in (Lg,Tg,Mg,Vg)]==
         [keep["good_packets"][k]["hex_sha256"] for k in ("L","T","M","V")] and
         L_LOCK in obs["ruled_out_of_known_plane"] and
         all(p in obs["ruled_out_of_known_plane"] for p in (101,131,139)) and
         C==114*(8*17*3**3124*19)**2,
         "wrong native packet or phase coefficient")

    rows=[]
    models=((2,b2,(Lg,Tg,Vg),(L_LOCK,T_LOCK,1)),
            (4,b4,(Mg,Tg,Vg),(1,T_LOCK,1)))
    for i,b,groups,locks in models:
        Wg,Tg0,Vg0=groups
        need(Tg0==Tg and Vg0==Vg and gcd(C,prod(groups))==1 and
             gcd(2*a*b*(a+b),prod(groups))==1 and
             all(gcd(groups[j],groups[k])==1 for j,k in ((0,1),(0,2),(1,2))),
             "cofactor, phase or good-reduction support mismatch")
        need(isqrt(max(groups))*4> L_LOCK+1+isqrt(4*L_LOCK),
             "named locks are not automatically preserved in large-ell range")
        # All possible retained factors only increase this spacing margin.
        spacing=(C*Tg*Vg)//(b-1)
        need(spacing==(162 if i==2 else 46),"native CRT separation margin")
        chars=[[jac(-1,gp),jac(v,gp)]
               for gp,v in zip(groups,(a,a+b,b),strict=True)]
        # Delta a positive or negative square: test the class when
        # each retained cofactor, after its guaranteed locks, is 1 mod 4.
        # A square class here is conditional and does not claim any lost factor.
        plus=[split_symbol(k,gp,d) for gp,d,k in zip(groups,locks,(-1,1,1),strict=True)]
        minus=[split_symbol(k,gp,d) for gp,d,k in zip(groups,locks,(1,-1,-1),strict=True)]
        need(plus==[-1,1,1] and minus==[1,-1,1],"native signed-square subfamily")
        rows.append(dict(curve=i,phase_spacing_lower_over_full_difference_width=spacing,
                        jacobi_minus_one_and_missing_coefficient=chars,
                        required_locked_factors=list(locks),
                        positive_square_if_residual_cofactors_1_mod4=plus,
                        negative_square_if_residual_cofactors_1_mod4=minus))

    finite=finite_controls(a,b2,b4,L,T,M,V)
    L0,L1=[int(z,16) for z in loads(raw["bridge_case.json"])["bridge"]]
    _,t0,_=up["tbound"](b2-L0*L0,S)
    t1,_,_=up["tbound"](b2-L1*L1,S)
    cuts=dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    need(cuts==phase["original_cuts"]==keep["original_cuts"],"original endpoint gates")
    # Arithmetic controls only: quotient products after the mandatory locks
    # are not asserted to be prime or to support any lost point.
    for row,(_,_,groups,locks) in zip(rows,models,strict=True):
        rw,rt,rv=[exact(n,d) for n,d in zip(groups,locks,strict=True)]
        scale=C*prod(locks)**2
        lo=-(-(L*L-L0*L0)//scale)
        hi=(L*L-L1*L1)//scale
        h=crt_in_interval(rt,rv,hi%rt,hi%rv,lo,hi)
        outside=crt_in_interval(rt,rv,(hi+1)%rt,(hi+1)%rv,lo,hi)
        need(lo>0 and h==hi and outside is None and h%rw!=(h+1)%rw,
             "actual signed CRT endpoint or mismatched third-place control")
        row["native_signed_CRT_control"]={
            "bridge_top_hex_sha256":hx(hi), "exact_top_admitted":True,
            "next_integer_excluded":True,
            "third_residue_plus_one_excluded":True,
            "moduli_are_quotient_products":True,
        }

    controls=[]
    for j,state in enumerate(((F,4717,"k",23229617,31,(11,29)),
                               (G,17895,"e",5410369,37,(2,2)))):
        J,tau,role,w,_,_=state
        control=ind["stock_control"](A,S,F,G,N,alpha,b2,gamma,t0,t1,L0,L1,state)
        e,k=(exact(N,w),w) if role=="k" else (w,exact(N,w))
        d,t=3**(22610-tau)*J*e,3**tau*(H//J)*k
        T1,V1=t-13*d,t+13*d
        delta=T1*T1-T*T
        need(k==exact(N,e) and V1*V1-V*V==delta and
             L*L-L0*L0<=delta<=L*L-L1*L1 and gcd(delta,Tg*Vg)==1
             and control==ind_result["exact_quotient_real_controls"][j],
             "genuine signed stock or common difference changed")
        # These controls test the sign layer only. Neither is in the
        # division phase and neither has integer W.
        cc=[dict(curve=i,characters=[split_symbol(-delta,gs[0],1),
                                    split_symbol(delta,gs[1],1),
                                    split_symbol(delta,gs[2],1)])
            for i,b,gs,locks in models]
        need([z["characters"] for z in cc]==
             ([[1,1,1],[-1,1,1]] if j==0 else [[-1,1,1],[-1,1,1]]) and delta%C!=0,
             "wrong genuine stock reciprocity controls")
        control.update(complete_packet_character_controls=cc,division_phase_factor=False)
        controls.append(control)
    return dict(receiver=U%2**32,anchors=tags,original_cuts=cuts,
                phase_coefficient_squareclass=114,
                phase_coefficient_sha256=hx(C),
                prior_prime_cutoff=phase["prior_prime_cutoff"],
                signed_packet_tests=rows,native_fixed_field_half_controls=finite,
                native_stock_controls=controls)


def canonical(r):
    return dumps(r,sort_keys=True,separators=(",",":"))+"\n"


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    args=cli.parse_args()
    print(canonical(run(args.dependencies)),end="")
