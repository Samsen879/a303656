#!/usr/bin/env python3
"""Independent opposite-slot replay and original phase controls."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receiver",type=Path,
                   default=HERE.parent/"D13_j9_951473_two_gates"/"replay.py")
    a=p.parse_args()
    r=a.inputs
    geom=run_path(str(HERE/"replay.py"))
    aud=geom["module"](r/"scope-replay.py",geom["SCOPE_SHA"])
    proj,F,B,EL,EU,floors,last30,last31,lanes=aud["authenticate"](r)
    recv=geom["module"](a.receiver,
        "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    g,H,N,A,sigma,tags=recv["receiver"](r,aud)
    ar=geom["module"](r/"singleton-replay.py",geom["N_SHA"])
    need(N==ar["original_N"]() and tags==[1694572635,337744603] and N%F==0,"wrong original receiver")
    stocks={int(i):int(h,16) for i,h in loads((r/"stocks.json").read_bytes())}
    receipt=loads((HERE/"corner.json").read_bytes())
    transfer=loads((HERE/"receipt.json").read_bytes())
    target=next(w for w in proj["windows"] if (w["s"],w["phase"])==(1,17))
    L,U=target["physical"]
    states={s[0]:s for s in target["states"]}
    grids={(r["state"],r["block"]):r for r in receipt["grids"]}
    need(set(grids)=={(z,i) for z in states for i in (30,33)} and receipt["key"]==[1,17],
         "wrong original signed grid set")
    D0=proj["period"]
    Q=3**17
    c=sigma*pow(13*H,-2,Q)%Q
    rho=1
    step=3
    while step<Q:
        need((c-rho*rho)%step==0,"invalid independent Hensel prefix")
        rho+=step*((c-rho*rho)//step*pow(2*rho,-1,3)%3)
        step*=3
    need(rho==proj["root"]["1"]%Q and -rho%Q==proj["root"]["17"]%Q,
         "archived root differs from original receiver")
    for j in range(1,9):
        record=transfer["phases"][j-1]
        ids={tuple(w["key"]) for w in record["windows"] if w["refined"]==0 and w["projected"]}
        need(len(ids)==14 and record["open"]==55 and record["empty"]==5,"wrong indirect phase scope")
    control=transfer["open_control"]
    need(control["key"]==[55777,1] and control["phase"]==8 and
         control["e"]==55777*F*control["u"] and EL<=control["e"]<=EU and
         control["e"]%32==1 and (sigma-(13*H*control["e"])**2)%Q==3**16 and
         N%control["e"]==control["N_mod_e"]!=0,"wrong open signed projection control")
    for record in receipt["phases"]:
        j=record["j"]
        q=3**(2*j+1)
        D=D0*q
        u3=-rho*(1+3**(2*j))*pow(F,-1,q)%q
        recovered=[]
        for (z,i),claimed in grids.items():
            base=states[z][1]
            phase=base+D0*((u3-base)*pow(D0,-1,q)%q)
            lo=geom["first"](L,phase,D)
            hi=geom["last"](U,phase,D)
            need((hi-lo)//D+1==states[z][-1][j-1],"changed signed height or phase")
            a,pm=geom["slot"](i,1,{17:z%17})
            b,qm=56849,93024
            pcap=geom["covered_ceiling"](i,a,pm,last30,last31,lanes)
            need(pcap==claimed["p_cover_last"] and last31==claimed["q_cover_last"],
                 "unlicensed factor prefix")
            pmin=geom["first"](max(B,pcap+1),a,pm)
            qmin=geom["first"](max(B,last31+1),b,qm)
            need(qmin*qmin>hi and pmin==claimed["pmin"] and qmin==claimed["qmin"],
                 "smaller block-31 branch remains")
            pmax=hi//qmin
            d=gcd(qm,D)
            period=D//d
            inv=pow(qm//d,-1,period)
            for x in range(pmin,pmax+1,pm):
                if gcd(x,D)!=1:
                    continue
                base_q=phase*pow(x,-1,D)%D
                if (base_q-b)%d:
                    continue
                t=(base_q-b)//d*inv%period
                lower=max(qmin,x,geom["ceil"](lo,x))
                upper=hi//x
                tlo=geom["ceil"](lower-b,qm)
                thi=(upper-b)//qm
                for v in range(geom["first"](tlo,t,period),thi+1,period):
                    y=b+qm*v
                    u=x*y
                    need(lo<=u<=hi and u%D==phase%D and
                         (sigma-(13*H*F*u)**2)%q==3**(2*j) and F*u%32==17,
                         "invalid independent signed pair")
                    need(gcd(x,stocks[i])==gcd(y,stocks[31])==1,"independent stock product nonunit")
                    recovered.append((z,i,x,y))
        sealed=[(v["state"],v["edge"][0],v["p"],v["q"]) for v in record["candidates"]]
        need(sorted(recovered)==sorted(sealed) and not record["original_divisors"] and
             all(g==1 for g in record["product_gcd"].values()) and record["excluded"] and
             record["original_signed_addresses"]==target["counts"][j-1],
             "different independent opposite-slot terminal pairs")
        print(f"j={j}: {len(recovered)} exact pairs match, no original factor pairs")
    e7=F*receipt["phases"][0]["candidates"][0]["u"]
    v=(sigma-(13*H*e7)**2)%Q
    need(v%3**15==3**14 and v!=3**16,"cross-phase negative control collapsed")
    print("actual j=7 projected pair fails the j=8 phase")

if __name__=="__main__":
    main()
