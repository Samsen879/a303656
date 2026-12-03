#!/usr/bin/env python3
"""Pinned D13 low-s qp3 j=1..8 factor-cover transfer; no address enumeration."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
SCOPE_SHA="811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7"
N_SHA="4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
ORDERS={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
P0=10336


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def module(path,pin):
    need(digest(path.read_bytes())==pin,f"wrong immutable input: {path}")
    return run_path(str(path))


def ceil(a,b):
    return -(-a//b)


def first(lo,a,m):
    return lo+(a-lo)%m


def last(hi,a,m):
    return hi-(hi-a)%m


def intersect(a,m,b,n):
    d=gcd(m,n)
    if (b-a)%d:
        return None
    nn=n//d
    z=a+m*(((b-a)//d)*pow(m//d,-1,nn)%nn)
    return z%(m*nn),m*nn


def cls32(x9):
    return 1 if x9%3==1 else 17


def slot(block,x9,required):
    a,m=1,ORDERS[block]
    for t,v in [(9,x9),(32,cls32(x9)),*required.items()]:
        got=intersect(a,m,v,t)
        if got is None:
            return None
        a,m=got
    return a,m


def covered_ceiling(block,a,m,end30,end31,lanes):
    if block==30 and m%5472==0 and a%5472==1:
        return end30
    if block==31 and m%93024==0 and a%93024==56849:
        return end31
    if block==33 and m%279072==0:
        lane=lanes.get(a%17)
        if lane and a%279072==lane["residue"]:
            return lane["last"]
    return 0


def pair_status(edge,u9,u32,r,B,lower,upper,end30,end31,lanes):
    if len(edge)==1:
        return covered_ceiling(edge[0],r[0],r[1],end30,end31,lanes)>=upper, "singleton"
    i,k=edge
    dry=[]
    for x in (1,2,4,5,7,8) if i==31 else (1,):
        y=u9*pow(x,-1,9)%9
        if (k!=31 and y!=1) or cls32(x)*cls32(y)%32!=u32:
            continue
        required=[{},{}]
        valid=True
        for p in (17,19):
            one,two=ORDERS[i]%p==0,ORDERS[k]%p==0
            if one and two and r[0]%p!=1:
                valid=False
                break
            if one!=two:
                required[int(one)][p]=r[0]%p
        if not valid:
            continue
        x0=slot(i,x,required[0])
        y0=slot(k,y,required[1])
        if x0 is None or y0 is None:
            continue
        a,m=x0
        b,n=y0
        pmin=first(max(B,covered_ceiling(i,a,m,end30,end31,lanes)+1),a,m)
        qmin=first(max(B,covered_ceiling(k,b,n,end30,end31,lanes)+1,pmin),b,n)
        if pmin*qmin>upper:
            dry.append((x,y,"minimum_product",pmin,qmin))
            continue
        pmax=last(min(isqrt(upper),upper//qmin),a,m)
        qmax=last(upper//pmin,b,n)
        if pmax<pmin or qmax<qmin or pmax*qmax<lower:
            dry.append((x,y,"clipped_product",pmax,qmax))
            continue
        return False,None
    return True,dry


def replay(root,source):
    aud=module(source,SCOPE_SHA)
    proj,F,B,EL,EU,floor,end30,end31,lanes=aud["authenticate"](root)
    ar=module(root/"singleton-replay.py",N_SHA)
    N=ar["original_N"]()
    roots={int(k):v for k,v in proj["root"].items()}
    rule=aud["compatible_rules"](floor)
    stock={i:int(h,16) for i,h in loads((root/"stocks.json").read_bytes())}
    M=prod(stock.values())
    need(N%M==0 and len(proj["windows"])==74 and proj["period"]==P0
         and aud["ORDERS"]==ORDERS and F*B**3>EU,"wrong original authenticated stock scope")
    records=[]
    first_strength=None
    first_label_change=None
    open_control=None
    for j in range(1,9):
        q=3**(2*j+1)
        D=P0*q
        need(all(D%m==0 for _,m,_ in rule),"rule not constant along phase band")
        phase_rows=[]
        for w in proj["windows"]:
            s,phi=w["s"],w["phase"]
            E=F*s
            L,U=ceil(EL,E),EU//E
            need(N%E==0 and gcd(E,M)==1 and [L,U]==w["physical"] and L>1,
                 "wrong original denominator or height endpoints")
            u3=roots[phi]*(1+3**(2*j))*pow(E,-1,q)%q
            u9=u3%9
            u32=phi*pow(E,-1,32)%32
            totals=Counter(projected=0,transfer=0,refined=0)
            uncovered=[]
            for z,a0,C,shallow,deep,alpha,gamma,counts in w["states"]:
                need(a0%32==u32 and a0%323==z and C==(U-a0)//P0,"wrong archived signed band")
                residue=a0+P0*((u3-a0)*pow(P0,-1,q)%q)
                need((alpha+gamma*3**(2*j)-residue//P0)%q==0,"wrong literal phase root")
                lim=last(U,residue,D)
                label=[]
                forward=[]
                simple=[]
                refined=[]
                for edge,m,h in rule:
                    lower=max(L,h)
                    cut=ceil(lower-a0,P0)
                    if residue%m!=1 or cut>C:
                        continue
                    label.append([list(edge),cut])
                    start=first(lower,residue,D)
                    if start>lim:
                        continue
                    n=(lim-start)//D+1
                    forward.append(n)
                    checks=aud["oriented_hits"](edge,U,u9,u32,z%17,floor,end30,end31,lanes)
                    for orient,hits in checks.items():
                        if hits:
                            continue
                        simple.append(n)
                        vanishes,why=pair_status(orient,u9,u32,(residue,D),B,start,lim,end30,end31,lanes)
                        if not vanishes:
                            refined.append(n)
                            uncovered.append([z,list(orient)])
                            if j==8 and (s,phi)==(55777,1) and open_control is None:
                                open_control=dict(phase=j,key=[s,phi],state=z,edge=list(orient),
                                                  u=start,e=E*start,N_mod_e=N%(E*start))
                        elif first_strength is None:
                            first_strength=dict(phase=j,key=[s,phi],state=z,edge=list(orient),
                                                window=[start,lim],why=why)
                arch=shallow if j==1 else deep
                need(label==(arch[1] if arch else []),"wrong original allocation floor or labels")
                if j==1 and deep and shallow and deep[1]!=shallow[1] and first_label_change is None:
                    first_label_change=dict(key=[s,phi],state=z,j1=shallow[1],j2=deep[1])
                old=max(forward,default=0)
                need(old==counts[j-1],"wrong exact projected count")
                totals.update(projected=old,transfer=max(simple,default=0),refined=max(refined,default=0))
            need(totals["projected"]==w["counts"][j-1] and
                 0<=totals["refined"]<=totals["transfer"]<=totals["projected"],"wrong phase total")
            phase_rows.append(dict(key=[s,phi],**totals,
                                   open_orientation_count=len(uncovered),
                                   open_orientation_sha256=digest(canonical(uncovered))))
        need(len(phase_rows)==74 and sum(x["projected"] for x in phase_rows)==proj["by_phase"][j-1],
             "wrong published whole phase total")
        records.append(dict(j=j,
            empty=sum(z["projected"]==0 for z in phase_rows),
            covered=sum(z["projected"]>0 and z["refined"]==0 for z in phase_rows),
            transfer_covered=sum(z["projected"]>0 and z["transfer"]==0 for z in phase_rows),
            open=sum(z["refined"]>0 for z in phase_rows),
            projected=sum(z["projected"] for z in phase_rows),
            after_transfer=sum(z["transfer"] for z in phase_rows),
            after_refinement=sum(z["refined"] for z in phase_rows),windows=phase_rows))
    return dict(scope="fixed-U 1694572635; positive R, negative L, high t; original low-s q*p3",
                source_floor=B,original_height=[EL,EU],original_denominator=F,
                enumeration="no individual signed or factor address visits",
                strength_control=first_strength,shallow_control=first_label_change,
                open_control=open_control,phases=records)


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",required=True,type=Path)
    a=p.parse_args()
    print(canonical(replay(a.inputs,a.inputs/"scope-replay.py")).decode(),end="")
