#!/usr/bin/env python3
"""Exact p=11 product-discriminant gate on the native D13 zero chart."""
from argparse import ArgumentParser
from ast import literal_eval
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

PHASE_SHA = "302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
STOCK_SHA = "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
PRIOR_SHA = "fe50f88854d6eff7284e0692e8bccd7ebcee32c778c15d320ca0b35f60e550fe"
P = 11
SQUARES = {x*x%P for x in range(1,P)}

def need(ok,why):
    if not ok:
        raise ValueError(why)

def pin(raw,h):
    need(sha256(raw).hexdigest()==h,"mismatched source bytes")
    return raw

def divide(n,d):
    q,r=divmod(n,d)
    need(r==0,"inexact ordinary quotient")
    return q

def ceil(n,d):
    return -((-n)//d)

def octets(x):
    return sha256(format(x,"x").encode("ascii")).hexdigest()

def value(n):
    need(n!=0,"valuation of zero")
    k=0
    while n%P==0:
        n//=P
        k+=1
    return k,n%P

def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n),m*n

def first_address(lo,hi,r,m):
    x=lo+(r-lo)%m
    need(lo<=x<=hi,"no address in the literal real box")
    return x

def lift(fn,der,r,k):
    q=P
    need(fn(r)%P==0 and der(r)%P,"wrong simple-root premise")
    for _ in range(1,k):
        r+=q*(-divide(fn(r),q)*pow(der(r),-1,P)%P)
        q*=P
    need(fn(r)%q==0,"wrong lifted root")
    return r

def root(n,r,k):
    return lift(lambda x:x*x-n,lambda x:2*x,r,k)

