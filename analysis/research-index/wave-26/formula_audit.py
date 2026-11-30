#!/usr/bin/env python3
"""Independent #367 numerical audit over frozen labels and Gram matrices."""
import argparse
from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
import json
from math import prod
from pathlib import Path

import numpy as np

ROOT=Path(__file__).resolve().parent
GRID=10**20
OUT=10**18


def need(ok,message):
    if not ok:
        raise SystemExit(message)


def load_core():
    p=ROOT/"sources/367/replay.py"
    b=p.read_bytes()
    index=json.loads((ROOT/"source-map.json").read_bytes())
    old=next(x for x in index["sources"] if x["file"]=="sources/367/replay.py")
    need(sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==old["blob"],"wrong fixed #367 code")
    setup, sep, _ = b.decode().partition("\ndef rounded(")
    need(bool(sep),"wrong setup boundary")
    env={}
    exec(compile(setup,str(p),"exec"),env)
    return env


def grid_linear(T, numerator, denominator, cap, m):
    # Compute a fill vector directly. Avoid prefix sums of weighted sorted
    # candidates so the verification has a separate contraction path.
    A=10**15
    while True:
        Z=np.array([[int(x)*A//denominator for x in row] for row in numerator],dtype=np.int64)
        B=max(1,int(np.abs(Z).max()))
        if 3*m*1575**2*B<2**63:
            break
        A//=10
    rows=T.astype(np.int64)
    S=rows@Z.T
    delta=np.zeros(len(rows),dtype=np.int64)
    for block in range(21):
        ordered=np.sort(S[:,block::21],axis=1)[:,::-1]
        need(ordered.shape[1]==m and np.all(rows[:,block]<=m*cap),"capacity overflow")
        load=np.clip(rows[:,block,None]-cap*np.arange(m),0,cap)
        delta+=(ordered*(2*m*load-rows[:,block,None])).sum(axis=1,dtype=np.int64)
    return delta,m*A,F(1,A)


def capacities(labels, subsets):
    def one(S):
        return sorted(Counter(tuple(r[i] for i in S) for r in labels).values(),reverse=True)
    distributions=[one(S) for S in subsets]
    return distributions,[dist[0] for S,dist in zip(subsets,distributions) if len(S)==1]


def collision_ceiling(k, bins):
    left=k
    squares=0
    for a in bins:
        x=min(a,left)
        squares+=x*x
        left-=x
        if left==0:
            return squares
    raise ValueError("insufficient label capacity")


def rounded(x, upward):
    need(x>=0,"negative inverse moment bound")
    value=x/(1+x)
    scaled=GRID*value
    return -(-scaled.numerator//scaled.denominator) if upward else scaled.numerator//scaled.denominator


def phase(e,i,control_only=False):
    c,d=e["phases"][i]
    primes=e["P5"]
    labels=np.stack([(np.array([pow(3,c+2*u,p) for u in range(315)])[:,None]
                       +[pow(5,d+18*v,p) for v in range(35)])%p for p in primes],axis=2)
    matrices,qsort,_=e["structures"]((c,d),labels)
    if control_only:
        vectors=np.array([[69,57,66,66,54,69,69,57,69,66,57,66,69,57,69,69,54,66,66,57,69]])
    else:
        tab,rev=np.unique(e["keys"][i][-1],axis=0,return_inverse=True)
        ids=np.flatnonzero(tab.sum(axis=1)>=1095)
        vectors=tab[ids]
    inputs=[grid_linear(vectors,*mat) for mat in matrices]
    extra=sum(item[2] for item in inputs)
    subsets=e["Ssets"]
    bins,peaks=capacities(labels.reshape(-1,5).tolist(),subsets)
    norm=prod(F(p-1,p) for p in primes)
    pcoef=lambda p:F(p,(p-1)**2)
    sel=[t for t,S in enumerate(subsets) if S and not (set(S)<={0,1,4} or S in ((2,),(3,)))]
    result=np.zeros((len(vectors) if control_only else len(tab),4),dtype=np.int64)
    result[:,0]=-1
    by_total={}
    for j,row in enumerate(vectors.tolist()):
        k=sum(row)
        if k not in by_total:
            t=7*k
            mass2=[collision_ceiling(t,b) for b in bins]
            # Exact second moment, including the empty projection term.
            joint=sum(F(m,t*t)*prod(primes[h]-2 for h in range(5) if h not in S)
                      for m,S in zip(mass2,subsets))
            old=joint/prod(primes)/norm**2-1
            misc=sum(prod(pcoef(primes[h]) for h in subsets[l])*F(mass2[l],t*t) for l in sel)
            ell=(1-sum(min(F(1,7),F(q,t)) for q in peaks))/norm
            need(0<ell<=1,"wrong conditional support")
            by_total[k]=old,misc,ell
        old,misc,ell=by_total[k]
        total=F(75*k-sum(x*x for x in row),75*k*k)
        cc=total-sum(F((x%25)*(25-x%25),25*k*k) for x in row)
        cf=total-sum(F((x%3)*(3-x%3),3*k*k) for x in row)
        rem=total-cc
        take=min(rem,cf)
        need(min(cc,take,rem-take)>=0,"negative projection energy")
        linear=sum(F(int(v[j]),den*k*k) for v,den,_ in inputs)
        center=misc+linear+sum(x*y for x,y in zip(qsort,(cc,take,rem-take)))
        lo,hi=center-extra,center+2*extra
        seed_mass=F(k,1575)/e["d0"]
        multiplier=e["beta"]*e["K5"]/seed_mass
        score=lambda v,up:rounded(e["alpha"]+multiplier*(1+v/ell),up)
        at=0 if control_only else ids[j]
        result[at]=(score(old,True), score(min(old,lo),False),
                    score(min(old,hi),True), score(hi,True))
        if control_only:
            # Bypass the integer grid in a complete exact rational seed check.
            exact=0
            for Z,den,b,m in matrices:
                for h in range(21):
                    raw=sorted((sum(t*int(a) for t,a in zip(row,z))
                                for z in Z[h::21]),reverse=True)
                    loaded=[min(b,max(0,row[h]-b*z)) for z in range(m)]
                    exact+=F(sum(x*(2*m*w-row[h]) for x,w in zip(raw,loaded)),m*den*k*k)
            literal=misc+exact+sum(x*y for x,y in zip(qsort,(cc,take,rem-take)))
            need(lo<=literal<=hi<old,"exact native enclosure")
            return {"k":k,"V_exact":str(literal),"V_lo":str(lo),"V_hi":str(hi),
                    "seed_scores":result[0].tolist()}
    return result[rev]


def aggregate(e,scores):
    radix=10**9
    hi,lo=zip(*(np.divmod(s,radix) for s in scores))
    selector=[tuple(e["eligible"](r)) for r in range(216)]
    out={}
    for eligible in dict.fromkeys(selector):
        # Stack in original tie order. NumPy argmax takes the first maximum.
        winners=np.take(eligible,np.argmax([e["kscores"][i] for i in eligible],axis=0))
        mass=0
        result=[0]*4
        for i in eligible:
            u,v=np.nonzero(winners==i)
            ai,rc,counts,start,na,nb,_=e["keys"][i]
            selected=np.bincount(ai[u].astype(np.int64)*e["ng"]+v,
                                 minlength=na*e["ng"]).reshape(na,e["ng"])
            # Coalesced addressed packets, preserving the winning phase's actual right histogram.
            weights=np.add.reduceat(selected[:,rc]*counts,start,axis=1).ravel()
            mass+=int(weights.sum())
            need(not np.any(weights[scores[i][:,0]<0]),"uncovered selected seed")
            need(e["M"]*max(int(np.abs(hi[i]).max()),int(np.abs(lo[i]).max()))<2**63,
                 "weighted contraction overflow")
            for j,(a,b) in enumerate(zip(weights@hi[i],weights@lo[i])):
                result[j]+=radix*int(a)+int(b)
        need(mass==e["M"] and result[2]<result[0],"mass or pointwise-slice improvement")
        out[eligible]=result
    return [out[key] for key in selector],len(out)


def final_bounds(rows,mass):
    need(len(rows)==216 and all(len(r)==4 for r in rows),"slice table coverage")
    out=[]
    for j,col in enumerate(zip(*rows)):
        def scale(x,den):
            f=F(OUT*x,den)
            return f.numerator//f.denominator if j==1 else -(-f.numerator//f.denominator)
        out.append([scale(sum(col),216*GRID*mass), scale(max(col),GRID*mass),
                    [r for r,x in enumerate(col) if x==max(col)]])
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--controls",action="store_true")
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    e=load_core()
    need(e["M"]==3220063 and e["ng"]==7552,"wrong addressed seed grid")
    need(e["alpha"]==e["E0"]/(1-e["E0"]) and e["beta"]==(e["C0"]-e["D0"])/(1-e["E0"]),
         "tail affine constants")
    factors=prod(1+F(p-(7-j),p*p*(6-j)) for j,p in enumerate(e["P5"]))
    need(e["K5"]==e["K"]/factors,"incorrect removal of five factors")
    control=phase(e,5,True)
    print("Exact slice-11 native seed",json.dumps(control),flush=True)
    if a.controls:
        return
    scores=[]
    for i in range(36):
        scores.append(phase(e,i))
        if i%6==5:
            print(f"Independently enclosed {i+1} phases",flush=True)
    rows,selectors=aggregate(e,scores)
    bounds=final_bounds(rows,e["M"])
    report={"seed_mass_per_slice":e["M"],"selectors":selectors,"scale":GRID,
            "columns":["old-upper","adaptive-lower","adaptive-upper","pure-weighted-upper"],
            "bounds_1e18":bounds,"sums_by_slice":rows,"exact_seed_control":control,
            "score_tables_sha256":e["digest"](scores)}
    need(bounds[2]==[224885250841757,227577731963248,[23,131]],"wrong independent upper bounds")
    need(bounds[1][:2]==[224885250841748,227577731963238],"wrong independent lower grid values")
    if a.output:
        a.output.write_text(json.dumps(report,indent=2)+"\n")
    print("Independent exact bounds",json.dumps(bounds),flush=True)


if __name__=="__main__":
    main()
