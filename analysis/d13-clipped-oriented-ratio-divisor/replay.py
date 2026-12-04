#!/usr/bin/env python3
"""Clipped reduced-ratio divisor and 3-power scale certificate."""
from ast import literal_eval
from hashlib import sha256
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from sys import argv

RETURN_SHA="4b3acc3df5702d054a1e74ed876e5998cc13d4030ff9a921dfa79e76e9f03381"
ORIENTED_SHA="aa68fefc9ce7762dfc0c28ed956e1a02a8f8089e8c4752d60119b800b3099d48"
P=13
M=22610


def need(ok,label):
    if not ok:
        raise ValueError(label)


def exact(x,d):
    y,r=divmod(x,d)
    need(r==0,"literal division")
    return y


def ceil(x,d):
    return -((-x)//d)


def strip3(x):
    i=0
    while x%3==0:
        x//=3
        i+=1
    return i,x


def scale_exponent(h0,r):
    """All j with 3^j=h0 mod 13^r, as one class or no class."""
    low={1:0,3:1,9:2}.get(h0%P)
    if low is None:
        return None
    j,order=low,3
    mod=P
    for _ in range(1,r):
        mod*=P
        options=[j+i*order for i in range(P) if pow(3,j+i*order,mod)==h0%mod]
        need(len(options)==1,"exact order-13 lift of the exponent")
        j=options[0]
        order*=P
    return j,order


def first_power_at_least(target,jmax):
    lo,hi=0,jmax+1
    while lo<hi:
        middle=(lo+hi)//2
        if 3**middle<target:
            lo=middle+1
        else:
            hi=middle
    return lo


def inverse_window(C,L0,L1):
    """Integral x such that L0<=x−13C/x<=L1."""
    def at(L,up):
        n=L*L+52*C
        z=isqrt(n)
        return (ceil(L+z+int(z*z!=n),2) if up else (L+z)//2)

    def signed_test(x,L):
        return x*x-13*C-L*x

    lo,hi=at(L0,True),at(L1,False)
    need(signed_test(lo-1,L0)<0<=signed_test(lo,L0)
         and signed_test(hi,L1)<=0<signed_test(hi+1,L1),"exact adjacent directed endpoint tests")
    return lo,hi


def scale_cut(A,S,ct,N,u,v,bbox,tbox):
    """Exact exponent interval for real endpoint and literal divisor gates."""
    need(u>0 and v>0 and gcd(u,v)==1,"positive reduced direction")
    if (A%v) or ((ct*N)%u):
        return None
    divisors=gcd(exact(A,v),exact(ct*N,u))
    cap,rest=strip3(divisors)
    need(rest==1,"only common ternary scale")
    low=max(1,ceil(bbox[0],v),ceil(tbox[0],u))
    high=min(bbox[1]//v,tbox[1]//u,3**cap)
    if low>high:
        return None
    i=first_power_at_least(low,cap)
    j=first_power_at_least(high+1,cap)-1
    return (i,j,cap) if i<=j else None


def scale_prefix(O,U,A,S,u,v,r,interval,tau):
    """Clipped exponent progressions, with a fixed phase requirement if supplied."""
    mod=P**r
    if v%P==0:
        return (),[],[]
    rho=u*pow(v,-1,P*mod)%(P*mod)
    if rho%P!=5:
        return (),[],[]
    roots=O["ratio_roots"](rho,U,A,S,r)
    scale_classes=[]
    for b0 in roots:
        h0=b0*pow(v,-1,mod)%mod
        res=scale_exponent(h0,r)
        if res is not None:
            scale_classes.append(res)
    need(len(scale_classes)<=1,"opposite b signs cannot both be ternary scales")
    if interval is None:
        return roots,scale_classes,[]
    low,high,_=interval
    if tau is not None:
        phase=tau-strip3(u)[0]
        low=max(low,phase)
        high=min(high,phase)
    result=[]
    for anchor,period in scale_classes:
        left=low+(anchor-low)%period
        if left<=high:
            right=high-(high-anchor)%period
            result.append((left,right,period))
    return roots,scale_classes,result


def local_cylinders(O,U,A,S,v13,phase_j=None):
    """Ratio classes after imposing a reduced denominator and optional ternary phase."""
    old=[]
    new=[]
    for r in range(5,169,13):
        b=O["ratio_roots"](r,U,A,S,1)
        if not b:
            continue
        old.append(r)
        classes=[(x*pow(v13,-1,P))%P for x in b]
        if any(x in (1,3,9) if phase_j is None else x==pow(3,phase_j,P) for x in classes):
            new.append(r)
    return old,new


def exact_pair(R,A,S,N,cd,ct,U,u,v,j,bbox,tbox):
    h=3**j
    b,t=v*h,u*h
    need(bbox[0]<=b<=bbox[1] and tbox[0]<=t<=tbox[1],"both exact original endpoint windows")
    a,k=exact(A,b),exact(t,ct)
    e=exact(N,k)
    d=cd*e
    need(a*b==A and e*k==N and d*t==S,"literal minus and both phase-labelled plus products")
    L,T=b-13*a,t-13*d
    M0,V=b+13*a,t+13*d
    need(L<0<T<V and M0*M0-L*L==52*A and V*V-T*T==52*S,"literal signed square differences")
    x,y=exact(3*L+2*T,26),exact(3*T-2*L,26)
    W=(x,y)
    Wa=(x+3*a,y-2*a)
    Wd=(x+2*d,y+3*d)
    Wad=(Wa[0]+2*d,Wa[1]+3*d)

    def signed(u,v):
        return (2*(u[0]*v[0]-u[1]*v[1]),2*(u[0]*v[1]+u[1]*v[0]))

    minus,plus=signed(W,Wad),signed(Wa,Wd)
    energy=exact(169*(a*a+d*d)+b*b+t*t,26)
    B,g,Vmax=map(R.__getitem__,("B","G3","U_MAX"))
    need(B<energy<=Vmax and (energy%64,energy%3)==(27,2)
         and sum(z*z for z in minus)==energy*energy-B*B
         and sum(z*z for z in plus)==energy*energy-g*g
         and tuple(y-x for x,y in zip(minus,plus))==(24*a*d,10*a*d),
         "exact own receiver, original heads, signed orientation and Gaussian norms")
    z=h*h
    polynomial=(u*u+v*v)*z*z-26*U*z+169*(exact(A,v)**2+exact(S,u)**2)
    need((polynomial==0)==(energy==U),"scalar exact fixed-U equation")
    return (a,b,d,t),energy


def reduced_from_coefficient(P0,ct,A0,N):
    need(P0>0 and (A0*N)%P0==0,"coefficient is a genuine divisor")
    u,v=ct*P0,A0
    common=gcd(u,v)
    return exact(u,common),exact(v,common)


def main(paths):
    ax,phase,stock,ret,ori=paths
    need(sha256(Path(ret).read_bytes()).hexdigest()==RETURN_SHA
         and sha256(Path(ori).read_bytes()).hexdigest()==ORIENTED_SHA,"pinned predecessor sources")
    R=run_path(ret)
    O=run_path(ori)
    R["bytes_pin"](phase,R["PHASE_SHA"],R["PHASE_BLOB"])
    Q=run_path(phase)
    anchors=loads(R["bytes_pin"](ax,R["AXES_SHA"],R["AXES_BLOB"]))
    stock=[int(v,16)**j for v,j in literal_eval(R["bytes_pin"](stock,R["STOCK_SHA"],R["STOCK_BLOB"]).decode("ascii"))]
    A,S,B,g,Vmax=map(R.__getitem__,("A","S","B","G3","U_MAX"))
    A0=exact(A,P)
    F=Q["cyclo"](15504)
    G=exact(Q["cyclo"](139536),5302369)
    N=exact(S,g*F*G)
    need(gcd(A,S)==g==3**M and gcd(A0,N)==1 and gcd(A0*N,P)==1
         and N%3!=0 and prod(stock)*g==S and stock[34:37:2]==[F,G],"real factorizations and gcd of axes")
    height=26*(Vmax-B)
    W=isqrt(height-1)
    bbox=inverse_window(A,-W,-1)
    tbox=inverse_window(S,1,W)
    need(2*Vmax<3*B-g and 4*bbox[0]**2>13*A and bbox[1]**2<13*A,
         "signed scale window shorter than factor two")
    out=[]
    for i,row in enumerate(anchors):
        U,L,M0,T,V,d,t,a,b=Q["anchor"](row,A,S,B,g)
        tag=(1694572635,337744603)[i]
        tau=M-row["ell"]
        cd,ct=3**row["ell"]*F,3**tau*G
        e,k=exact(d,cd),exact(t,ct)
        coeff=k*exact(a,P)
        u,v=reduced_from_coefficient(coeff,ct,A0,N)
        j,unit=strip3(gcd(b,t))
        need(U%2**32==tag and unit==1 and (t,b)==(u*3**j,v*3**j) and e*k==N,
             "exact coefficient normalization and original common scale")
        interval=scale_cut(A,S,ct,N,u,v,bbox,tbox)
        roots,classes,survivors=scale_prefix(O,U,A,S,u,v,5,interval,tau)
        need(interval is not None and interval[:2]==(j,j)
             and survivors==[(j,j,85683)] and len(roots)==2,"unique clipped true scale")
        original,energy=exact_pair(R,A,S,N,cd,ct,U,u,v,j,bbox,tbox)
        need(original==(a,b,d,t) and energy==U,"literal anchor both products and fixed energy")
        old,cubic=local_cylinders(O,U,A,S,v%P)
        _,phased=local_cylinders(O,U,A,S,v%P,j)
        expected=((96,135,148),148) if i==0 else ((18,83,109),18)
        need((tuple(cubic),phased[0])==expected and len(old)==6 and len(phased)==1,
             "half of the old ratio cylinders and single phase cylinder")

        remove,add,own_tag,bad_r=((2,6,20),(13,19),1415830363,44) if i==0 else (
                                 (9,15),(11,12),1213578331,122)
        den,num=prod(stock[x] for x in remove),prod(stock[x] for x in add)
        need(gcd(num,den)==1 and e%den==0 and k%num==0,"actual new reciprocal exchange")
        e1,k1=exact(e,den)*num,exact(k,num)*den
        need(e1*k1==N,"literal countercontrol stock")
        coeff1=k1*exact(a,P)
        u1,v1=reduced_from_coefficient(coeff1,ct,A0,N)
        t1=ct*k1
        interval1=scale_cut(A,S,ct,N,u1,v1,bbox,tbox)
        first_roots,first_classes,first_survive=scale_prefix(O,U,A,S,u1,v1,1,interval1,tau)
        need(v1==v and t1==u1*3**j and interval1 is not None and interval1[:2]==(j,j)
             and u1*pow(v1,-1,169)%169==bad_r and len(first_roots)==2
             and not first_classes and not first_survive,"actual local ratio whose denominator forbids any common scale")
        axes1,own=exact_pair(R,A,S,N,cd,ct,U,u1,v1,j,bbox,tbox)
        need(axes1==(a,b,cd*e1,t1) and own%2**32==own_tag and own!=U,"native countercontrol")
        own_roots,_,own_survive=scale_prefix(O,own,A,S,u1,v1,5,interval1,tau)
        need(b%P**5 in own_roots and own_survive==[(j,j,85683)],"control closes at own receiver")
        marked,inert=R["rows"](own)
        out.append({"fixed_U_tag":tag,"phase_tau":tau,"reduced_denominator_mod13":v%P,
                    "common_scale_exponent":j,"exact_exponent_clip":[j,j],
                    "depth5_b_prefixes":roots,"depth5_exponent_class":classes[0],
                    "allowed_ratio_before_scale":old,"allowed_ratio_with_any_ternary_scale":cubic,
                    "allowed_ratio_with_native_phase":phased,
                    "control":{"remove":remove,"add":add,"own_U_tag":own_tag,"old_allowed_ratio":bad_r,
                               "target_b_prefixes_mod13":first_roots,"no_ternary_scale":True,
                               "literal_ek_N":True,"both_signed_norms_and_heads":True,"ordinary_height":True,
                               "own_rows":marked,"own_all_42_inert":inert,
                               "axis_sha256":list(map(R["hexhash"],axes1))}})
    print(R["canon"]({"receivers":out,"directed_b_t_box_sha256":[list(map(R["hexhash"],q))
                       for q in (bbox,tbox)],"literal_N_sha256":R["hexhash"](N)}).decode("ascii"))


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES PHASE STOCK RETURN_REPLAY ORIENTED_REPLAY")
    main(argv[1:])
