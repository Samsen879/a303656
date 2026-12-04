#!/usr/bin/env python3
"""Positive extrema convolution and native three-partial gap certificate."""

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
PARTIAL=((54,(19441,19927)),(18,(19,37)),(19,(1597,363889)))
MOD0=13*577
MOD=MOD0*97
SEEDS=(
    ("F",(2,3,4,8,11,13,15,16,17,21,24,26,28,29,30,33),668356,1199641),
    ("G",(0,2,3,5,9,11,13,14,15,16,17,18,24,25,28,29,30,33),8411170,1998097),
)
EXPECTED={
    "F":((18,1,3,1,0,0),(24,2,5,0,2,0),None,(24,2,6,1,1,0),
         (18,1,3,1,0,0),(24,0,0,0,0,0),None,(24,4,12,0,3,1)),
    "G":((18,2,6,2,0,0),(24,0,0,0,0,0),(18,1,3,1,0,0),(24,4,12,0,3,1),
         (18,3,9,2,1,0),(24,3,9,0,3,0),(18,0,0,0,0,0),(24,5,14,0,3,2)),
}


def need(cond,why):
    if not cond:
        raise ValueError(why)


def pin(role,file):
    data=Path(file).read_bytes()
    need(sha256(data).hexdigest()==PINS["inputs"][role]["sha256"],role+" byte pin")
    return data


def hx(n):
    return sha256(format(n,"x").encode("ascii")).hexdigest()


def exact(a,b):
    q,r=divmod(a,b)
    need(r==0,"inexact ordinary stock division")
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
        z=L*L+52*A
        x=isqrt(z)
        return (x+sign*L)//d,ceil(x+(x*x!=z)+sign*L,d)
    if slot=="F":
        return radical(L0,1,6)[1],radical(L1,1,6)[0]
    return radical(L1,-1,78)[1],radical(L0,-1,78)[0]


def merge(table,key,value):
    """Merge exact min, max, their masks, and multiplicity."""
    other=table.get(key)
    if other is None:
        table[key]=value
        return
    a,b,I,J0,n=value
    c,d,K,L,m=other
    if c<a:a,I=c,K
    if d>b:b,J0=d,L
    table[key]=a,b,I,J0,n+m


def convolve(left,right,mod):
    """Positive exact products on genuinely independent choices."""
    out={}
    for (d,r),(a,b,I,J0,n) in left.items():
        for (e,s),(c,h,K,L,m) in right.items():
            merge(out,(d+e,r*s%mod),(a*c,b*h,I|K,J0|L,n*m))
    return out


def donor_modes():
    """Third-group convolution. The additive coordinate is a literal mode tag."""
    tables=[]
    for i,(_,primes) in enumerate(PARTIAL):
        tab={}
        for bit,p in enumerate(primes):
            v=Fraction(1,p)
            tab[(bit<<i,pow(p,-1,MOD))]=(v,v,0,0,1)
        tables.append(tab)
    A1,A2,A3=tables
    left=convolve(convolve(A1,A2,MOD),A3,MOD)
    right=convolve(A1,convolve(A2,A3,MOD),MOD)
    need(left==right and len(left)==8,"literal three-donor convolution")
    out=[]
    for bits in product((0,1),repeat=3):
        removed=tuple(primes[b] for (_,primes),b in zip(PARTIAL,bits))
        D=prod(removed)
        key=(sum(b<<i for i,b in enumerate(bits)),pow(D,-1,MOD))
        expected=Fraction(1,D)
        need(left[key]==(expected,expected,0,0,1),"one actual mode per tag")
        out.append((removed,D,expected))
    return out


def whole_table(atoms):
    table={(0,1):(1,1,0,0,1)}
    for i,C,w in atoms:
        bit=1<<i
        single={(0,1):(1,1,0,0,1),(w,C%MOD):(C,C,bit,bit,1)}
        table=convolve(table,single,MOD)
    return table


def project(table,mod):
    out={}
    for (degree,res),row in table.items():
        merge(out,(degree,res%mod),row)
    return out


