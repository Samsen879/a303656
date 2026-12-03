#!/usr/bin/env python3
"""Close the authentic j=7,8 (1,17) product corners by cofactor CRT."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
KEY=(1,17)
PHASES=(7,8)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--receiver",type=Path,
                        default=HERE.parent/"D13_j9_951473_two_gates"/"replay.py")
    args=parser.parse_args()
    r=args.inputs
    geom=run_path(str(HERE/"replay.py"))
    canonical=geom["canonical"]
    need=geom["need"]
    mod=geom["module"]
    bounds=mod(r/"scope-replay.py",geom["SCOPE_SHA"])
    proj,F,B,EL,EU,floors,end30,end31,lanes=bounds["authenticate"](r)
    recv=mod(args.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    g,H,N,A,sigma,tags=recv["receiver"](r,bounds)
    ar=mod(r/"singleton-replay.py",geom["N_SHA"])
    need(tags==[1694572635,337744603] and N==ar["original_N"]() and
         N%F==0 and F*B**3>EU,"wrong native receiver or multiplicity bound")
    stock={i:int(h,16) for i,h in loads((r/"stocks.json").read_bytes())}
    remaining=prod(stock.values())
    need((N//F)%remaining==0 and gcd(F,remaining)==1,"wrong exact residual inventory")
    w=next(row for row in proj["windows"] if (row["s"],row["phase"])==KEY)
    L,U=w["physical"]
    need((L,U)==(geom["ceil"](EL,F),EU//F),"bad physical endpoints")
    roots={int(k):v for k,v in proj["root"].items()}
    p0=proj["period"]
    need(p0==10336,"wrong signed band base")
    u32=17*pow(F,-1,32)%32
    grids={}
    parent_columns=0
    for z,a0,C,shallow,deep,alpha,gamma,counts in w["states"]:
        need(a0%323==z and a0%32==u32 and C==(U-a0)//p0 and z%19==1 and
             {tuple(edge) for edge,_ in deep[1]}=={(30,31),(31,33)},
             "original deep allocation changed")
        need(all(counts[j-1]>0 for j in PHASES),"empty signed focus band")
        for i in (30,33):
            pm=geom["slot"](i,1,{17:z%17})
            qm=geom["slot"](31,5,{})
            need(pm is not None and qm==(56849,93024),"wrong true prime slot congruences")
            a,m=pm
            b,n=qm
            pcap=geom["covered_ceiling"](i,a,m,end30,end31,lanes)
            qcap=geom["covered_ceiling"](31,b,n,end30,end31,lanes)
            need(pcap>0 and qcap==end31,"missing product-certified floor")
            pmin=geom["first"](max(B,pcap+1),a,m)
            qmin=geom["first"](max(B,qcap+1),b,n)
            qmax=geom["last"](U//pmin,b,n)
            count=max(0,(qmax-qmin)//n+1)
            need(count>0 and qmin>isqrt(U),"wrong restricted cofactor range")
            parent_columns+=count
            grids[z,i]=dict(state=z,block=i,p_residue=a,p_order=m,pmin=pmin,
                             q_residue=b,q_order=n,qmin=qmin,qmax=qmax,columns=count,
                             p_cover_last=pcap,q_cover_last=qcap)
    need(len(grids)==16 and parent_columns<120000,"unexpected bounded quotient column count")
    records=[]
    for j in PHASES:
        qphase=3**(2*j+1)
        D=p0*qphase
        u3=roots[17]*(1+3**(2*j))*pow(F,-1,qphase)%qphase
        need(u3%9==5 and u32==17 and g%qphase==0 and
             (sigma-(13*H*F*u3)**2)%qphase==3**(2*j),"wrong actual lower-square phase")
        candidates=[]
        roles_killed=[]
        projected=0
        for z,a0,C,shallow,deep,alpha,gamma,counts in w["states"]:
            target=a0+p0*((u3-a0)*pow(p0,-1,qphase)%qphase)
            need((alpha+gamma*3**(2*j)-target//p0)%qphase==0,"wrong archived phase column")
            low=geom["first"](min(max(L,h) for e,m,h in bounds["compatible_rules"](floors)
                if e in ((30,31),(31,33)) and target%m==1),target,D)
            high=geom["last"](U,target,D)
            need((high-low)//D+1==counts[j-1],"wrong archived band count")
            projected+=counts[j-1]
            for i in (30,33):
                # If a 31 prime were the smaller one, its certified new floor
                # already exceeds sqrt(U). No larger slot can cure that.
                gg=grids[z,i]
                need(gg["qmin"]**2>high,"a block-31 smaller orientation survives")
                roles_killed.append([z,31,i])
                pm,pstep=gg["pmin"],gg["p_order"]
                pr=gg["p_residue"]
                qn=gg["q_order"]
                nmax=geom["last"](high//pm,gg["q_residue"],qn)
                for q in range(gg["qmin"],nmax+1,qn):
                    if gcd(q,D)>1:
                        continue
                    rphase=target*pow(q,-1,D)%D
                    joined=geom["intersect"](pr,pstep,rphase,D)
                    if joined is None:
                        continue
                    a,m=joined
                    pl=geom["first"](max(pm,geom["ceil"](low,q)),a,m)
                    pu=min(q,high//q)
                    if pl>pu:
                        continue
                    need(pl+m>pu,"more than one product point per cofactor column")
                    p=pl
                    u=p*q
                    need(low<=u<=high and u%D==target%D and EL<=F*u<=EU and
                         p%pstep==pr and q%qn==gg["q_residue"],"invalid exact projected pair")
                    gp,gq=gcd(p,stock[i]),gcd(q,stock[31])
                    hit=(stock[i]%p==0 and stock[31]%q==0)
                    item=dict(state=z,edge=[i,31],p=p,q=q,u=u,gcd_p=gp,gcd_q=gq,
                              actual_factor_division=hit)
                    if hit:
                        e=F*u
                        k,rem=divmod(N,e)
                        need(rem==0,"actual native factors gave a nonintegral quotient")
                        T=g*k-13*H*e
                        rr=(sigma-T*T,sigma+52*A-T*T)
                        item["exact_squares"]=[v>=0 and isqrt(v)**2==v for v in rr]
                    candidates.append(item)
        need(projected==w["counts"][j-1] and len(roles_killed)==16,"incomplete original phase")
        pproducts={i:prod(row["p"] for row in candidates if row["edge"][0]==i)%stock[i] for i in (30,33)}
        qproduct=prod(row["q"] for row in candidates)%stock[31]
        result=dict(j=j,original_signed_addresses=projected,columns_cap=parent_columns,
             candidates=candidates,original_divisors=sum(row["actual_factor_division"] for row in candidates),
             excluded=all(not row["actual_factor_division"] or not all(row["exact_squares"]) for row in candidates),
             product_gcd={**{i:gcd(v,stock[i]) for i,v in pproducts.items()},31:gcd(qproduct,stock[31])})
        records.append(result)
    print(canonical(dict(key=KEY,receiver=1694572635,original_height=[EL,EU],denominator=F,
                         grids=list(grids.values()),phases=records)).decode(),end="")


if __name__=="__main__":
    main()
