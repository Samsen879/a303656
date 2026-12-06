#!/usr/bin/env python3
"""Actual E2 odd-index local obstructions and their E4 transfer."""
from argparse import ArgumentParser
from functools import cache
from hashlib import sha256
from json import loads,dumps
from math import gcd,isqrt,lcm,prod
from pathlib import Path
from runpy import run_path

PINS = {
    "r7-02-synchronized-integral-chamber": {
        "replay.py": "991efa114abb20eec8dad8ea90e275dce58f4db8f268ca9e5fbf39703cba071d",
        "receipt.json": "25f3088f23ba18d56325787a67f86e05a612c2fade7d3eea547f6db933f6ca96",
    },
    "r7-02-synchronized-rational-span-odd-index": {
        "replay.py": "d009fcba599bd748ab4c8cc0b6049dabbdc29091159b8465253ad7744e454f53",
        "receipt.json": "7963c8beef278fb1f040aee28b3533063de1554bd54fbcbf92dcf2c2b7e1a220",
    },
}
T_PRIMES = (101,131,139)
L_PRIME = 244843


def need(ok,why):
    if not ok:
        raise ValueError(why)


def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral native expression")
    return q


def valuation(x,p):
    need(x!=0,"valuation of zero in a finite certificate")
    n=0
    while x%p==0:
        x//=p
        n+=1
    return n


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def pin(path,h):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==h,f"bad dependency {path.name}")
    return raw


def source(root,key):
    path=root/key
    for name,h in PINS[key].items():
        pin(path/name,h)
    return run_path(str(path/"replay.py")),loads((path/"receipt.json").read_bytes())