def join(left,right,mod,target,addresses,lo,hi):
    cells=mass=below=above=overlap=0
    inside=None
    below_max=None
    above_min=None
    for (degree,res),(a,b,I,J0,n) in left.items():
        inv=pow(res,-1,mod)
        for addr in addresses:
            other=right.get((target-degree,addr*inv%mod))
            if other is None:continue
            c,d,K,L,t=other
            cells+=1
            mass+=n*t
            low,high=a*c,b*d
            if high<lo:
                below+=1
                if below_max is None or high>below_max:
                    below_max=high
            elif low>hi:
                above+=1
                if above_min is None or low<above_min:
                    above_min=low
            else:
                overlap+=1
                if inside is None:
                    for value,mask in ((low,I|K),(a*d,I|L),(b*c,J0|K),(high,J0|L)):
                        if lo<=value<=hi:
                            inside=value,mask
                            break
    stats={"cells":cells,"represented_pairs":mass,"below":below,"above":above,"undecided":overlap}
    gap=None
    if below_max is not None and above_min is not None and overlap==0:
        need(below_max<lo<=hi<above_min,"exact interior product gap")
        gap=[hx(below_max),hx(lo),hx(hi),hx(above_min)]
    return stats,inside,gap


def gate(U,slot,d,t,p):
    c=(26*U-169*d*d-t*t)%p
    out=[]
    for beta in range(1,p):
        alpha=A0*pow(beta,-1,p)%p
        a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
        if (169*a*a+b*b)%p==c:
            out.append(beta)
    need(len(out)==4,"original exact E3 addresses")
    return out


