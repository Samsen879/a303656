#!/usr/bin/env python3
"""Exact two-partial Phi54/Phi18 chart and degree/height compensation."""

from ast import literal_eval
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

HERE=Path(__file__).resolve().parent
PINS=loads((HERE/"sources.json").read_bytes())
J=3**22609
G3=3*J
B=3**92378
A,S=(B-G3)//2,(B+G3)//2
A0=A//G3
P54=(19441,19927)
P18=(19,37)
E3=(97,577,769)
SEEDS=(
    ("F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),668356,1199641),
    ("G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),8411170,1998097),
)
PASS=(6,19,24,76,171,513,969,2584,4104)
FAIL={
    "F":(19,36,38,68,72,102,108,136,612,2584,2907,4104,8721,23256,34884),
    "G":(6,9,51,57,76,108,171,612,2584,4104),
}
EXPECTED={
    "F":((322,17,4),(1180,41,4),(1180,34,6),(244,5,0)),
    "G":((673,45,4),(2622,58,6),(2622,89,7),(583,36,5)),
}


def need(cond,reason):
    if not cond:
        raise ValueError(reason)


def read(role,file):
    payload=Path(file).read_bytes()
    need(sha256(payload).hexdigest()==PINS["inputs"][role]["sha256"],role+" byte pin")
    return payload


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral stock division")
    return q


def ceil(a,b):
    return -((-a)//b)


def phi(a):
    need(69768%a==0,"owner index")
    out=a
    for p in (2,3,17,19):
        if a%p==0:
            out=out//p*(p-1)
    return out


def whole_pool(cyc,alpha,beta,partial):
    out=[]
    for d in range(3,69769):
        if 69768%d or d in (18,54):
            continue
        C=cyc(d)
        if gcd(C,26)!=1:
            continue
        sign=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if sign:
            w=phi(d)
            need(gcd(C,partial)==1 and all(gcd(C,old)==1 for _,old,_,_ in out)
                 and w%2==0,"portable whole owners")
            out.append((d,C,w,sign))
    exact(alpha,prod(C for i,C,w,s in out if s==1))
    exact(beta,partial*prod(C for i,C,w,s in out if s==-1))
    return out


def directed_L(slot,beta):
    alpha=Fraction(A0,beta)
    return 3*beta-13*J*alpha if slot=="F" else J*alpha-39*beta


def status(x,L0,L1):
    return -1 if x<L0 else 1 if x>L1 else 0


def beta_box(slot,L0,L1):
    def radical(L,sign,d):
        n=L*L+52*A
        x=isqrt(n)
        return (x+sign*L)//d,ceil(x+(x*x!=n)+sign*L,d)
    if slot=="F":
        return radical(L0,1,6)[1],radical(L1,1,6)[0]
    return radical(L1,-1,78)[1],radical(L0,-1,78)[0]


def half_products(atoms,cap):
    out=[(0,1,())]
    for i,C,w,_ in atoms:
        out += [(old+w,v*C,ids+(i,)) for old,v,ids in out if old+w<=cap]
    return out


def join_tables(atoms,target):
    k=len(atoms)//2
    left=half_products(atoms[:k],target)
    right=defaultdict(list)
    for degree,P,ids in half_products(atoms[k:],target):
        right[(degree,P%13)].append((P,ids))
    for bucket in right.values():
        bucket.sort()
    return left,right


def beta_gate(U,slot,d,t):
    out=[]
    for p in E3:
        need(S%p==0 and S%(p*p)!=0 and gcd(p,26*A)==1,"true E3 prime")
        c=(26*U-169*d*d-t*t)%p
        roots=[]
        for beta in range(1,p):
            alpha=A0*pow(beta,-1,p)%p
            a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
            if (169*a*a+b*b)%p==c:
                roots.append(beta)
        need(len(roots)==4,"fixed plus beta selector")
        out.append(roots)
    return out


def cube_class(beta,p):
    return pow(beta,(p-1)//3,p)


def cube_pass(beta,gate):
    return all(cube_class(beta,p) in {cube_class(a,p) for a in r} for p,r in zip(E3,gate))


def evaluate_pair(p,q,base_product,frozen_beta,lo,hi,target,left,right,gate):
    both=p*q
    core=exact(frozen_beta,both)
    expect=base_product*both%13
    product_lo,product_hi=ceil(lo,core),hi//core
    degree_gaussian=height=cubes=exact_rows=0
    hit_hashes=[]
    for w,x,I in left:
        group=right.get((target-w,expect*pow(x,-1,13)%13),())
        degree_gaussian+=len(group)
        a=bisect_left(group,(ceil(product_lo,x),()))
        b=bisect_right(group,(product_hi//x,(70000,)))
        for y,Q in group[a:b]:
            beta=core*x*y
            need(lo<=beta<=hi,"exact integer height join")
            height+=1
            cubes+=cube_pass(beta,gate)
            exact_rows+=all(beta%p0 in r for p0,r in zip(E3,gate))
            hit_hashes.append(hx(beta))
    return {"remove":[p,q],"degree_and_gaussian":degree_gaussian,
            "physical_L":height,"E3_cube":cubes,"E3_exact":exact_rows,
            "physical_beta_digests_sha256":sha256("".join(sorted(hit_hashes)).encode()).hexdigest()}


def literal_control(C,slot,beta0,owned,mask,want_inside,gate):
    U,N,d,t,e,k,L0,L1,p,q=C
    lookup={i:(v,w,s) for i,v,w,s in owned}
    beta=exact(beta0,p*q)
    for i in mask:
        v,_,s=lookup[i]
        beta=beta*v if s==1 else exact(beta,v)
    delta=sum(lookup[i][1]*lookup[i][2] for i in mask)
    need(delta==12 and gcd(beta,prod(P54))==exact(prod(P54),p)
         and gcd(beta,prod(P18))==exact(prod(P18),q),"genuine two proper assignments")
    alpha=exact(A0,beta)
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(a*b==A and d*t==S and e*k==N,"literal stocks and ek=N")
    need((3*L+2*T)%26==0 and (3*T-2*L)%26==0 and 0<T<V
         and M*M-L*L==52*A and V*V-T*T==52*S,"native signed axes and Gaussian direction")
    need((L0<=L<=L1)==want_inside,"actual compensation control height")
    raw=exact(169*(a*a+d*d)+b*b+t*t,26)
    R=exact(b*b+t*t-169*(a*a+d*d),26)
    H1,H2=a*t+b*d,a*t-b*d
    need(raw!=U and L*L+T*T==26*(raw-B) and R*R+H1*H1==raw*raw-G3*G3
         and R*R+H2*H2==raw*raw-B*B,"native energy with distinct receiver")
    return {"slot":slot,"remove":[p,q],"whole_moves":list(mask),"delta":delta,
            "beta_sha256":hx(beta),"inside_L_cut":want_inside,"t_cut_and_gaussian":True,
            "literal_ek_N":True,"own_heads":[raw%64,raw%3],
            "beta_E3":[beta%p0 for p0 in E3],"E3_cube":cube_pass(beta,gate),
            "E3_exact":all(beta%p0 in room for p0,room in zip(E3,gate))}


def audit(U,F,G,N,a0,b0,cuts,stock,phase,seed,partial):
    slot,idx,num,den=seed
    L0,L1,t0,t1=cuts
    K=prod(stock[i] for i in idx)
    z=exact(N,K)
    d,t,e,k=(G3*F*z,G*K,z,K) if slot=="F" else (G*K,G3*F*z,K,z)
    need(d*t==S and e*k==N and t0<=t<=t1 and t>13*d
         and (slot=="G" or K%96==1),"literal plus stock and t cut")
    exact(a0,num)
    alpha=exact(exact(b0,G3),den)*num
    beta=exact(A0,alpha)
    need(beta%partial==0 and (alpha%19,beta%19)==(0,0)
         and alpha%361!=0 and beta%361!=0,"both designated donors and frozen 19 copy")
    lo,hi=beta_box(slot,L0,L1)
    need(lo<=beta<=hi and Fraction(9,10)*beta<lo and hi<Fraction(11,10)*beta,
         "both physical beta endpoints")
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,T=b-13*a,t-13*d
    need(S%13!=0 and (3*L+2*T)%26==0 and (3*T-2*L)%26==0,
         "initial Gaussian orientation and nonzero b modulo 13")
    CYC=phase["cyclo"]
    atoms=[]
    for i in range(3,69769):
        if 69768%i or i in (18,54):
            continue
        C=CYC(i)
        if gcd(C,26)!=1:
            continue
        sign=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if sign:
            w=phi(i)
            need(w%2==0 and gcd(C,partial)==1
                 and all(gcd(C,v)==1 for _,v,_,_ in atoms),"portable whole owners")
            atoms.append((i,C,w,sign))
    chosen=prod(C for i,C,w,s in atoms if s==-1)
    frozen=exact(beta,chosen)
    exact(alpha,prod(C for i,C,w,s in atoms if s==1))
    need(frozen%partial==0 and len(atoms)==(27 if slot=="F" else 28),"literal movable chart")
    lower,upper=Fraction(1),Fraction(1)
    for i,C,w,sign in atoms:
        q=Fraction(C,3**w)**sign
        lower*=min(q,1)
        upper*=max(q,1)
    for p,q in product(P54,P18):
        theta=Fraction(3**12,p*q)
        need(Fraction(1,8)<theta*lower and theta*upper<6,"unconditional degree envelope")
    target=sum(w for i,C,w,s in atoms if s==-1)+12
    left,right=join_tables(atoms,target)
    gate=beta_gate(U,slot,d,t)
    report=[evaluate_pair(p,q,chosen,frozen,lo,hi,target,left,right,gate)
            for p,q in product(P54,P18)]
    need(tuple((g["degree_and_gaussian"],g["physical_L"],g["E3_cube"]) for g in report)
         ==EXPECTED[slot] and not any(g["E3_exact"] for g in report),"exact two-partial join")
    C=(U,N,d,t,e,k,L0,L1,19927,19)
    controls=[literal_control(C,slot,beta,atoms,mask,inside,gate)
              for inside,mask in ((True,PASS),(False,FAIL[slot]))]
    if slot=="F":
        need(controls[0]["own_heads"]==[27,2] and controls[0]["E3_cube"]
             and not controls[0]["E3_exact"],"true passing-cubic compensated adverse")
    return {"label":slot,"K_sha256":hx(K),"whole_owner_atoms":[[i,w,s] for i,C,w,s in atoms],
            "degree":12,"physical_beta_bounds":[hx(lo),hx(hi)],"pairs":report,
            "matched_countercontrols":controls}


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    U,_,_,_,_,_,_,a,b=phase["anchor"](axes[0],A,S,B,G3)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635,"fixed complete receiver")
    cyc=phase["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    need(gcd(A0,N)==1 and prod(stock)*G3==S and stock[34]==F and stock[36]==G,
         "literal frozen stocks")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    beta=26*(U-B)
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"],"original endpoints pinned")
    P,Q=cyc(54),cyc(18)
    need(P==prod(P54) and Q==prod(P18) and gcd(P,Q)==1
         and all(all(p%i for i in range(2,isqrt(p)+1)) for p in P54+P18),
         "complete exact designated partial factors")
    labels=[audit(U,F,G,N,a,b,(L0,L1,t0,t1),stock,phase,seed,P*Q) for seed in SEEDS]
    return {"head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
            "blocks":[[54,P,list(P54)],[18,Q,list(P18)]],"labels":labels}


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    read("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(read("stock",argv[5]).decode("ascii"))]
    out=replay(loads(read("axes",argv[1])),loads(read("bridge",argv[2])),
               argv[3],loads(read("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
