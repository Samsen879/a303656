#!/usr/bin/env python3
"""Residue-keyed exact extrema before a D13 two-partial height join."""

from ast import literal_eval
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
P19=(1597,363889)
ELL=577
MOD=13*ELL
SEEDS=(
    ("F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),668356,1199641),
    ("G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),8411170,1998097),
)
EXPECTED={
    "F":((0,0,0,0,0),(0,0,0,0,0),(0,0,0,0,0),(12,1414,3,6,17)),
    "G":((12,1368,2,1,3),(12,656,7,0,0),(8,327,4,1,3),(11,1279,3,4,12)),
}


def need(cond,reason):
    if not cond:
        raise ValueError(reason)


def read(role,file):
    data=Path(file).read_bytes()
    need(sha256(data).hexdigest()==PINS["inputs"][role]["sha256"],role+" byte pin")
    return data


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"nonintegral owner division")
    return q


def ceil(a,b):
    return -((-a)//b)


def phi(a):
    need(69768%a==0,"owner index")
    f=a
    for p in (2,3,17,19):
        if a%p==0:
            f=f//p*(p-1)
    return f


def beta_box(slot,L0,L1):
    def radical(L,sign,d):
        n=L*L+52*A
        x=isqrt(n)
        return (x+sign*L)//d,ceil(x+(x*x!=n)+sign*L,d)
    if slot=="F":
        return radical(L0,1,6)[1],radical(L1,1,6)[0]
    return radical(L1,-1,78)[1],radical(L0,-1,78)[0]


def merge(table,key,value):
    """An exact minimum, maximum, extremizer masks and multiplicity."""
    other=table.get(key)
    if other is None:
        table[key]=value
        return
    a,b,I,J0,n=value
    c,d,K,L,N=other
    if c<a:a,I=c,K
    if d>b:b,J0=d,L
    table[key]=a,b,I,J0,n+N


def extrema(atoms,mod):
    table={(0,1):(1,1,0,0,1)}
    for i,C,w in atoms:
        nxt=table.copy()
        for (degree,res),(a,b,I,J0,n) in table.items():
            key=degree+w,res*C%mod
            bit=1<<i
            merge(nxt,key,(a*C,b*C,I|bit,J0|bit,n))
        table=nxt
    return table


def project(table,mod):
    out={}
    for (degree,res),row in table.items():
        merge(out,(degree,res%mod),row)
    return out


def join(left,right,mod,target,addresses,lo,hi):
    pairs=mass=below=above=overlap=0
    inside=None
    outside=None
    for (degree,res),(a,b,I,J0,n) in left.items():
        inv=pow(res,-1,mod)
        for target_res in addresses:
            other=right.get((target-degree,target_res*inv%mod))
            if other is None:continue
            c,d,K,L,t=other
            pairs+=1
            mass+=n*t
            if b*d<lo:
                below+=1
                endpoint=b*d,J0|L
                if outside is None or endpoint[0]>outside[0]:
                    outside=endpoint
            elif a*c>hi:
                above+=1
                endpoint=a*c,I|K
                if outside is None:
                    outside=endpoint
            else:
                overlap+=1
                if inside is None:
                    for v,w,mask in ((a,c,I|K),(a,d,I|L),(b,c,J0|K),(b,d,J0|L)):
                        if lo<=v*w<=hi:
                            inside=v*w,mask
                            break
    return {"cells":pairs,"represented_pairs":mass,"below":below,"above":above,
            "undecided":overlap},inside,outside


def gate(U,slot,d,t,p):
    c=(26*U-169*d*d-t*t)%p
    out=[]
    for beta in range(1,p):
        alpha=A0*pow(beta,-1,p)%p
        a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
        if (169*a*a+b*b)%p==c:
            out.append(beta)
    need(len(out)==4,"actual exact E3 address set")
    return out


def check_control(slot,mask,beta,core,atoms,P,Q,p,q,U,d,t,e,k,N,cuts,
                  K,addresses,expected_height):
    L0,L1,t0,t1=cuts
    ids=[i for k0,(i,C,w,s) in enumerate(atoms) if mask>>k0&1]
    whole=prod(C for i,C,w,s in atoms if i in ids)
    need(beta==core*whole and gcd(beta,P)==P//p and gcd(beta,Q)==Q//q,
         "literal final beta and both genuine proper factors")
    alpha=exact(A0,beta)
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,Mn,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    need(a*b==A and d*t==S and e*k==N and t0<=t<=t1 and 0<T<V
         and (3*L+2*T)%26==0 and (3*T-2*L)%26==0
         and Mn*Mn-L*L==52*A and V*V-T*T==52*S,"literal owners, plus cut and Gaussian direction")
    need((L0<=L<=L1)==expected_height,"physical control status")
    raw=exact(169*(a*a+d*d)+b*b+t*t,26)
    need(raw!=U and L*L+T*T==26*(raw-B),"distinct raw receiver")
    return {"inside_L_cut":expected_height,"K_sha256":hx(K),"beta_sha256":hx(beta),
            "removed":[p,q],"assigned_whole_to_beta":ids,"beta_mod577":beta%ELL,
            "E3_577_address":beta%ELL in addresses,
            "ordinary_ek_N_and_gaussian":True,"own_heads":[raw%64,raw%3]}


def audit(U,F,G,N,a0,b0,cuts,stock,cyc,P,Q,seed):
    slot,idx,num,den=seed
    L0,L1,t0,t1=cuts
    K=prod(stock[i] for i in idx)
    z=exact(N,K)
    d,t,e,k=(G3*F*z,G*K,z,K) if slot=="F" else (G*K,G3*F*z,K,z)
    need(d*t==S and e*k==N and t0<=t<=t1 and t>13*d and
         (slot=="G" or K%96==1),"literal plus owner and physical t")
    exact(a0,num)
    alpha=exact(exact(b0,G3),den)*num
    beta=exact(A0,alpha)
    lo,hi=beta_box(slot,L0,L1)
    need(beta%(P*Q)==0 and lo<=beta<=hi and Fraction(9,10)*beta<lo
         and hi<Fraction(11,10)*beta,"both complete literal donors and beta cuts")
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,T=b-13*a,t-13*d
    need(S%13!=0 and (3*L+2*T)%26==0 and (3*T-2*L)%26==0,"seed Gaussian direction")
    pool=[]
    for i in range(3,69769):
        if 69768%i or i in (19,54):
            continue
        C=cyc(i)
        if gcd(C,26)!=1:
            continue
        sign=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if sign:
            w=phi(i)
            need(w%2==0 and gcd(C,P*Q)==1
                 and all(gcd(C,v)==1 for _,v,_,_ in pool),"literal disjoint whole stock")
            pool.append((i,C,w,sign))
    P0=prod(C for _,C,_,s in pool if s==-1)
    frozen=exact(beta,P0)
    exact(frozen,P*Q)
    exact(alpha,prod(C for _,C,_,s in pool if s==1))
    low,high=Fraction(1),Fraction(1)
    for _,C,w,s in pool:
        f=Fraction(C,3**w)**s
        low*=min(f,1)
        high*=max(f,1)
    W0=sum(w for _,_,w,s in pool if s==-1)
    split=len(pool)//2
    inputs=[(i,C,w) for i,(d0,C,w,s) in enumerate(pool)]
    left,right=extrema(inputs[:split],MOD),extrema(inputs[split:],MOD)
    weak_left,weak_right=project(left,13),project(right,13)
    addresses=gate(U,slot,d,t,ELL)
    need(addresses==([194,223,354,383] if slot=="F" else [31,63,514,546]),
         "literal original 577 addresses")
    cases=[]
    witness_in=witness_out=None
    for p,q in product(P54,P19):
        center=16 if q==1597 else 21
        theta=Fraction(3**center,p*q)
        need(Fraction(1,2)<theta*low and theta*high<6,"degree envelope")
        delta=16 if q==1597 else 20
        weight=W0+delta
        core=exact(frozen,p*q)
        Lp,Hp=ceil(lo,core),hi//core
        gaussian=P0*p*q%13
        weak,inside,_=join(weak_left,weak_right,13,weight,[gaussian],Lp,Hp)
        # Keep exactly the four CRT addresses at 577, not their cube images.
        targets=[gaussian+13*((a*pow(core,-1,ELL)-gaussian)*pow(13,-1,ELL)%ELL)
                 for a in addresses]
        strong,_,outside=join(left,right,MOD,weight,targets,Lp,Hp)
        need(strong["undecided"]==0,"an exact-address cell still meets real height")
        if witness_in is None and inside is not None:
            v,mask=inside
            witness_in=check_control(slot,mask,core*v,core,pool,P,Q,p,q,U,d,t,e,k,N,cuts,K,addresses,True)
            need(not witness_in["E3_577_address"],"height control also meets fixed address")
        if witness_out is None and outside is not None:
            v,mask=outside
            witness_out=check_control(slot,mask,core*v,core,pool,P,Q,p,q,U,d,t,e,k,N,cuts,K,addresses,False)
            need(witness_out["E3_577_address"],"address control did not meet fixed residue")
        cases.append({"removed":[p,q],"degree":delta,"Gaussian_projection":weak,
                      "exact_577_projection":strong})
    stats=tuple((c["Gaussian_projection"]["cells"],c["Gaussian_projection"]["represented_pairs"],
                 c["Gaussian_projection"]["undecided"],c["exact_577_projection"]["cells"],
                 c["exact_577_projection"]["represented_pairs"]) for c in cases)
    need(stats==EXPECTED[slot] and witness_in is not None and witness_out is not None,
         "exact chart counts or nonempty qualitative controls")
    return {"label":slot,"K_sha256":hx(K),"whole_owner_indices":[[i,w,s] for i,C,w,s in pool],
            "beta_box_sha256":[hx(lo),hx(hi)],"left_states":len(left),"right_states":len(right),
            "exact_beta_577":addresses,"cases":cases,
            "height_only_control":witness_in,"address_only_control":witness_out}


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    U,_,_,_,_,_,_,a,b=phase["anchor"](axes[0],A,S,B,G3)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635,"complete fixed receiver")
    cyc=phase["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    need(gcd(A0,N)==1 and prod(stock)*G3==S and stock[34]==F and stock[36]==G
         and S%ELL==0 and gcd(ELL,26*A)==1,"literal frozen stocks")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    beta=26*(U-B)
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"],"original endpoints")
    P,Q=cyc(54),cyc(19)
    need(P==prod(P54) and Q==prod(P19) and gcd(P,Q)==1
         and all(all(p%i for i in range(2,isqrt(p)+1)) for p in P54+P19),
         "exact two named native partial blocks")
    labels=[audit(U,F,G,N,a,b,(L0,L1,t0,t1),stock,cyc,P,Q,s) for s in SEEDS]
    return {"head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
            "blocks":[[54,P,list(P54)],[19,Q,list(P19)]],"labels":labels}


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    read("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(read("stock",argv[5]).decode("ascii"))]
    out=replay(loads(read("axes",argv[1])),loads(read("bridge",argv[2])),
               argv[3],loads(read("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