def control(slot,witness,core,atoms,blocks,removed,U,d,t,e,k,N,cuts,b577,b97):
    value,mask=witness
    ids=[i for k0,(i,C,w,s) in enumerate(atoms) if mask>>k0&1]
    need(value==prod(C for i,C,w,s in atoms if i in ids),"exact extremizer stock")
    beta=core*value
    need(all(gcd(beta,P)==P//p for (index,P,_),p in zip(blocks,removed)),
         "three exact proper assignments")
    alpha=exact(A0,beta)
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
    L0,L1,t0,t1=cuts
    need(a*b==A and d*t==S and e*k==N and L0<=L<=L1 and t0<=t<=t1 and T>0
         and (3*L+2*T)%26==0 and (3*T-2*L)%26==0
         and M*M-L*L==52*A and V*V-T*T==52*S,"both cuts, signed axes and Gaussian inverse")
    raw=exact(169*(a*a+d*d)+b*b+t*t,26)
    in_height=B<raw<=isqrt(2*B*B+25)
    need(in_height==(slot=="G") and raw!=U and L*L+T*T==26*(raw-B)
         and beta%577 in b577 and beta%97 not in b97,
         "native physical 577 control with exact 97 rejection")
    R=exact(b*b+t*t-169*(a*a+d*d),26)
    plus,minus=a*t+b*d,a*t-b*d
    need(0<minus<plus and R*R+plus*plus==raw*raw-G3*G3
         and R*R+minus*minus==raw*raw-B*B,"both signed raw norms")
    x,y=(3*L+2*T)//26,(3*T-2*L)//26
    W=(x,y)
    WA=(x+3*a,y-2*a)
    WD=(x+2*d,y+3*d)
    WAD=(WA[0]+2*d,WA[1]+3*d)
    def gaussian_twice(P,Q):
        u,v=P
        r,s=Q
        return 2*(u*r-v*s),2*(u*s+v*r)
    Pm=gaussian_twice(W,WAD)
    Pp=gaussian_twice(WA,WD)
    need(sum(x*x for x in Pm)==raw*raw-B*B and sum(x*x for x in Pp)==raw*raw-G3*G3
         and tuple(p-m for p,m in zip(Pp,Pm))==(24*a*d,10*a*d),"literal signed Gaussian products")
    return {"removed":list(removed),"assigned_whole_to_beta":ids,"beta_sha256":hx(beta),
            "beta_mod_577_97":[beta%577,beta%97],"literal_ek_N_both_cuts_gaussian":True,
            "other_receiver_in_ordinary_height":in_height,"other_receiver_heads":[raw%64,raw%3]}


def audit(U,F,G,N,a0,b0,cuts,stock,cyc,blocks,modes,seed):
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
    donor=prod(P for i,P,_ in blocks)
    need(beta%donor==0 and alpha%19==0 and beta%19==0
         and alpha%361!=0 and beta%361!=0,"three donors and frozen alpha 19")
    lo,hi=beta_box(slot,L0,L1)
    need(lo<=beta<=hi and Fraction(9,10)*beta<lo and hi<Fraction(11,10)*beta,
         "exact physical beta bracket")
    a,b=(J*alpha,3*beta) if slot=="F" else (3*beta,J*alpha)
    L,T=b-13*a,t-13*d
    need(S%13!=0 and (3*L+2*T)%26==0 and (3*T-2*L)%26==0,"seed Gaussian orientation")
    atoms=[]
    for i in range(3,69769):
        if 69768%i or i in (54,18,19):
            continue
        C=cyc(i)
        if gcd(C,26)!=1:
            continue
        sign=-1 if beta%C==0 else 1 if alpha%C==0 else 0
        if sign:
            w=phi(i)
            need(w%2==0 and gcd(C,donor)==1
                 and all(gcd(C,x)==1 for _,x,_,_ in atoms),"disjoint actual odd whole stock")
            atoms.append((i,C,w,sign))
    need(len(atoms)=={"F":26,"G":27}[slot],"authenticated whole-owner list size")
    P0=prod(C for _,C,_,s in atoms if s==-1)
    frozen=exact(beta,P0)
    exact(frozen,donor)
    exact(alpha,prod(C for _,C,_,s in atoms if s==1))
    lower,upper=Fraction(1),Fraction(1)
    for i,C,w,sign in atoms:
        q=Fraction(C,3**w)**sign
        lower*=min(q,1)
        upper*=max(q,1)
    W0=sum(w for _,_,w,s in atoms if s==-1)
    choices=[(i,C,w) for i,(_,C,w,s) in enumerate(atoms)]
    cut=len(choices)//2
    left,right=whole_table(choices[:cut]),whole_table(choices[cut:])
    first_l,first_r=project(left,MOD0),project(right,MOD0)
    b577,b97=gate(U,slot,d,t,577),gate(U,slot,d,t,97)
    rows=[]
    physical=None
    native_gap=None
    for removed,D,f in modes:
        center,power=0,1
        while power*3<=D:
            center,power=center+1,power*3
        theta=power*f
        need(Fraction(1,8)<theta*lower and theta*upper<6,"exact degree envelope")
        degrees=[w for w in range(center-1,center+2)
                 if w%2==0 and Fraction(3)**w*f*lower<Fraction(11,10)
                 and Fraction(3)**w*f*upper>Fraction(9,10)]
        need(len(degrees)<=1,"nonunique surviving parity degree")
        if not degrees:
            rows.append({"removed":removed,"degree":None})
            continue
        degree=degrees[0]
        core=exact(frozen,D)
        low,high=ceil(lo,core),hi//core
        g=P0*D%13
        targets=[g+13*((a*pow(core,-1,577)-g)*pow(13,-1,577)%577) for a in b577]
        target=W0+degree
        first,witness,gap=join(first_l,first_r,MOD0,target,targets,low,high)
        refine=None
        if gap is not None and native_gap is None:
            native_gap={"removed":removed,"degree":degree,"gap_endpoint_sha256":gap}
        if first["undecided"]:
            finer=[r+MOD0*((a*pow(core,-1,97)-r)*pow(MOD0,-1,97)%97)
                   for r in targets for a in b97]
            refine,_,_=join(left,right,MOD,target,finer,low,high)
            need(refine["cells"]==0,"a joint 577 and 97 cell survived")
        if witness is not None and physical is None:
            physical=control(slot,witness,core,atoms,blocks,removed,U,d,t,e,k,N,cuts,b577,b97)
        rows.append({"removed":removed,"degree":degree,"stage_577":first,"stage_577_and_97":refine})
    observed=[]
    for row in rows:
        if row["degree"] is None:
            observed.append(None)
        else:
            r=row["stage_577"]
            observed.append((row["degree"],r["cells"],r["represented_pairs"],r["below"],
                             r["above"],r["undecided"]))
    need(tuple(observed)==EXPECTED[slot] and physical is not None,"actual triple-mode incidence")
    if slot=="F":
        need(native_gap is not None and native_gap["removed"]==(19441,37,363889),"native exact gap control")
    return {"label":slot,"K_sha256":hx(K),"whole_owner_indices":[[i,w,s] for i,C,w,s in atoms],
            "beta_box_sha256":[hx(lo),hx(hi)],"exact_beta_577":b577,"exact_beta_97":b97,
            "modes":rows,"stock_and_cuts_577_control":physical,"separated_native_gap":native_gap}


def replay(axes,bridge,phase_path,upstream,stock):
    phase=run_path(str(phase_path))
    U,_,_,_,_,_,_,a,b=phase["anchor"](axes[0],A,S,B,G3)
    need(hx(U)==upstream["U_h"] and U%2**32==1694572635,"complete fixed receiver")
    need(U%64==27 and U%3==2 and B<U<=isqrt(2*B*B+25),"original heads and ordinary height")
    exponents=(20748,45220,13260,184756,15708,20020,12540)
    markers=(73,1181,29,5501,53,956353,5301533)
    need(all((U*U-pow(3,E,p*p))%(p*p)!=0
             and ((U*U-pow(3,E,p))%p==0)==((i&j).bit_count()%2==1)
             for i,E in enumerate(exponents,1) for j,p in enumerate(markers,1)),
         "all 49 exact fixed-receiver valuations")
    need(all((U*U-pow(3,E,p))%p for E in exponents for p in (7,11,19,23,31,101399)),
         "all 42 fixed-receiver inert gates")
    cyc=phase["cyclo"]
    F,G=cyc(15504),exact(cyc(139536),5302369)
    N=exact(S,G3*F*G)
    need(gcd(A0,N)==1 and prod(stock)*G3==S and stock[34]==F and stock[36]==G
         and all(S%p==0 and gcd(p,26*A)==1 for p in (97,577)),"literal stocks and E3 fields")
    L0,L1=(int(x,16) for x in bridge["bridge"])
    beta=26*(U-B)
    t0=phase["bound_t"](beta-L0*L0,S)[1]
    t1=phase["bound_t"](beta-L1*L1,S)[0]
    cuts={"L":list(map(hx,(L0,L1))),"t":list(map(hx,(t0,t1)))}
    need(cuts==upstream["original_cuts"],"both original endpoints pinned")
    blocks=[(i,cyc(i),ps) for i,ps in PARTIAL]
    need(all(P==prod(ps) and all(all(q%d for d in range(2,isqrt(q)+1)) for q in ps)
             for i,P,ps in blocks)
         and all(gcd(P,Q)==1 for k,(_,P,_) in enumerate(blocks) for _,Q,_ in blocks[:k]),
         "true three partial donors")
    modes=donor_modes()
    labels=[audit(U,F,G,N,a,b,(L0,L1,t0,t1),stock,cyc,blocks,modes,s) for s in SEEDS]
    return {"head":PINS["published_upstream_head"],"U_sha256":hx(U),"original_cuts":cuts,
            "blocks":blocks,"positive_rational_donor_modes":len(modes),"labels":labels}


if __name__=="__main__":
    if len(argv)!=6:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt")
    pin("phase",argv[3])
    stock=[int(x,16)**e for x,e in literal_eval(pin("stock",argv[5]).decode("ascii"))]
    out=replay(loads(pin("axes",argv[1])),loads(pin("bridge",argv[2])),
               argv[3],loads(pin("upstream_receipt",argv[4])),stock)
    print(dumps(out,sort_keys=True,separators=(",",":")))
