#!/usr/bin/env python3
"""Factorization-free odd-index bound on the actual R7-02 known spans."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads,dumps
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path

UPSTREAM = {
    "replay.py": "991efa114abb20eec8dad8ea90e275dce58f4db8f268ca9e5fbf39703cba071d",
    "receipt.json": "25f3088f23ba18d56325787a67f86e05a612c2fade7d3eea547f6db933f6ca96",
}
# Good places are selected only from the earlier small reduction controls.
PLACES = (7,11,19,23,31)


def need(ok,why):
    if not ok:
        raise ValueError(why)


def hx(n):
    return sha256(format(n,"x").encode()).hexdigest()


def exact(n,d):
    q,r=divmod(n,d)
    need(r==0,"nonintegral frozen quotient")
    return q


def digest(data):
    return sha256(data).hexdigest()


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def local(a,b,u,v,y,w,p):
    need(prime(p) and p>=3,"invalid good-place prime")
    aa,bb=a%p,b%p
    if aa*bb*(aa+bb)%p==0:
        return None
    hist=[0]*p
    for x in range(p):
        hist[x*x%p]+=1
    group=1+sum(hist[x*(x-aa)*(x+bb)%p] for x in range(p))
    # The whole finite group order is 31-smooth, no new saturation tested.
    tail=group
    for l in (2,3,5,7,11,13,17,19,23,29,31):
        while tail%l==0:
            tail//=l
    need(tail==1,"possible unknown prime in the finite group order")
    if v%p==0:
        need(gcd(u,v)==1 and w%p==0,"incorrect point-at-infinity chart")
        den=v
        k=0
        while den%p==0:
            den//=p
            k+=1
        need(k>=2 and k%2==0,"invalid formal denominator")
        return group,1,k//2
    need(w%p!=0,"bad integral ordinate")
    x=u*pow(v,-1,p)%p
    yy=y*pow(w,-1,p)%p
    need((yy*yy-x*(x-aa)*(x+bb))%p==0,"wrong anchor image")
    point=x,yy
    state=None
    for n in range(1,group+1):
        if state is None:
            state=point
        else:
            X,Y=state
            if X==x and (Y+yy)%p==0:
                need(group%n==0,"invalid reduction order")
                return group,n,1
            if X==x:
                num,den=3*X*X+2*(bb-aa)*X-aa*bb,2*Y
            else:
                num,den=yy-Y,x-X
            s=num*pow(den,-1,p)%p
            xx=(s*s-(bb-aa)-X-x)%p
            state=xx,(s*(X-xx)-Y)%p
    raise ValueError("order exceeded the exact finite group cardinality")


def bound(a,b,point,p):
    group,n,e0=point
    c=max(a,b)
    D=c**4*(a+b)**2
    C=c**3
    # Find the first formal depth s with 3 h_c([n*p^(s-e0)]R)
    # at least log_2 D + 1. All comparisons use integers.
    threshold=(2*D+C-1)//C
    bits=threshold.bit_length()
    block=6*(p.bit_length()-1)
    lo,hi=e0-1,max(e0,(bits+block-1)//block)
    while hi-lo>1:
        mid=(hi+lo)//2
        if p**(6*mid)>=threshold:
            hi=mid
        else:
            lo=mid
    need(p**(6*hi)>=threshold and (hi==e0 or p**(6*(hi-1))<threshold),
         "threshold bracket failure")
    return group,n,e0,hi,D,C


def search(curve,b2):
    a,b,u0,v0,y,w=curve
    c=max(a,b)
    comm=gcd(u0,v0)
    u,v=u0//comm,v0//comm
    need(w>0 and y*y*v**3==w*w*u*(u-a*v)*(u+b*v),"an altered elliptic anchor")
    # 1/4 times the weighted upper bound for 2P. The old b2 is the
    # unweighted ordinary-projective bit length, so include bits(c).
    upper=3*(b2+c.bit_length())+4
    runs=[]
    for p in PLACES:
        point=local(a,b,u,v,y,w,p)
        if point is None:
            continue
        group,n,e0,first,D,C=bound(a,b,point,p)
        for dep in range(first,first+3):
            m=n*p**(dep-e0)
            delta=(C*p**(6*dep)//D).bit_length()-1
            need(delta>0,"nonpositive structural height floor")
            # hhat(R) >= delta log(2)/(3*m^2)
            # hhat(P) < upper log(2)/12. Thus 4*delta*q^2 < upper*m^2.
            cap=isqrt((upper*m*m-1)//(4*delta))
            need(4*delta*cap*cap<upper*m*m<=4*delta*(cap+1)**2,
                 "wrong strict integral maximum")
            runs.append((cap,p,group,n,e0,dep,delta,upper,m))
    need(bool(runs),"no tested good-reduction place")
    return min(runs)


def exp37(cap):
    lo,hi=0,(cap.bit_length()+4)//5
    while hi-lo>1:
        m=(hi+lo)//2
        if 37**m<=cap:
            lo=m
        else:
            hi=m
    need(37**lo<=cap<37**(lo+1),"valuation cap")
    return lo


def stock_control(A,S,F,G,N,al,be,ga,t0,t1,L0,L1,state):
    J,tau,role,w,p,rr=state
    H=F*G
    e,k=(exact(N,w),w) if role=="k" else (w,exact(N,w))
    d,t=3**(22610-tau)*J*e,3**tau*(H//J)*k
    T,V=t-13*d,t+13*d
    a=be-T*T
    M2=a+al
    need(al==52*A and e*k==N and k==exact(N,e) and d*t==S and gcd(d,H)==J
         and t0<=t<=t1 and t%3**tau==0 and t%3**(tau+1)!=0
         and 0<T<V and V*V==ga-a and V*V-T*T==52*S
         and exact(V-T,26)==d and exact(V+T,2)==t
         and 0<L1*L1<a<L0*L0<be and M2>a
         and (a%p,M2%p)==rr and all(pow(r,(p-1)//2,p)==p-1 for r in rr),
         "real bridge countercontrol lost native cuts, stock or two squares")
    # As exact interval arithmetic on W=M+L and X=2*L*W, use
    # X=2a-sqrt(4a(a+alpha)), selecting the negative root.
    delta=4*a*M2
    sd=isqrt(delta)
    Xfloor=2*a-sd-(sd*sd!=delta)
    Xceil=2*a-sd
    need(-al<Xfloor<Xceil<0,"real point is integral or outside the genus-two chamber")
    # At this Q, X+alpha is positive and Y=4*W³*T*V>0.
    # Algebraic L=-sqrt(a), M=+sqrt(M2) are fixed, not modular choices.
    return dict(stock=34 if J==F else 36,tau=tau,role=role,small_cofactor=w,
                e_sha256=hx(e),k_sha256=hx(k),exact_k_equals_N_over_e=True,
                original_signs=["-","+","+","+"],both_cuts=True,
                X_floor_sha256=hx(Xfloor),X_ceil_sha256=hx(Xceil),
                integer_L_and_M=[False,False],integer_X=False,nonresidue_prime=p,residues=list(rr))


def run(root,wide=False):
    for name,h in UPSTREAM.items():
        need(digest((root/name).read_bytes())==h,"wrong R7-02 predecessor")
    parent=run_path(str(root/"replay.py"))
    fixed=root/"fixed_inputs"
    files={}
    for name,h in parent["PINS"].items():
        raw=(fixed/name).read_bytes()
        need(digest(raw)==h,"wrong original input")
        files[name]=raw
    record=loads((root/"receipt.json").read_bytes())
    B,g=3**92378,3**22610
    A,S=exact(B-g,2),exact(B+g,2)
    F=parent["cyclo"](15504)
    G=exact(parent["cyclo"](139536),5302369)
    H,N=F*G,exact(S,g*F*G)
    anchors=[parent["reconstruct"](row,B,g,A,S,H,F) for row in loads(files["axes.json"])]
    need([r[0]%2**32 for r in anchors]==record["anchors"],"original anchors")
    U,roots,_,_=anchors[0]
    need(hx(U)==record["receiver_digest"],"wrong receiver")
    al,be,ga=52*A,26*(U-B),26*(U-B)+52*S
    curves=parent["curves"](al,be,ga,*roots)
    rows=[]
    for i,curve in enumerate(curves,1):
        hrow=record["height"][i-1]
        need(hrow[0]==i and hrow[2]>0,"wrong predecessor height row")
        cap,p,Np,n,e0,s,delta,upper,m=search(curve,hrow[1])
        row=dict(i=i,p=p,group=Np,anchor_order=n,base_formal_depth=e0,
                 forced_formal_depth=s,delta_times_log2_over_3=delta,
                 height_upper_times_log2_over_12=upper,multiplier_bits=m.bit_length(),
                 index_upper_bits=cap.bit_length(),index_upper_sha256=hx(cap),
                 upper_v_ell_for_all_ell_ge_37=exp37(cap))
        if wide:
            row["upper_hex"]=format(cap,"x")
        rows.append((cap,row))
    cap2,cap4=rows[1][0],rows[3][0]
    Hcap=cap2*cap4
    endpoint=loads(files["bridge_case.json"])["bridge"]
    L0,L1=map(lambda z:int(z,16),endpoint)
    _,t0,_=parent["tbound"](be-L0*L0,S)
    t1,_,_=parent["tbound"](be-L1*L1,S)
    need([hx(t0),hx(t1)]==record["endpoints"]["t"] and
         [hx(L0),hx(L1)]==record["endpoints"]["L"],"wrong signed cuts")
    adverse=[stock_control(A,S,F,G,N,al,be,ga,t0,t1,L0,L1,r)
             for r in ((F,4717,"k",23229617,31,(11,29)),
                       (G,17895,"e",5410369,37,(2,2)))]
    ans=dict(receiver=U%2**32,anchors=record["anchors"],
             original_cuts=dict(L=[hx(L0),hx(L1)],t=[hx(t0),hx(t1)]),
             bounds=[r for _,r in rows],
             known_plane=dict(product_index_upper_bits=Hcap.bit_length(),
                 product_index_upper_sha256=hx(Hcap),
                 prime_power_upper_bits=max(cap2,cap4).bit_length(),
                 upper_exponent_v_ell_for_all_ell_ge_37=exp37(max(cap2,cap4)),
                 upper_index_v_ell_for_all_ell_ge_37=exp37(cap2)+exp37(cap4)),
             exact_quotient_real_controls=adverse)
    if wide:
        ans["known_plane"]["product_index_upper_hex"]=format(Hcap,"x")
    return ans


def canonical(r):
    return dumps(r,sort_keys=True,separators=(",",":"))+"\n"


if __name__=="__main__":
    cli=ArgumentParser(description=__doc__)
    cli.add_argument("predecessor",type=Path)
    cli.add_argument("--wide",action="store_true")
    args=cli.parse_args()
    print(canonical(run(args.predecessor,args.wide)),end="")
