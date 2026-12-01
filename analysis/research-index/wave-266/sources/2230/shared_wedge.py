"""Shared CRT wedge certificates and exact quotient reuse (Python 3.10+)."""
import argparse
import json
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path

from lattice_join import count, height, issue, need, oriented, point, verify


def address_set(M,D,spec):
    """Explicit addresses, or all lifts of selected residues mod D less vetoes."""
    need(type(M) is int and type(D) is int and M>0 and 0<D<=M and M%D==0)
    mode, keep, veto = spec
    bound = M if mode=="explicit" else D
    keep,veto=set(keep),set(veto)
    need(all(type(c) is int and 0<=c<bound for c in keep))
    need(all(type(c) is int and 0<=c<M for c in veto))
    if mode=="explicit":
        need(not veto)
        return sorted({c%D for c in keep}),keep.__contains__
    need(mode=="lifts" and all(c%D in keep for c in veto))
    removed=Counter(c%D for c in veto)
    return sorted(r for r in keep if removed[r]<M//D),lambda c: c%D in keep and c not in veto


def join(M,D,spec,window,a0,b0,proof=None,max_raw=100000,reuse=True):
    """Return all oriented coordinate inputs, projected proofs and work counts."""
    f,vlo,vhi,lo,hi=window
    need(all(type(x) is int and x>0 for x in (a0,b0,f,vlo,vhi)) and
         vlo<=vhi and 0<lo<=hi and type(max_raw) is int and max_raw>=0)
    residues,allowed=address_set(M,D,spec)
    if gcd(f,M)>1:
        # Any p|gcd(f,M) would divide both v and u in a full address.
        residues=[]
    if proof is not None:
        need(type(proof) is list and len(proof)==len(residues))
    records,hits=[],[]
    stats=Counter()

    def aq(v):
        stats["denominator divisions"]+=1
        q,r=divmod(a0,v)
        return None if r else q

    def bq(u):
        stats["numerator divisions"]+=1
        q,r=divmod(b0,u)
        return None if r else q

    if reuse:
        aq,bq=cache(aq),cache(bq)
    for i,r in enumerate(residues):
        chart=(D,r,*window)
        stats["lattice setups"]+=1
        if proof is None:
            cert=issue(chart)
        else:
            rr,cert=proof[i]
            need(type(rr) is int and rr==r and type(cert) is list and len(cert)==2)
        bb,segments=verify(chart,cert)
        records.append((r,cert))
        stats["affine runs"]+=len(segments)
        for seg in segments:
            n=count(seg,seg[1]+1)
            stats["raw points"]+=n
            need(stats["raw points"]<=max_raw)
            for j in range(n):
                u,v=point(bb,seg,j,f)
                need(vlo<=v<=vhi and v%f==0 and lo*v<=u<=hi*v and (u-r*v)%D==0)
                if gcd(u,v)!=1 or gcd(v,M)!=1:
                    continue
                c=u*pow(v,-1,M)%M
                if not allowed(c):
                    continue
                stats["full primitive addresses"]+=1
                qa=aq(v)
                if qa is None:
                    continue
                stats["numerator requests"]+=1
                qb=bq(u)
                if qb is not None:
                    # No inversion at a physical marked prime is used.
                    hits.append((c,u,v,qa*u,qb*v))
    need(len(hits)==len(set(hits)))
    return sorted(hits),records,dict(stats)


def direct(M,allowed,window,a0,b0):
    """Independent integer rectangle oracle without projected lattices."""
    f,vlo,vhi,lo,hi=window
    out=[]
    for v in range(vlo,vhi+1):
        if v%f or a0%v:
            continue
        for u in range((lo*v).__ceil__(),(hi*v).__floor__()+1):
            if gcd(u,v)!=1 or b0%u:
                continue
            cs=[c for c in allowed if (u-c*v)%M==0]
            need(len(cs)<=1)
            if cs:
                out.append((cs[0],u,v,(a0//v)*u,(b0//u)*v))
    return sorted(out)


def fixture():
    a0,b0,d,e=48,995,40,522
    A,S=a0*b0,d*e
    B=A+S
    R=169*d*d+e*e
    L,H=height(A,R,isqrt(2*B*B+25))
    need(R+26*A>26*B)
    window=(2,2,24,Q(L,a0),Q(H,a0))
    M=5*1009
    return M,window,a0,b0,d,e


def replay(proof=None):
    M,w,a0,b0,d,e=fixture()
    good=3785
    allc=list(range(0,M,5))
    need((5-good*4)%M==0 and (5-4205*6)%M==0)
    for veto in ([],[good]):
        picked=[c for c in allc if c not in veto]
        S=("lifts",[0],veto)
        hit,p,stats=join(M,5,S,w,a0,b0,proof)
        proof=json.loads(json.dumps(p))
        need(join(M,5,S,w,a0,b0,json.loads(json.dumps(p)))[0]==hit)
        base,_,old=join(M,M,("explicit",picked,[]),w,a0,b0,reuse=False)
        need(hit==base==direct(M,picked,w,a0,b0)
             ==join(M,5,("explicit",picked,[]),w,a0,b0,proof)[0])
        post=[(c,u,v,oriented(a,b,d,e)) for c,u,v,a,b in hit]
        need(post==([(3785,5,4,68650)] if not veto else [])+[(4205,5,6,None)])
        if not veto:
            _,_,v,a,b=hit[0]
            need(gcd(v,16)>1 and (a%16,b%16,oriented(a,b,d,e)%16)==(12,12,10))
        print("veto",veto,"grouped",stats)
        print("separate",old,"oriented",post)
    # Coarsening may be too wide. It must not silently accept or omit the run.
    for bad in (lambda: join(M,5,("lifts",[0],[]),w,a0,b0,[],max_raw=100000),
                lambda: join(M,5,("lifts",[0],[]),w,a0,b0,max_raw=42),
                lambda: join(M,5,("lifts",[0],[1]),w,a0,b0)):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise ValueError("accepted malformed or oversized projection")
    need(join(10,5,("lifts",[0],[]),w,a0,b0)[0]==[])
    need(join(6,3,("lifts",[0],[0,3]),w,a0,b0)[1]==[])
    thin=(1,1,32,Q(1),Q(2))
    empty=("explicit",[0],[])
    need(join(101,101,empty,thin,1,1)[2]["raw points"]==0 and
         join(101,1,empty,thin,1,1)[2]["raw points"]==560)
    print("sparse-address countercontrol: coarsening increases raw points from 0 to 560")
    print("dropped projection, overfull projection, foreign veto, and nonunit full modulus tested")
    return proof


def main():
    a=argparse.ArgumentParser(description=__doc__)
    g=a.add_mutually_exclusive_group()
    g.add_argument("--emit")
    g.add_argument("--verify")
    args=a.parse_args()
    old=None
    if args.verify:
        old=json.loads(Path(args.verify).read_text())
        need(type(old) is list)
    p=replay(old)
    if args.emit:
        Path(args.emit).write_text(json.dumps(p,separators=(",",":"))+"\n")


if __name__=="__main__":
    try:
        main()
    except (ValueError,TypeError) as e:
        raise SystemExit("REJECT: "+str(e))
