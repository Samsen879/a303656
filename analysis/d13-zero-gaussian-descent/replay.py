#!/usr/bin/env python3
"""Native D13 zero-phase Gaussian gcd descent, with literal stock controls."""
from argparse import ArgumentParser
from typing import NamedTuple
from ast import literal_eval
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
STOCK_SHA="5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
PRIOR_SHA="671a038bd8b490a6c81c5425f9d0eada9a69a42f9cc4d013b4b1c8b1f04ad3cf"

def need(ok,reason):
    if not ok:
        raise ValueError(reason)

def pin(data,expected):
    need(sha256(data).hexdigest()==expected,"source bytes differ")
    return data

def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()

def exact(n,d):
    q,r=divmod(n,d)
    need(r==0,"inexact source division")
    return q

def ceil(n,d):
    return -((-n)//d)

def norm(z):
    u,v=z
    return u*u+v*v

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def conjugate(z):
    return z[0],-z[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def gaussian_div(z,w):
    n=norm(w)
    a,b=mul(z,conjugate(w))
    return exact(a,n),exact(b,n)

def gaussian_gcd(z,w):
    steps=0
    while w!=(0,0):
        n=norm(w)
        a,b=mul(z,conjugate(w))
        q=((2*a+n)//(2*n),(2*b+n)//(2*n))
        r=sub(z,mul(q,w))
        need(2*norm(r)<=n,"inexact Euclidean descent")
        z,w=w,r
        steps+=1
    return z,steps

def positive_associate(z):
    x,y=z
    matches=[p for p in ((x,y),(-y,x),(-x,-y),(y,-x)) if min(p)>0]
    need(len(matches)==1,"no positive Gaussian associate")
    return matches[0]

def recover(Y,X,c):
    """Choose the positive original sign, then recover both norm factors."""
    need(Y>0 and X>0 and gcd(Y,2*c)==1,"bad norm or primitive real part")
    square=X*Y-c*c
    need(square>0,"no positive imaginary sign")
    W=isqrt(square)
    need(W*W==square,"projected Gaussian norm requires a square")
    Z=(-c,W)
    z,steps=gaussian_gcd((Y,0),Z)
    z=positive_associate(z)
    w=gaussian_div(Z,z)
    need(norm(z)==Y and norm(w)==X and min(w)>0,"wrong signed norm factor")
    return z,w,W,steps

def energy_data(a,b,d,t,m):
    h1,h2=(min(vp3(x),vp3(y)) for x,y in ((a,d),(b,t)))
    div1,div2=3**h1,3**h2
    p=(exact(a,div1),exact(d,div1))
    q=(exact(b,div2),exact(t,div2))
    P,Q=norm(p),norm(q)
    M,W=mul(p,q)
    c=3**(m-h1-h2)
    need(M==-c and W>0 and gcd(P,Q)==1 and gcd(P*Q,6)==1
         and gcd(*p)==gcd(*q)==1 and P*Q==c*c+W*W,
         "not the exact primitive Gaussian factorization")
    Z=169*div1*div1*P+div2*div2*Q
    return h1,h2,p,q,P,Q,c,W,Z

def vp3(n):
    lo,hi=0,1
    need(n!=0,"valuation of zero")
    while n%3**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        k=(lo+hi)//2
        if n%3**k:
            hi=k
        else:
            lo=k
    return lo

def ghash(z):
    return [hx(n) for n in z]

class Contract(NamedTuple):
    U: int
    A: int
    S: int
    B: int
    g: int
    F: int
    G: int
    N: int
    m: int
    L0: int
    L1: int
    t0: int
    t1: int

def lift_zero(Y, slot, C):
    """Recover an original integer or raise at the first exact failed gate."""
    j=3**(C.m-1)
    need(slot in ("F","G"),"invalid physical label")
    need(Y>0 and gcd(Y,6)==1,"small norm is not an odd ternary unit")
    if slot=="F":
        X=26*C.U-169*j*j*Y
    else:
        X=exact(26*C.U-j*j*Y,169)
    need(X>0 and gcd(X,6)==1 and gcd(X,Y)==1,"invalid complementary norm")
    need((X if slot=="F" else Y)%13==0 and (X if slot=="F" else Y)%169!=0,
         "wrong norm ownership at 3+2i")
    z,w,W,_=recover(Y,X,3)
    need(W%13==11 and W%169!=128,"wrong positive 13-adic orientation or depth")
    if slot=="F":
        a,d=(j*n for n in z)
        b,t=w
        e,k=exact(d,C.g*C.F),exact(t,C.G)
        need(k%96==1,"wrong inherited F stock class")
    else:
        b,t=(j*n for n in z)
        a,d=w
        e,k=exact(d,C.G),exact(t,C.g*C.F)
    need(min(a,b,d,t,e,k)>0 and a*b==C.A and d*t==C.S and e*k==C.N,
         "not the literal positive stocks")
    wanted=(C.m-1,1,C.m,0) if slot=="F" else (1,C.m-1,0,C.m)
    need(tuple(map(vp3,(a,b,d,t)))==wanted,"not the literal phase")
    L,M=b-13*a,b+13*a
    T,V=t-13*d,t+13*d
    need(C.L0<=L<=C.L1 and C.t0<=t<=C.t1 and T>0 and V>0,
         "outside the original directed box")
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    need(L*L+T*T==26*(C.U-C.B) and M*M-L*L==52*C.A
         and V*V-T*T==52*C.S,"wrong original squares")
    return a,b,d,t,e,k,x,y

def from_fixed_norm(U,g,h1,h2,R,Hplus):
    need(Hplus>0 and R*R+Hplus*Hplus==U*U-g*g,"wrong fixed Gaussian norm")
    P=exact(U-R,13*3**(2*h1))
    Q=exact(13*(U+R),3**(2*h2))
    W=exact(Hplus,3**(h1+h2))
    return P,Q,W

def oriented(W,c):
    return (5*W-c)%13==0 and (W*W+c*c)%169!=0

def audit(inp,phase,prior,candidate=None,slot=None):
    axes=loads(phase["pin"](inp/"axes.json",phase["PINS"]["axes.json"]))
    bridge=loads(phase["pin"](inp/"bridge_case.json",phase["PINS"]["bridge_case.json"]))
    stock=[int(v,16)**e for v,e in literal_eval(pin((inp/"compact_stock.txt").read_bytes(),STOCK_SHA).decode())]
    m=22610
    g,B=3**m,3**92378
    A,S=(B-g)//2,(B+g)//2
    A0=exact(A,g)
    F,G=phase["cyclo"](15504),exact(phase["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(stock[34]==F and stock[36]==G and prod(stock)*g==S
         and gcd(A,S)==g and gcd(S,26)==1 and S%4==1,
         "wrong authentic primitive stocks")
    anchors=[phase["anchor"](a,A,S,B,g) for a in axes]
    U,L,M,T,V,d,t,a,b=anchors[0]
    Z=26*U
    alpha,beta=52*A,26*(U-B)
    tags=[r[0]%2**32 for r in anchors]
    L0,L1=(int(x,16) for x in bridge["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts=dict(L=[hx(x) for x in (L0,L1)],t=[hx(x) for x in (t0,t1)])
    need(tags==[1694572635,337744603]==prior["anchors"]
         and prior["branch"]["k_mod96"]==1
         and cuts==prior["original_cuts"] and hx(U)==prior["U_h"] and U.bit_length()==146417
         and beta%16==4 and A%2==0 and gcd(U,78)==1 and A0%13==0 and A0%169!=0
         and L<L0<L1<0 and t<t0<=t1,
         "wrong complete receiver or actual directed cuts")
    h=3**(m-1)
    C=Contract(U,A,S,B,g,F,G,N,m,L0,L1,t0,t1)
    if candidate is not None:
        return dict(original_candidate_h=list(map(hx,lift_zero(candidate,slot,C))),J=slot)

    # Exact monotone inverse boxes for the new small-side norm.
    def minus_endpoint(L,sign,den):
        p=L*L+alpha
        n=(isqrt(p)+sign*L)//den
        r=den*n-sign*L
        need(r>=0 and r*r<=p<(r+den)**2,"wrong radical endpoint")
        return n,n+(r*r!=p)
    F_a=(minus_endpoint(L1,-1,26*h)[1],minus_endpoint(L0,-1,26*h)[0])
    F_d=(ceil(S,h*t1),S//(h*t0))
    G_b=(minus_endpoint(L0,1,2*h)[1],minus_endpoint(L1,1,2*h)[0])
    G_t=(ceil(t0,h),t1//h)
    bounds=[]
    for J,first,second in (("F",F_a,F_d),("G",G_b,G_t)):
        need(0<first[0]<=first[1] and 0<second[0]<=second[1],"empty directed box")
        yl,yh=first[0]**2+second[0]**2,first[1]**2+second[1]**2
        # For G the bound is a true closed rational receiver interval,
        # converted to integer endpoints by ceil/floor.
        rl,rh=(U-13*h*h*yh,U-13*h*h*yl) if J=="F" else (ceil(h*h*yl,13)-U,h*h*yh//13-U)
        bounds.append(dict(J=J,Y_h=[hx(yl),hx(yh)],Y_bits=[yl.bit_length(),yh.bit_length()],
                           component_boxes_h=[list(map(hx,first)),list(map(hx,second))],
                           R_h=[hx(rl),hx(rh)]))

    # The literal anchor tests the actual receiver and both simultaneous
    # Gaussian norms, with its positive ternary phase kept explicit.
    h1,h2,p,q,P,Q,c,W,zsum=energy_data(a,b,d,t,m)
    need(zsum==Z and (h1,h2)==(0,3124) and L*L+T*T==beta and
         M*M-L*L==alpha and V*V-T*T==52*S,"wrong ordinary source anchor")
    e0,k0=exact(d,3**(m-3124)*F),exact(t,3**3124*G)
    need(e0*k0==N and d*t==S and a*b==A,"wrong literal anchor factorization")
    # The given source anchor supplies the possible gcd. Verify its two
    # exact Gaussian quotients and norm rather than repeating a long descent.
    need(gaussian_div((P,0),p)==conjugate(p) and gaussian_div((-c,W),p)==q
         and min(p)>0,"wrong exact quotients for the receiver Gaussian gcd")
    R=exact(3**(2*h2)*Q-169*3**(2*h1)*P,26)
    W1,W2=a*t+b*d,a*t-b*d
    need(0<W2<W1 and W1==3**(h1+h2)*W and
         R*R+W1*W1==U*U-g*g and R*R+W2*W2==U*U-B*B and
         exact(U-R,13*3**(2*h1))==P and exact(13*(U+R),3**(2*h2))==Q,
         "wrong simultaneous fixed norm or original sign")
    a13,b13=vp13_pair(a,b)
    need(a13==1 and b13==0 and (t-5*b)%13==0
         and Q%13==0 and Q%169!=0 and oriented(W,c)
         and (-5*W-c)%13!=0,
         "wrong necessary Gaussian orientation")

    # Actual #3550 ordinary factors, in the chosen F zero phase but
    # outside the cuts and on the wrong circle. Its full conjugate
    # stock reflection gives the G zero phase with the exchanged labels.
    inherited=prior["true_paired_stock_adverse"]
    u=inherited["u"]
    k=prod(stock[i] for i in inherited["k_stock_indices"])
    e=exact(N,k)
    a,b,d,t=h*u,3*exact(A0,u),g*F*e,G*k
    need(hx(k)==inherited["k_h"] and e*k==N and a*b==A and d*t==S and k%96==1 and
         (vp3(a),vp3(b),vp3(d),vp3(t))==(m-1,1,m,0),
         "wrong F zero stock control")
    h1,h2,p,q,P,Q,c,W,zsum=energy_data(a,b,d,t,m)
    need((h1,h2,c)==(m-1,0,3) and zsum!=Z and t<t0
         and b-13*a>L1 and t-13*d<0,"F control silently became physical")
    pp,qq,WW,steps0=recover(P,Q,c)
    need((pp,qq,WW)==(p,q,W) and (5*W-c)%13==0
         and (-5*W-c)%13!=0 and norm((-3,W))==P*Q,
         "wrong literal F stock lift or sign control")
    need(W%13==11,"wrong signed shallow control")
    # Exhaust a single orientation digit, including the unique bad lift.
    need([w for w in range(169) if w%13==11 and (w*w+9)%169==0]==[128],
         "wrong depth-two orientation control")
    p_bad,q_bad,W_bad,_=recover(97,169,3)
    need((p_bad,q_bad,W_bad)==((9,4),(5,12),128) and not oriented(W_bad,3),
         "exact depth-two Gaussian adverse")
    h1,h2,p1,q1,P1,Q1,c1,W1,zsum1=energy_data(b,a,t,d,m)
    need((h1,h2,p1,q1,P1,Q1,c1,W1)==(0,m-1,q,p,Q,P,c,W)
         and zsum1!=Z and zsum1%26!=0
         and t==G*k and d==g*F*e and e*k==N
         and d>t1 and a-13*b<L0 and d-13*t>0,
         "wrong label transfer or excluded native orientation")

    # The elementary diagnostic really needs the coprimality at 2c:
    # norm(-3+6i)=45, but gcd(3,-3+6i) has norm 9, not 3.
    gg,_=gaussian_gcd((3,0),(-3,6))
    need(norm(gg)==9 and norm((-3,6))==45,"primitive real-part adverse changed")
    return dict(receiver_tag=U%2**32,U_h=hx(U),anchor_tags=tags,original_cuts=cuts,
                scope=dict(F=[0,m-1,1],G=[m,1,m-1],records=["tau","v3_a","v3_b"],F_k_mod96=1),
                Y_and_R_directed_bounds=bounds,mandatory_positive_W=dict(mod13=11,forbidden_mod169=128,valuated_norm={"F":"X","G":"Y"}),
                exact_two_fixed_norms_anchor=dict(tau=3124,h=[0,3124],R_h=hx(R),
                    imag_coords_h=ghash(recover_anchor_imags(anchors[0])),
                    exact_gaussian_quotients=True,exact_receiver=True,inside_bridge=False),
                true_F_control=dict(exact_ek_N=True,g_h=ghash(p),q_h=ghash(q),W_h=hx(W),
                                    euclid_steps=steps0,positive_13_orientation=True,
                                    real_height=False,correct_receiver=False),
                true_G_reflected_stock=dict(exact_ek_N=True,phase=m,J="G",same_small_norm=True,
                                            correct_receiver=False,real_height=False,energy_not_divisible_by26=True),
                depth_two_adverse=dict(P=97,Q=169,W=128,p=[9,4],q=[5,12],fixed_receiver=False),
                nonprimitive_adverse=dict(Y=3,Z=[-3,6],gaussian_gcd_norm=9),
                no_original_zero_phase_closure=True)

def recover_anchor_imags(anchor):
    a,b,d,t=anchor[7],anchor[8],anchor[5],anchor[6]
    return a*t+b*d,a*t-b*d

def vp13_pair(a,b):
    def val(n):
        s=0
        while n%13==0:
            s+=1
            n//=13
        return s
    return val(a),val(b)

if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    for arg in ("inputs","phase","prior_receipt"):
        ap.add_argument(arg,type=Path)
    ap.add_argument("--Y-hex",type=lambda s:int(s,16))
    ap.add_argument("--slot",choices=("F","G"))
    v=ap.parse_args()
    if (v.Y_hex is None)!=(v.slot is None):
        ap.error("--Y-hex and --slot are used together")
    pin(v.phase.read_bytes(),PHASE_SHA)
    source=loads(pin(v.prior_receipt.read_bytes(),PRIOR_SHA))
    print(dumps(audit(v.inputs,run_path(str(v.phase)),source,v.Y_hex,v.slot),sort_keys=True,separators=(",",":")))
