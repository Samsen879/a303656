#!/usr/bin/env python3
"""Exact parametric AP certificates using the pinned #3449 kernel."""
from argparse import ArgumentParser
from hashlib import sha256
from math import gcd
from pathlib import Path
from types import ModuleType
import json

HERE = Path(__file__).resolve().parent
PIN = "fe72e8e6ca10aa3322e5e5975ab145f2c4a05c2e65268a2ac6b312e3cb3c6c4e"
NEGATIVE = "A303656-AP-TRANSPORT-v1"
WITNESS = "A303656-AP-WITNESS-FAMILY-v1"

def load_kernel():
    path = HERE/"certificate_verifier.py"
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != PIN:
        raise ValueError("Wrong #3449 pointwise kernel")
    mod = ModuleType("certificate_verifier")
    mod.__file__ = str(path)
    exec(compile(raw,str(path),"exec"),mod.__dict__)
    return mod

K = load_kernel()
Rejected = K.Rejected

def need(ok,reason):
    if not ok:
        raise Rejected(reason)

def fields(x,names,reason):
    need(isinstance(x,dict) and x.keys()==set(names),reason)

def natural(x):
    return K.natural(x,"AP integer")

def pair(x):
    need(isinstance(x,list) and len(x)==2,"Bad ordered exponent pair")
    return natural(x[0]),natural(x[1])

def shift(cd):
    c,d = cd
    return 3**c+5**d

def interval(raw):
    fields(raw,("first","step","last_index"),"Bad AP interval")
    first,step = natural(raw["first"]),natural(raw["step"])
    need(first>1 and step>0,"Expected first > 1 and positive step")
    last = raw["last_index"]
    return first,step,None if last is None else natural(last)