def double_depth(a,b,P,p):
    x,y=P
    need(prime(p) and p>=7 and a*b*(a+b)%p!=0,"good reduction premise")
    need(y%p==0 and y%(p*p)!=0,"expected ordinate valuation one")
    deriv=(3*x*x+2*(b-a)*x-a*b)%p
    need(deriv!=0 and x*(x-a)*(x+b)%p==0,"not an unramified branch point")
    return dict(order=2,formal_depth=1,ordinate_over_p_mod_p=(y//p)%p,
                tangent_derivative_mod_p=deriv)


def mul(n,P,add):
    R=None
    for bit in bin(n)[2:]:
        R=add(R,R)
        if bit=="1":
            R=add(R,P)
    return R


def adder(a,b,p,lift=False):
    mod=p*p if lift else p
    c,d=(b-a)%mod,-a*b%mod
    def add(P,Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y=P
        u,v=Q
        if x==u and (y+v)%mod==0:
            need(not lift,"affine lift attempted to enter formal chart")
            return None
        if P==Q:
            num,den=3*x*x+2*c*x+d,2*y
        else:
            num,den=v-y,u-x
        need(den%p!=0,"nonunit slope in lifted affine chain")
        s=num*pow(den,-1,mod)%mod
        z=(s*s-c-x-u)%mod
        return z,(s*(x-z)-y)%mod
    return add


def reduction_order(p,P,add):
    upper=p+1+isqrt(4*p)
    stride=isqrt(upper)+1
    babies={None:0}
    q=P
    for j in range(1,stride):
        need(q not in babies,"unexpected small order on the pinned control")
        babies[q]=j
        q=add(q,P)
    step=q
    for i in range(1,stride+1):
        if q in babies:
            return i*stride-babies[q]
        q=add(q,step)
    raise ValueError("order beyond Hasse bound")


def short_division_check(a,b,P,p,n):
    # At p>3, the integral short chart X=9x+3(b-a), Y=27y
    # is related by a p-adic unit scale and translation.
    mod=p*p
    c,d=b-a,-a*b
    A,B=(81*d-27*c*c)%mod,(54*c**3-243*c*d)%mod
    X,Y=(9*P[0]+3*c)%mod,27*P[1]%mod
    need((Y*Y-X**3-A*X-B)%mod==0,"short chart mismatch")
    inv=pow(2*Y,-1,mod)

    @cache
    def psi(k):
        if k<2:
            return k
        if k==2:
            return 2*Y%mod
        if k==3:
            return (3*X**4+6*A*X*X+12*B*X-A*A)%mod
        if k==4:
            return (4*Y*(X**6+5*A*X**4+20*B*X**3-5*A*A*X*X-4*A*B*X-8*B*B-A**3))%mod
        j=k//2
        if k%2:
            return (psi(j+2)*psi(j)**3-psi(j-1)*psi(j+1)**3)%mod
        return (psi(j)*inv*(psi(j+2)*psi(j-1)**2-psi(j-2)*psi(j+1)**2))%mod

    h=psi(n)
    g=(X*h*h-psi(n-1)*psi(n+1))%mod
    need(h%p==0 and h!=0 and g%p!=0,"division polynomial depth is not one")
    return [h,g]


def transferred(a,b,P,p):
    need(a*b*(a+b)%p!=0 and P[1]%p!=0,"invalid E4 transfer premise")
    pP=tuple(x%p for x in P)
    add=adder(a,b,p)
    n=reduction_order(p,pP,add)
    factors=(2,2,5,31,197)
    need(n==prod(factors) and all(prime(l) for l in set(factors)) and
         mul(n,pP,add) is None and
         all(mul(n//l,pP,add) is not None for l in set(factors)),
         "order or exact order factorization disagrees")
    z=mul(n//2,tuple(x%(p*p) for x in P),adder(a,b,p,True))
    need(z is not None and (z[1]*z[1]-z[0]*(z[0]-a)*(z[0]+b))%(p*p)==0,
         "wrong point on lifted half-order chart")
    result=double_depth(a,b,z,p)
    result.update(order=n,half_order_point_mod_p2=list(z),
                  short_division_polynomials_mod_p2=short_division_check(a,b,P,p,n))
    need(result["ordinate_over_p_mod_p"]==95227,"wrong lifted depth control")
    return result


def run(root):
    up,old=source(root,"r7-02-synchronized-integral-chamber")
    ind,older=source(root,"r7-02-synchronized-rational-span-odd-index")
    frozen=root/"r7-02-synchronized-integral-chamber"/"fixed_inputs"
    raw={n:pin(frozen/n,h) for n,h in up["PINS"].items()}
    B,g=3**92378,3**22610
    A,S=exact(B-g,2),exact(B+g,2)
    F=up["cyclo"](15504)
    G=exact(up["cyclo"](139536),5302369)
    H,N=F*G,exact(S,g*F*G)
    anchors=[up["reconstruct"](row,B,g,A,S,H,F) for row in loads(raw["axes.json"])]
    U,(L,T,M,V),_,_=anchors[0]
    tags=[r[0]%2**32 for r in anchors]
    need(tags==old["anchors"]==older["anchors"] and U%2**32==1694572635
         and hx(U)==old["receiver_digest"],"receiver or true anchor changed")
    alpha,beta=52*A,26*(U-B)
    a,b,b4=52*S,beta,alpha+beta
    gamma=beta+a
    need(L*L+T*T==beta and M*M-L*L==alpha and V*V-T*T==a,"lost signed axes")
    P2,P4=(-T*T,L*T*V),(-T*T,M*T*V)

    # Three exact, factorization-free good-support extractions.
    LL=exact(abs(L),2)
    TT=exact(T,4*3**3124*17*29)
    VV=exact(V,2*3**3124*17*19)
    D2,D4=2*a*b*(a+b),2*a*b4*(a+b4)
    need(gcd(LL*TT*VV,D2)==gcd(TT*VV,D4)==1 and
         gcd(TT,VV)==gcd(TT*VV,L*M)==1,
         "claimed good or independent support failed")
    need(gcd(a,b)==52 and gcd(a,b4)==52*17**2 and
         11000**11000>max(a,b,b4,a+b,a+b4),"wrong large bad-place cap")
    K=lcm(*range(1,129))
    extractedL=gcd(pow(2,K,LL)-1,LL)
    extractedT=gcd(pow(2,K,TT)-1,TT)
    need(extractedL==L_PRIME and extractedT==prod(T_PRIMES) and
         all(prime(p) and p>31 and K%(p-1)==0 for p in (L_PRIME,*T_PRIMES)),
         "wrong fixed p-1 extraction or unproved exposed factor")
    points=[]
    for p in T_PRIMES:
        need(valuation(TT,p)==1,"T factor is repeated")
        points.append(dict(p=p,origin="T",E2=double_depth(a,b,P2,p),
                           E4=double_depth(a,b4,P4,p)))
    p=L_PRIME
    need(valuation(LL,p)==1,"L factor is repeated")
    points.append(dict(p=p,origin="L",E2=double_depth(a,b,P2,p),
                       E4=transferred(a,b4,P4,p)))

    # Bad-model control: y vanishes but doubling stays outside the formal chart.
    p=17
    x,y=P2
    rf,rg=(x*x+a*b)**2,4*y*y
    bad=[valuation(z,p) for z in (a,b,a+b,y,rf,rg)]
    need(bad==[2,0,0,2,4,4] and x%p==0,"wrong bad branch control")
    # At an actual good depth-one seed, multiplying the exact formal point
    # [2]P2 by p raises depth to two. This is a local positive control,
    # expressed by its exact scalar, without expanding [2p]P2.
    local_positive=dict(p=L_PRIME,source="P2",
                        exact_multiple=2*L_PRIME,formal_depth=2)

    L0,L1=(int(z,16) for z in loads(raw["bridge_case.json"])["bridge"])
    _,t0,_=up["tbound"](beta-L0*L0,S)
    t1,_,_=up["tbound"](beta-L1*L1,S)
    cuts=older["original_cuts"]
    need([hx(L0),hx(L1)]==cuts["L"]==old["endpoints"]["L"] and
         [hx(t0),hx(t1)]==cuts["t"]==old["endpoints"]["t"],"original cuts changed")
    control=[ind["stock_control"](A,S,F,G,N,alpha,beta,gamma,t0,t1,L0,L1,state)
             for state in ((F,4717,"k",23229617,31,(11,29)),
                           (G,17895,"e",5410369,37,(2,2)))]
    need(control==older["exact_quotient_real_controls"],"real quotient control changed")
    return dict(receiver=U%2**32,anchor_tags=tags,original_cuts=cuts,
                exact_quotient_real_controls=control,
                normalized_ordinates=[hx(v) for v in (LL,TT,VV)],
                extraction_exponent_bits=K.bit_length(),
                extracted=[extractedL,extractedT],certified_prime_obstructions=points,
                ruled_out_of_known_plane=[*T_PRIMES,L_PRIME],
                bad_control=dict(p=17,valuations_a_b_aplusb_y_F_G=bad,
                                 x_2P_valuation=0,formal_after_doubling=False),
                exact_formal_positive=local_positive,
                large_bad_place_uniform_floor=11000)


def canonical(r):
    return dumps(r,sort_keys=True,separators=(",",":"))+"\n"


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("dependencies",type=Path)
    args=cli.parse_args()
    print(canonical(run(args.dependencies)),end="")
