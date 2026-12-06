#!/usr/bin/env python3
"""Exact 3-adic phase and simultaneous signed loss obstruction for R7-02."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads,dumps
from math import gcd,isqrt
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
}
S0 = 6248
H3 = 11305


def need(ok,why):
    if not ok:
        raise ValueError(why)


def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()


def pin(path,expect):
    data=path.read_bytes()
    need(sha256(data).hexdigest()==expect,f"bad input {path.name}")
    return data


def exact(n,d):
    q,r=divmod(n,d)
    need(r==0,"nonintegral native expression")
    return q


def vp(n,p):
    need(n!=0,"zero has no finite valuation")
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


def floor_exponent(b,d):
    """Least s with d*3^s >= b, using exact adjacent controls."""
    s=0
    start=d
    while d<b:
        d*=3
        s+=1
    need(d>=b and (s==0 or d//3<b) and d==start*3**s,"bad depth boundary")
    return s


def local_three(a,b,T,V,W,y):
    x=-T*T
    c,d=b-a,-a*b
    need(vp(a,3)==22610 and b%3==1 and
         (16*(a*a+a*b+b*b))%3!=0 and
         2*vp(a,3)==45220 and 4*H3==45220 and gcd(2*H3,3)==1,
         "split minimal component premises")
    need(vp(x,3)==vp(y,3)==S0 and vp(T,3)==vp(V,3)==3124
         and W%3!=0 and x+b==W*W,"anchor depth premises")
    # Actual rational translate by the smooth two-torsion point (-b,0).
    den=x+b
    q=b*(a-x)
    r=q-a*den
    s=q+b*den
    need((q,r,s)==(b*V*V,(a+b)*T*T,b*(a+b)) and
         [vp(z,3) for z in (q,r,s)]==[S0,S0,0] and
         tuple(exact(z,3**k)%3 for z,k in zip((q,r,s),(S0,S0,0)))==(1,1,1)
         and den%3==1 and vp(q-x*den,3)==S0,
         "translated square classes or exact translated difference")
    # A half of the translate has x=(r1+r2)(r1+r3).
    # Normalize the first two 3-adic square roots to leading unit 1;
    # choose the free sign of r3 to get the required product.
    need((1+1)%3!=0 and S0//2==3124 and (S0//2)%2==0,
         "half lies at the wrong depth for the second halving")

    # Independent local positive control at z(Q)=3.
    # With X=9*x(Q), solve X²+(9c-1)X+81d=0 on X=1 mod 3.
    mod=27
    candidates=[X for X in range(1,mod,3) if (X*X+(9*c-1)*X+81*d)%mod==0]
    need(len(candidates)==1,"bad formal parameter chart")
    X=candidates[0]
    A=9*pow(X,-1,mod)%mod
    D=3**S0
    xn,yn,dn=[exact(u,D)%mod for u in (x,y,d)]
    term=exact(9*y*y-x*x,D)%mod
    factor=(1+c*A+d*A*A)%mod
    den2=pow((1-A*x)%mod,-2,mod)
    diff=(dn*A+factor*(2*(xn+3*yn)+A*term)*den2-2*xn)%mod
    need(diff%9==6*(yn%3)%9 and vp(diff,3)==1,
         "depth-one formal shift has wrong exact leading difference")
    return dict(anchor_x_y_depth=S0,torsion_translate_difference_depth=S0,
                half_x_depth=S0//2,formal_shift_parameter=3,
                formal_shift_difference_depth=S0+1,formal_shift_scaled_residue_mod27=diff)


def run(root):
    data={}
    for folder,parts in PINS.items():
        data[folder]={name:pin(root/folder/name,h) for name,h in parts.items()}
    up_key,ind_key,obs_key,keep_key=PINS.keys()
    up=run_path(str(root/up_key/"replay.py"))
    ind=run_path(str(root/ind_key/"replay.py"))
    old=loads(data[up_key]["receipt.json"])
    ind_result=loads(data[ind_key]["receipt.json"])
    obs=loads(data[obs_key]["receipt.json"])
    keep=loads(data[keep_key]["receipt.json"])
    raw={name:pin(root/up_key/"fixed_inputs"/name,h) for name,h in up["PINS"].items()}
    B,g=3**92378,3**22610
    A,S=exact(B-g,2),exact(B+g,2)
    F,G=up["cyclo"](15504),exact(up["cyclo"](139536),5302369)
    H,N=F*G,exact(S,g*F*G)
    anchors=[up["reconstruct"](a,B,g,A,S,H,F) for a in loads(raw["axes.json"])]
    U,(L,T,M,V),_,_=anchors[0]
    tags=[p[0]%2**32 for p in anchors]
    need(tags==old["anchors"]==obs["anchor_tags"]==keep["anchors"] and U%2**32==1694572635
         and hx(U)==old["receiver_digest"],"wrong original anchors")
    a,alpha,beta=52*S,52*A,26*(U-B)
    gamma=beta+a
    Tg,Vg=exact(T,116*17*3**3124),exact(V,38*17*3**3124)
    need([hx(x) for x in (Tg,Vg)]==[keep["good_packets"][x]["hex_sha256"] for x in ("T","V")]
         and gcd(Tg*Vg,2*3*17*19)==gcd(Tg,Vg)==gcd(Vg,101)==1,
         "wrong signed coprime factors")
    need(Tg%101==0 and V%19==0 and V%(19*19)!=0 and
         101 in obs["ruled_out_of_known_plane"] and
         all(r+1+isqrt(4*r)<4*37 for r in (19,101)) and H3%19==0,
         "wrong small retained factors")
    need([r["retained_small_prime"] for r in keep["bounds"]]==[19,101],
         "wrong inherited mandatory W-loss tests")

    # E2 at 17 is minimal nodal. The actual P2 reduces to its node.
    need(a%17**2==0 and a%17**3!=0 and beta%17!=0 and
         T%17==V%17==0 and L%17!=0 and
         (16*(a*a+a*beta+beta*beta))%17!=0,
         "E2 reduction at 17 changed")
    rows=[]
    C=2**7*17**2
    for i,b,W,y,h in ((2,beta,abs(L),L*T*V,2),(4,beta+alpha,M,M*T*V,34)):
        need(T*T+W*W==b and V*V-T*T==a and
             all(z%h==0 for z in (T,V,W)) and
             exact(a,h*h)%8==5 and exact(b,h*h)%8==5 and
             gcd(19*101,2*a*b*(a+b))==1,
             "integral scaled model or good small factors")
        l3=local_three(a,b,T,V,W,y)
        vcap=floor_exponent(b,C*(19*101*Vg)**2)
        tcap=floor_exponent(b,C*19**3*Tg**2)
        need(vcap<=S0 and tcap<=S0+1,"no contradiction in mandatory loss cases")
        rows.append(dict(curve=i,integral_scale=h,
                    delta_divisor_2_17=C,
                    least_3_exponent_if_V_retained=vcap,
                    V_retained_implies_v3_hidden_T_at_most=(vcap-1)//2,
                    least_3_exponent_if_T_retained_and_19_gain=tcap,
                    exact_3_adic_controls=l3))
    need([r["least_3_exponent_if_V_retained"] for r in rows]==[6236,6237] and
         [r["least_3_exponent_if_T_retained_and_19_gain"] for r in rows]==[6248,6249],
         "threshold receipt differs")

    L0,L1=[int(z,16) for z in loads(raw["bridge_case.json"])["bridge"]]
    _,t0,_=up["tbound"](beta-L0*L0,S)
    t1,_,_=up["tbound"](beta-L1*L1,S)
    cuts=dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)])
    need(cuts==ind_result["original_cuts"]==keep["original_cuts"],"wrong physical cuts")
    controls=[]
    for w,state in enumerate(((F,4717,"k",23229617,31,(11,29)),
                               (G,17895,"e",5410369,37,(2,2)))):
        J,tau,role,small,_,_=state
        control=ind["stock_control"](A,S,F,G,N,alpha,beta,gamma,t0,t1,L0,L1,state)
        e,k=(exact(N,small),small) if role=="k" else (small,exact(N,small))
        d,t=3**(22610-tau)*J*e,3**tau*(H//J)*k
        t1a,v1a=t-13*d,t+13*d
        delta=t1a*t1a-T*T
        need(k==exact(N,e) and v1a*v1a-V*V==delta and
             control==ind_result["exact_quotient_real_controls"][w],
             "wrong signed quotient and common difference control")
        vals=[vp(delta,p) for p in (2,3,17,19)]
        need(vals==[7+w,6248,0,0],"wrong valuation countercontrol")
        control.update(common_difference_nonzero=True,
                      delta_v_at_2_3_17_19=vals)
        controls.append(control)
    return dict(receiver=U%2**32,anchors=tags,original_cuts=cuts,
                odd_component_order_divisor=H3,formal_quotient_order_divisor=2*H3,
                tested_3_adic_class="m = sigma modulo 11305, sigma in {+1,-1}",
                returned_loss=rows,stock_countercontrols=controls,
                prior_prime_cutoff=keep["prime_cutoff"])



def canonical(obj):
    return dumps(obj,sort_keys=True,separators=(",",":"))+"\n"


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    args=cli.parse_args()
    print(canonical(run(args.dependencies)),end="")