def main(inp,phase,prior):
    axes=loads(phase["pin"](inp/"axes.json",phase["PINS"]["axes.json"]))
    bridge=loads(phase["pin"](inp/"bridge_case.json",phase["PINS"]["bridge_case.json"]))
    stock=[int(x,16)**e for x,e in literal_eval(pin((inp/"compact_stock.txt").read_bytes(),STOCK_SHA).decode())]
    m=22610
    g,B=3**m,3**92378
    A,S=(B-g)//2,(B+g)//2
    A0=divide(A,g)
    F,G=phase["cyclo"](15504),divide(phase["cyclo"](139536),5302369)
    N=divide(S,g*F*G)
    need(stock[34]==F and stock[36]==G and prod(stock)*g==S and
         N*F*G==A0+1 and gcd(A0,N)==1 and (F%96,G%96,N%96)==(1,1,17)
         and gcd(G*F*N*A0,11)==1,"wrong original stock & good units")
    anchor=[phase["anchor"](a,A,S,B,g) for a in axes]
    tags=[x[0]%2**32 for x in anchor]
    U,L,M,T,V,d,t,_,_=anchor[0]
    alpha,beta=52*A,26*(U-B)
    K=13*g*F*N
    Z=26*U
    a,b,c,d0=(13*3**(m-1))**2,(3*A0)**2,G*G,K*K
    need(tags==[1694572635,337744603]==prior["anchors"]
         and U.bit_length()==146417 and octets(U)==prior["receiver_U_sha"]
         and (G%11,K%11,N%11,beta%11,alpha%11)==(6,1,7,5,5)
         and (a%11,b%11,c%11,d0%11,Z%11)==(9,3,3,1,3)
         and 4*G*K==52*S and gcd(U,3*676*A0*N)==1
         and a*b-c*d0==-169*B*g
         and 2*beta+alpha+52*S==52*U
         and beta*(beta+52*S)==676*(U-B)*(U+g),"changed full receiver or mod-11 model")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts=dict(L=[octets(L0),octets(L1)],t=[octets(t0),octets(t1)])
    need(cuts==prior["original_cuts"] and L<L0<L1<0 and t<t0<=t1
         and prior["exact_branch"]==dict(J="f34",tau=0,s=1,b_v3=1,a_v3=m-1,w_mod96=1),
         "changed original directed slice")
    divisor=26*3**(m-1)
    def u_endpoint(L):
        rad=L*L+alpha
        y=(isqrt(rad)-L)//divisor
        v=divisor*y+L
        need(0<v and v*v<=rad<(v+divisor)**2,"wrong exact minus-axis endpoint")
        return y,y+(v*v!=rad)
    u0,u1=u_endpoint(L1)[1],u_endpoint(L0)[0]
    k0,k1=ceil(t0,G),t1//G
    need(0<u0<=u1 and 0<k0<=k1,"bad coefficient boxes")

    def side(k,mod):
        T=(G*k-K*pow(k,-1,mod))%mod
        return (T,(beta-T*T)%mod,(beta+alpha-T*T)%mod)
    unit_table=[[k,*side(k,11)] for k in range(1,11)]
    good=[k for k,T,L2,M2 in unit_table if L2 in SQUARES and M2 in SQUARES]
    need(good==[4,5,6,7] and all(L and M for _,_,L,M in unit_table)
         and (beta*(beta+52*S))%11 not in SQUARES
         and ((beta+alpha)*(beta+alpha+52*S))%11 not in SQUARES,
         "changed complete local branches")

    def discr(r):
        z=r*r
        return Z*Z*z-4*(c*z+b)*(d0+a*z)
    def deriv(r):
        z=r*r
        return 2*r*(Z*Z-4*(c*(d0+a*z)+a*(c*z+b)))
    def integer_equation(u,k):
        r=u*k
        return (c*r*r+b)*k**4-Z*r*r*k*k+(d0+a*r*r)*r*r
    need(discr(4)%121==55 and deriv(4)%11==9
         and (Z*4**2)*pow(2*(c*4**2+b),-1,11)%11==5,
         "wrong selected ramified product coordinate")
    centers=[lift(discr,deriv,4,k) for k in range(1,6)]
    need(centers==[4,92,939,7594,36876],"wrong exact product center digits")
    bad1=[4+11*j for j in range(11) if 4+11*j!=centers[1]]
    bad2=[centers[1]+121*j for j in range(11)
          if (j-7)%11 not in SQUARES|{0}]
    need(all(value(discr(r))[0]==1 for r in bad1) and
         all(value(discr(r))[0]==2 and value(discr(r))[1] not in SQUARES
             for r in bad2),"wrong predeclared higher residue obstructions")

    # Signed unit-side lift. A square discriminant (including zero) is
    # exactly the local r gate. This finite control lifts both roots
    # independently at a specified square digit with the literal constants.
    prec=5
    r=92
    mod=P**prec
    v,j=value(discr(r))
    need(v==2 and j in SQUARES,"wrong square-axis control")
    nu=divide(discr(r),P**2)
    ss=P*root(nu,next(x for x in range(1,P) if x*x%P==j),prec-1)
    k2=r*(Z*r+ss)*pow(2*(c*r*r+b),-1,mod)%mod
    kl=root(k2,4,prec)
    ul=r*pow(kl,-1,mod)%mod
    need(kl%11==4 and ul%11==1 and integer_equation(ul,kl)%mod==0,
         "product passed without literal same-k local circle")
    bad2r=334
    need(bad2r in bad2 and value(discr(bad2r))==(2,10),
         "wrong higher adverse digit")
    kk2=(Z*bad2r**2)*pow(2*(c*bad2r**2+b),-1,121)%121
    kb=root(kk2,4,2)
    ub=bad2r*pow(kb,-1,121)%121
    need(integer_equation(ub,kb)%121==0,"higher adverse did not pass depth two")

    # Choose the smallest addresses inside both actual coefficient boxes.
    # Enforce the displayed 3-primary plus residue and the original signed
    # 13 direction on these rational chart controls. They carry no divisor claim.
    def control(r_name,r_res,r_mod,k_res,k_mod,expected):
        kbase,km=crt(97,864,1,13)
        kbase,km=crt(kbase,km,k_res,k_mod)
        k=first_address(k0,k1,kbase,km)
        Ru=r_res*pow(k,-1,r_mod)%r_mod
        # v13(u)=1, T=5L mod13 follows from k=1 mod13.
        ustub=13*(15*divide(A0,13)*pow(G,-1,13)%13)
        need(ustub%169,"wrong original Gaussian unit")
        ubase,um=crt(2,16,1,3)
        ubase,um=crt(ubase,um,ustub,169)
        ubase,um=crt(ubase,um,Ru,r_mod)
        u=first_address(u0,u1,ubase,um)
        rq=u*k
        aq,bq=3**(m-1)*u,Fraction(3*A0,u)
        eq,dq=Fraction(N,k),g*F*Fraction(N,k)
        tq=G*k
        Lq,Mq=bq-13*aq,bq+13*aq
        Tq,Vq=tq-13*dq,tq+13*dq
        xi,eta=(3*Lq+2*Tq)/26,(3*Tq-2*Lq)/26
        need(L0<=Lq<=L1<0<Mq and t0<=tq<=t1 and 0<Tq<Vq
             and aq*bq==A and eq*k==N and dq*tq==S and
             Mq*Mq-Lq*Lq==alpha and Vq*Vq-Tq*Tq==52*S and
             gcd(26,xi.denominator*eta.denominator)==1,
             "lost original rational signs, both cuts or local Gaussian direction")
        # Integral residues of the actual rational axes at 11.
        rb=lambda q,j:(q.numerator*pow(q.denominator,-1,j))%j
        mod_joint=11**expected
        need(k%96==1 and k%11==4 and u%11==1 and
             integer_equation(u,k)%mod_joint==0 and
             (rb(Lq,mod_joint)**2+rb(Tq,mod_joint)**2-beta)%mod_joint==0,
             "wrong complete projected square/stock congruence")
        n,j=value(discr(rq))
        actual_prod=(A0%u==0 and N%k==0)
        need(not actual_prod and Lq*Lq+Tq*Tq!=beta,
             "relaxed coordinates unexpectedly actual")
        return dict(name=r_name,r_residue=rq%r_mod,r_modulus=r_mod,
                    discr_v11=n,discr_unit_mod11=j,
                    verified_same_point_mod11_power=expected,
                    u_h=octets(u),k_h=octets(k),r_h=octets(rq),
                    exact_rational_stock=True,two_real_directed_cuts=True,
                    local_gaussian_at_2_13=True,literal_integer_stock=False)

    reject1=control("fails_second_digit",4,121,4,11,1)
    reject2=control("fails_third_digit",bad2r,1331,kb,121,2)
    local=control("passes_local_square_gate",92,mod,kl,mod,prec)
    need((reject1["discr_v11"],reject2["discr_v11"],local["discr_v11"])==(1,2,2)
         and reject2["discr_unit_mod11"] not in SQUARES
         and local["discr_unit_mod11"] in SQUARES,"bad controlled precision")

    # A genuine integer stock pair in the new selected residue chart.
    # Its real heights fail, so it is a dividend-positive control only.
    us=26*37*757
    ks=prod(stock[i] for i in (3,18,32))
    as0=3**(m-1)*us
    bs0=3*divide(A0,us)
    es=divide(N,ks)
    ds,ts=g*F*es,G*ks
    Ls,Ms=bs0-13*as0,bs0+13*as0
    Ts,Vs=ts-13*ds,ts+13*ds
    divide(3*Ls+2*Ts,26)
    divide(3*Ts-2*Ls,26)
    need(as0*bs0==A and ds*ts==S and es*ks==N
         and us%3 and bs0%3==0 and bs0%9
         and (us%11,ks%11,ks%96,ks%27)==(1,4,1,16)
         and (us*ks)%121==103 and value(discr(us*ks))[0]==1
         and Ms*Ms-Ls*Ls==alpha and Vs*Vs-Ts*Ts==52*S
         and (Ls*Ls+Ts*Ts-beta)%11==0 and Ls*Ls+Ts*Ts!=beta
         and Ls>L1 and ts<t0 and Ts<0 and Vs>0
         and octets(ks)=="e40c0a616dfb920b454fd24857dbf63a25b8c6ae7f05c1e8209902863a08eb90",
         "wrong exact integer stock adverse")

    # True stock carry-in kept separately from the new paired-coordinate controls.
    idx=prior["control"]["stock_indices"]
    w=prod(stock[i] for i in idx)
    e=divide(N,w)
    dd,tt=g*F*e,G*w
    TT,VV=tt-13*dd,tt+13*dd
    L2=beta-TT*TT
    need(e*w==N and dd*tt==S and w%96==1 and w%11==1
         and w%27==16 and k0<=w<=k1 and t0<=tt<=t1 and 0<TT<VV
         and L1*L1<=L2<=L0*L0 and VV*VV-TT*TT==52*S
         and [octets(z) for z in (w,dd,tt)]==
             [prior["control"][j] for j in ("w_h","d_h","t_h")]
         and [L2%11,(L2+alpha)%11]==[2,7],"wrong literal old control")

    return dict(receiver_tag=U%2**32,U_h=octets(U),anchors=tags,original_cuts=cuts,
                branch=dict(J="f34",tau=0,a_v3=m-1,b_v3=1,k_mod96=1,
                            selected_k_mod11=4,selected_u_mod11=1),
                unit_table=unit_table,
                local_center_mod11_powers=centers,derivative_mod11=9,
                exact_disallowed_r_mod121=bad1,exact_disallowed_r_mod1331_above92=bad2,
                u_endpoints_h=[octets(u0),octets(u1)],k_endpoints_h=[octets(k0),octets(k1)],
                projected_product_endpoints_h=[octets(u0*k0),octets(u1*k1)],
                real_integer_center_impossible=True,
                U_coprime_to_3_676_and_original_product_stock=True,
                resultant_critical_factors_coprime_on_U_support=True,
                modular_controls=[reject1,reject2,local],
                true_paired_stock_adverse=dict(u=us,k_stock_indices=[3,18,32],
                    k_h=octets(ks),r_mod121=(us*ks)%121,discr_v11=value(discr(us*ks))[0],
                    literal_ek_N_ab_A=True,gaussian_integer=True,
                    both_cuts_fail=True,first_square_fails=True),
                prior_true_stock=dict(k_h=octets(w),literal_ek_N=True,both_real_cuts=True,
                                     radicands_mod11=[2,7],original_witness=False),
                full_zero_branch_closed=False)

if __name__=="__main__":
    ap=ArgumentParser(description=__doc__)
    for arg in ("inputs","phase","prior_receipt"):
        ap.add_argument(arg,type=Path)
    v=ap.parse_args()
    pin(v.phase.read_bytes(),PHASE_SHA)
    data=loads(pin(v.prior_receipt.read_bytes(),PRIOR_SHA))
    print(dumps(main(v.inputs,run_path(str(v.phase)),data),sort_keys=True,separators=(",",":")))
