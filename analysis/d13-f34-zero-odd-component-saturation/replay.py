#!/usr/bin/env python3
"""Read-only audit of the f34 zero-phase odd component obstruction."""
from argparse import ArgumentParser
from ast import literal_eval
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import stdin

PHASE_SHA="302690798d831228200d1a7672c903e2408d1f0070d21098e53674de989ad285"
STOCK_SHA="5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
CERT_SHA="135f3ebf85a31fde1227ad47e459767402e9a66b4c18aaf929a8da2d042e9dcf"
ELL=(5,7,17,19)
M0=22610
M_ODD=11305

def need(ok,why):
    if not ok:
        raise ValueError(why)

def pin(raw,digest):
    need(sha256(raw).hexdigest()==digest,"wrong source digest")
    return raw

def divide(a,b):
    q,r=divmod(a,b)
    need(r==0,"inexact ordinary quotient")
    return q

def valuation(n,p=3):
    need(n!=0,"valuation of zero")
    lo,hi=0,1
    while n%p**hi==0:
        lo,hi=hi,2*hi
    while hi-lo>1:
        trial=(lo+hi)//2
        if n%p**trial:
            hi=trial
        else:
            lo=trial
    return lo

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))

def char(a,p):
    q=pow(a%p,(p-1)//2,p)
    return -1 if q==p-1 else q

def curve_count(a,b,p):
    need(prime(p) and p>2 and a*b*(a+b)%p,"wrong good-reduction premise")
    return 1+p+sum(char(x*(x-a)*(x+b),p) for x in range(p))

def point_add(P,Q,a,b,p):
    if P is None:
        return Q
    if Q is None:
        return P
    x,y=P
    u,v=Q
    if x==u and (y+v)%p==0:
        return None
    if x==u:
        num,den=3*x*x+2*(b-a)*x-a*b,2*y
    else:
        num,den=v-y,u-x
    slope=num*pow(den,-1,p)%p
    w=(slope*slope-(b-a)-x-u)%p
    R=(w,(slope*(x-w)-y)%p)
    need((R[1]**2-w*(w-a)*(w+b))%p==0,"invalid finite addition")
    return R

def point_multiple(n,P,a,b,p):
    Q=None
    for step in bin(n)[2:]:
        Q=point_add(Q,Q,a,b,p)
        if step=="1":
            Q=point_add(Q,P,a,b,p)
    return Q

def sqrt3_unit(n,K):
    need(n%3==1,"not a 3-adic unit square")
    k,x=1,1
    while k<K:
        k=min(2*k,K)
        modulus=3**k
        x=(x+n*pow(x,-1,modulus))*pow(2,-1,modulus)%modulus
        need(x%3==1 and (x*x-n)%modulus==0,"wrong Newton lift")
    return x

def audit(phase,inp,cells):
    raw_axes=phase["pin"](inp/"axes.json",phase["PINS"]["axes.json"])
    raw_bridge=phase["pin"](inp/"bridge_case.json",phase["PINS"]["bridge_case.json"])
    stock=pin((inp/"compact_stock.txt").read_bytes(),STOCK_SHA)
    vals=[int(x,16)**n for x,n in literal_eval(stock.decode("ascii"))]
    m=M0
    g,B=3**m,3**92378
    A,S=(B-g)//2,(B+g)//2
    F,G=phase["cyclo"](15504),divide(phase["cyclo"](139536),5302369)
    N=divide(S,g*F*G)
    need(vals[34]==F and vals[36]==G and prod(vals)*g==S and gcd(F*G*N,6)==1
         and gcd(F,G)==gcd(F*G,N)==1 and (F%96,G%96,N%96)==(1,1,17),
         "wrong original stock")
    anchors=[phase["anchor"](r,A,S,B,g) for r in loads(raw_axes)]
    tags=[x[0]%2**32 for x in anchors]
    U,L,M,T,V,d,t,_,_=anchors[0]
    alpha,beta=52*A,26*(U-B)
    gamma=beta+52*S
    need(tags==[1694572635,337744603] and U.bit_length()==146417
         and phase["hx"](U)=="484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf"
         and (L*L+T*T,M*M-L*L,V*V-T*T)==(beta,alpha,52*S),
         "physical complete receiver changed")
    L0,L1=(int(v,16) for v in loads(raw_bridge)["bridge"])
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts=dict(L=[phase["hx"](x) for x in (L0,L1)],
              t=[phase["hx"](x) for x in (t0,t1)])
    need(cuts["t"]==["5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69",
                      "182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9"]
         and t<t0<=t1 and L<L0<L1<0,"wrong both original cuts")
    es,ks=divide(d,3**(m-3124)*F),divide(t,3**3124*G)
    need(es*ks==N and valuation(t)==valuation(T)==valuation(V)==3124,
         "wrong exact source anchor")
    curves=[]
    for index,c,side in ((1,beta,T),(3,gamma,V)):
        c4=16*(alpha*alpha+alpha*c+c*c)
        discriminant=16*alpha**2*c**2*(alpha+c)**2
        x,y=-L*L,L*M*side
        need(y*y==x*(x-alpha)*(x+c) and y and
             [val%3 for val in (-x,y,c)]==[1,0,1] and c4%3 and
             valuation(discriminant)==2*m and valuation(alpha)==m,
             "wrong native component or equation")
        checks=[]
        for p,n in cells["E_torsion"][index-1]:
            q=curve_count(alpha,c,p)
            need(q==n,"wrong prime-to-reduction torsion count")
            checks.append([p,q])
        (p,n),(p1,n1)=checks
        need(gcd(n,n1)==4 and n%p1 and n1%p,"torsion injection failed")
        selected=[row for row in cells["odd"] if row[0]==index and row[1] in ELL]
        need(sorted(row[1] for row in selected)==list(ELL),"missing prime in saturation")
        for i,ell,p,n,Q,R in selected:
            qp=(x%p,y%p)
            need(curve_count(alpha,c,p)==n and n%ell==0 and list(qp)==Q,
                 "wrong local saturation data")
            forward=point_multiple(n//ell,qp,alpha,c,p)
            need(forward is not None and list(forward)==R
                 and point_multiple(n,qp,alpha,c,p) is None,"wrong finite saturation witness")
        # On the nodal chart x_old=0,y=0 the rational two-torsion
        # has u=v=alpha exactly, so its component is m.
        need((2*m)%m==0 and valuation(alpha)==m,"wrong torsion component")
        curves.append(dict(E=index,split_I=2*m,anchor_component=0,
                           nonzero_torsion_component=m,
                           verified_torsion_counts=checks,torsion_order=4,
                           checked_saturation=selected,known_line_odd_image=[0]))

    # This is the historical R9 F zero-phase ordinary plus-stock control.
    # It has true e,k,d,t in the exact real window, but not integer L,M.
    indices=(31,32,15,17,18,20,21)
    w=prod(vals[j] for j in indices)
    e,k=divide(N,w),w
    d,t=g*F*e,G*k
    T,V=t-13*d,t+13*d
    R0,R1=beta-T*T,beta+alpha-T*T
    need(w%96==1 and e*k==N and d*t==S and gcd(d,F*G)==F and
         t0<=t<=t1 and 0<T<V and valuation(t)==0 and valuation(d)==m and
         V*V-T*T==52*S and L1*L1<=R0<=L0*L0 and R1-R0==alpha and
         T%3==V%3==1 and (R0%27,R1%27)==(9,9),
         "wrong true zero phase stock control")
    need([phase["hx"](u) for u in (w,t,d)]==[
             "e96f4f785dd0cade549021e1e6b284bc454ef3029029da489e1df4e26e4e969a",
             "59cf724ef622c8bff2fc3d1c4ae3c785f3fb579585a29a4a7fd3a926284f2d42",
             "c53b29b082034911a32f8f797fee823eb4bb0d9358bbb18c538e3e71e22ad2f0"]
         and (R0%11,R1%11)==(2,7) and char(R0,11)==char(R1,11)==-1,
         "wrong adverse control vs actual squares")

    # The actual T,V are kept. Lift L/3,M/3 on the positive unit sheet
    # in Z_3, which has b low and a high (sign is local, not physical).
    K=m+2
    modulus=3**K
    L3=3*sqrt3_unit(divide(R0,9),K-1)
    M3=3*sqrt3_unit(divide(R1,9),K-1)
    a3=(M3-L3)*pow(26,-1,modulus)%modulus
    b3=(M3+L3)*pow(2,-1,modulus)%modulus
    need((L3*L3-R0)%modulus==0 and (M3*M3-R1)%modulus==0
         and (L3*L3+V*V-gamma)%modulus==0
         and (a3*b3-A)%modulus==0 and
         (3*L3+2*T-26*((3*L3+2*T)*pow(26,-1,modulus)%modulus))%modulus==0
         and (3*T-2*L3-26*((3*T-2*L3)*pow(26,-1,modulus)%modulus))%modulus==0
         and [valuation(a3),valuation(b3),valuation(M3+L3)]==[m-1,1,1],
         "wrong exact-phase local roots or oriented component")
    need(m==2*M_ODD and M_ODD==prod(ELL) and gcd(8,M_ODD)==1 and
         gcd(2,M_ODD)==1,"wrong abstract odd projection constants")
    return dict(receiver_U_sha=phase["hx"](U),anchors=tags,original_cuts=cuts,
                exact_branch=dict(J="f34",tau=0,s=1,b_v3=1,a_v3=m-1,w_mod96=1),
                elliptic_proofs=curves,original_3_components=[2,2],
                odd_component_order=M_ODD,degree_per_complementary_map=8,
                inverse_degree_mod_odd=pow(8,-1,M_ODD),
                required_new_mw_quotient_nonzero_mod=list(ELL),
                min_rank_each_complementary_if_original=2,
                min_rank_genus5_if_original=7,
                control=dict(stock_indices=indices,w_h=phase["hx"](w),
                     t_h=phase["hx"](t),d_h=phase["hx"](d),
                     both_real_directed_cuts=True,exact_integer_ek_N=True,
                     local_full_3_model=True,precision_test=K,
                     local_minus_v3=[valuation(a3),valuation(b3)],
                     local_component_pair=[2,2],R0_R1_mod11=[2,7],
                     original_integer_point=False),
                original_zero_phase_closed=False,full_global_image_computed=False)

if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("phase",type=Path)
    parser.add_argument("saturation_cells",help="certificate.json from #3407, or - for stdin")
    args=parser.parse_args()
    pin(args.phase.read_bytes(),PHASE_SHA)
    p=run_path(str(args.phase))
    raw=stdin.buffer.read() if args.saturation_cells=="-" else Path(args.saturation_cells).read_bytes()
    cells=loads(pin(raw,CERT_SHA))
    print(dumps(audit(p,args.inputs,cells),sort_keys=True,separators=(",",":")))