def activate(first,step,s):
    """Least index at which the literal shift is active."""
    return max(0,-((first-s)//step))

def active_menu(n):
    return {(c,d) for c,d,_ in K.original_menu(n)}

def menu_growth(first,step,last):
    old = active_menu(first)
    end = active_menu(first+step*last)
    need(old<=end,"Nonmonotone menu")
    return [dict(label=list(cd),shift=shift(cd),at=activate(first,step,shift(cd)))
            for cd in sorted(end-old,key=lambda cd:(shift(cd),cd))]

def obstruction_period(row):
    if row["kind"]=="INERT_ODD":
        return natural(row["p"])**(natural(row["e"])+1)
    if row["kind"]=="ODD_PART_3":
        return 2**(natural(row["v2"])+2)
    raise Rejected("Unknown AP obstruction")

def verify_negative(cert):
    mode = cert.get("claim")
    outer = {"schema","claim","ap","rows","prime_proofs"}
    if mode=="RESTRICTED_NO_WHEN_ACTIVE":
        outer.add("declared_labels")
    else:
        need(mode=="ORIGINAL_COUNTEREXAMPLE_AP","Unknown AP obstruction claim")
    fields(cert,outer,"Bad AP obstruction fields")
    first,step,last = interval(cert["ap"])
    if mode=="ORIGINAL_COUNTEREXAMPLE_AP":
        need(last is not None,"A finite inventory cannot cover the growing infinite menu")
        wanted = active_menu(first+step*last)
    else:
        raw = cert["declared_labels"]
        need(isinstance(raw,list) and raw,"Empty or malformed restricted scope")
        labels = list(map(pair,raw))
        wanted = set(labels)
        need(len(wanted)==len(labels),"Duplicate declared label")
    rows = cert["rows"]
    need(isinstance(rows,list),"Malformed obstruction rows")
    entries = {}
    for entry in rows:
        fields(entry,("at","row"),"Bad tagged AP row")
        row=entry["row"]
        need(isinstance(row,dict),"Malformed original row")
        cd=natural(row.get("c")),natural(row.get("d"))
        need(cd not in entries,"Duplicate original label")
        entries[cd]=entry
    need(entries.keys()==wanted,"Wrong complete or restricted AP inventory")
    pv = K.LucasVerifier(cert["prime_proofs"])
    later = []
    for cd,entry in entries.items():
        t = natural(entry["at"])
        need(last is None or t<=last,"Activation lies outside the AP interval")
        n0=first+step*t
        # The pointwise kernel reconstructs the literal shift and residual
        # and checks exponent bounds before computing either power.
        _,_,s = K.check_row(n0,entry["row"],pv)
        need(t==activate(first,step,s),"Incorrect activation index")
        if last is None or t<last:
            need(step%obstruction_period(entry["row"])==0,"AP step misses the certified period")
        if t:
            later.append([*cd,t])
    need(set(cert["prime_proofs"])==pv.used,"Unused or noncanonical prime proof")
    return dict(verdict=mode,first=str(first),step=str(step),last_index=last,
                labels=len(wanted),later_activations=sorted(later),lucas_nodes=len(pv.used))

def witness_at(f,k):
    need(type(k) is int and k>=0,"Negative or noninteger family index")
    c=f["c0"]+f["dc"]*k
    d=f["d0"]+f["dd"]*k
    return f["a"]**2+f["b"]**2+3**c+5**d,c,d

def verify_family(cert):
    names = ("a","b","c0","d0","dc","dd")
    fields(cert,("schema","first","step",*names),"Bad witness-family fields")
    first,step = natural(cert["first"]),natural(cert["step"])
    need(first>1 and step>0,"Expected first > 1 and positive step")
    f={n:natural(cert[n]) for n in names}
    n0,_,_=witness_at(f,0)
    need(n0>=first,"First witness lies below progression")
    # The first differences satisfy a homogeneous order-two recurrence.
    residues=[(f["a"]**2+f["b"]**2+pow(3,f["c0"]+k*f["dc"],step)
               +pow(5,f["d0"]+k*f["dd"],step))%step for k in range(3)]
    need(all(x==first%step for x in residues),"Three-point AP congruence test failed")
    return dict(verdict="PARAMETRIC_REPRESENTATIONS_IN_AP",first=str(first),step=str(step),
                least_witness_height=str(n0),infinitely_many_distinct=bool(f["dc"] or f["dd"]))

def fixed_menu_hole(first,step,labels,prime_by_shift,proofs):
    """Construct a progression of failures for any fixed menu with certified primes."""
    need(type(first) is int and type(step) is int and first>1 and step>0,"Bad AP")
    keys=[pair(x) for x in labels]
    shifts={shift(x) for x in keys}
    need(keys and len(set(keys))==len(keys) and shifts==prime_by_shift.keys(),"Wrong fixed menu")
    chosen=[natural(prime_by_shift[s]) for s in sorted(shifts)]
    need(len(set(chosen))==len(chosen),"Distinct shifts need distinct primes")
    pv=K.LucasVerifier(proofs)
    t,running=0,1
    for s,p in zip(sorted(shifts),chosen,strict=True):
        need(p%4==3 and gcd(p,step)==1,"Prime must be inert and coprime to AP step")
        pv.prove(p)
        m=p*p
        target=(s+p-first)*pow(step,-1,m)%m
        t+=running*((target-t)*pow(running,-1,m)%m)
        running*=m
    need(set(proofs)==pv.used,"Unused or noncanonical fixed-menu prime proof")
    # Move forward if needed so all fixed labels start with positive residual.
    n=first+step*t
    stride=step*running
    if n<=max(shifts):
        n+=stride*activate(n,stride,max(shifts)+1)
    rows=[dict(at=0,row=dict(c=c,d=d,kind="INERT_ODD",p=str(prime_by_shift[shift((c,d))]),e=1))
          for c,d in keys]
    return dict(schema=NEGATIVE,claim="RESTRICTED_NO_WHEN_ACTIVE",
                ap=dict(first=str(n),step=str(stride),last_index=None),
                declared_labels=labels,rows=rows,prime_proofs=proofs)

def verify(cert):
    need(isinstance(cert,dict),"Bad certificate object")
    if cert.get("schema")==NEGATIVE:
        return verify_negative(cert)
    if cert.get("schema")==WITNESS:
        return verify_family(cert)
    raise Rejected("Unknown AP certificate schema")

def read(path):
    def pairs(items):
        obj={}
        for key,value in items:
            need(key not in obj,"Duplicate JSON key")
            obj[key]=value
        return obj
    return json.loads(path.read_bytes(),object_pairs_hook=pairs)

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("certificate",type=Path)
    args=p.parse_args()
    try:
        out=verify(read(args.certificate))
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        print(json.dumps(dict(verdict="REJECTED",reason=str(exc)),sort_keys=True))
        return 1
    print(json.dumps(out,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
