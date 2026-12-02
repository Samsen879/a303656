#!/usr/bin/env python3
"""Close the two (1260097, sign) j=9 keys with one translated wheel."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path

PINS={
    "shortlist-replay.py":"67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19",
    "shortlist-receipt.json":"8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee",
    "scope-replay.py":"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "singleton-replay.py":"4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "signed-route.json":"761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
S=1260097
SIGNS=(1,17)
STRIDE=32*323*3**19
CAP=30000
UPSTREAM="a3a57cd304f7408fdf56d6f6b37eea5b3f875337"
EXACT_BEFORE={1:12507,17:12653}


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(root,name):
    raw=(root/name).read_bytes()
    need(digest(raw)==PINS[name],f"wrong upstream file {name}")
    return raw


def unit_gate_values(band,gates,E,N,H):
    """Verify the fixed original 17/19 classes and the unit 17 square."""
    a=band["first"]
    e=E*a
    need(STRIDE%323==0 and all(gcd(e,p)==1 for p in (17,19))
         and all(S*a%p in gates[p] for p in (17,19)),"old fixed small-gate band differs")
    # The inherited receiver has sigma=9 mod 17 and sigma+52A=0 mod 17.
    # In the unit case the true quotient is N*e^-1 mod 17.
    need(N%17==0,"original N is not zero mod 17")
    t=(pow(3,22610,17)*N*pow(e,-1,17)-13*H*e)%17
    low,high=(9-t*t)%17,(-t*t)%17
    squares={x*x%17 for x in range(17)}
    need(low in squares and high in squares,"unit 17 trace failed")
    return dict(v17_e=0,v19_e=0,base_mod17=S*a%17,base_mod19=S*a%19,
                original_lower_mod17=low,original_upper_mod17=high)


def original_phase(e,sign,root):
    return e%32==sign and e%(3**19)==root% (3**19)


def check_band(plan,band,gates,sign,root,other_root,mixed,arithmetic,
               E,el,eu,N,b31,b33,product,stream):
    a,n,r=band["first"],band["addresses"],band["r"]
    m,L,q,R=mixed["shift_wheels"](plan,a)
    join=arithmetic["join"]
    forward=sorted(join(m,L,q,R,n))
    reverse=sorted(join(q,R,m,L,n))
    need(forward==reverse and len(forward)==len(set(forward))==band["count_only_nine_gates"],
         "CRT traversals or pre-final count differ")
    ids=[i for i in forward if all(S*(a+STRIDE*i)%p in gates[p] for p in (7,13))]
    nonunits=[]
    unresolved=[]
    positive=None
    for i in ids:
        u=a+STRIDE*i
        e=E*u
        need(el<=e<=eu and original_phase(e,sign,root)
             and all(S*u%p in good for p,good in gates.items()),"stock test is off signed domain")
        g31,g33,rem=gcd(u,b31),gcd(u,b33),product%u
        stream.update(canonical([sign,r,i,g31,g33,rem]))
        detail=dict(r=r,i=i,u=u,e=e,gcd31=g31,gcd33=g33,product_remainder=rem)
        # A genuine (31,33) product requires a factor in both exact
        # stocks and full divisibility by their product.
        if g31!=1 or g33!=1:
            nonunits.append(detail)
        if g31>1 and g33>1 and rem==0:
            k,r0=divmod(N,e)
            need(r0==0,"stock divisor does not give original N/e")
            unresolved.append(dict(**detail,k_sha256=digest(format(k,"x").encode()),
                                   pending="exact prime orientation and both original square tests"))
        if positive is None:
            positive=dict(**detail,original_division_remainder=N%e,
                          opposite_phase_accepts=original_phase(e,18-sign,other_root))
    need(positive is not None and not positive["opposite_phase_accepts"],"signed transplant control failed")
    i=positive["i"]
    # Direct, bounded physical controls for the positive and opening region.
    samples=[]
    for lo,hi in ((0,256),(max(0,i-128),i+128)):
        direct=[k for k in range(lo,hi) if all(S*(a+STRIDE*k)%p in g for p,g in gates.items())]
        need(direct==ids[bisect_left(ids,lo):bisect_left(ids,hi)],"direct signed sample differs")
        samples.append(dict(indices=[lo,hi],passing=direct))
    return dict(band=band,after_all_gates=len(ids),index_sha256=digest(canonical(ids)),
                nonunits=nonunits,unresolved=unresolved,positive=positive,physical_samples=samples)


def run(root):
    for name in PINS:
        read(root,name)
    previous=loads(read(root,"shortlist-receipt.json"))
    pending={tuple(row["key"]):row for row in previous["open_key_map"]}
    shortlist={tuple(row["key"]):row["nine_gate_count"] for row in previous["shortlist"]}
    mixed=run_path(str(root/"shortlist-replay.py"))
    scope=run_path(str(root/"scope-replay.py"))
    arithmetic=run_path(str(root/"singleton-replay.py"))
    projection,F,B,el,eu,floors,h30,h31,lanes=scope["authenticate"](root)
    gate_data=loads(read(root,"signed-route.json"))
    gates=dict(gate_data["gate_data"])
    E=S*F
    need(gate_data["route"]["key"]==[1,17] and gate_data["route"]["phase"]==10
         and all(gcd(E,p)==1 for p in gates) and STRIDE==mixed["STEP"],"source or unit branch differs")
    plan=mixed["wheel_plan"](arithmetic,gates,S,E)
    w31,w33=(dict(loads((root/"stocks.json").read_bytes()))[p] for p in (31,33))
    b31,b33=int(w31,16),int(w33,16)
    product=b31*b33
    N=arithmetic["original_N"]()
    H=arithmetic["cyclotomic3"](15504)*arithmetic["exact"](arithmetic["cyclotomic3"](139536),5302369)
    handoff=loads((root/"handoff.json").read_bytes())
    need(digest(w31.encode())==gate_data["stock31_sha256"]
         and gcd(b31,b33)==1 and gcd(product,E)==1
         and arithmetic["exact"](N,E)%product==0
         and digest(format(N,"x").encode())==handoff["original_N_sha256"],
         "wrong original N or support stocks")
    rules=scope["compatible_rules"](floors)
    work={}
    roots={sign:projection["root"][str(sign)]*(1+3**18) for sign in SIGNS}
    for sign in SIGNS:
        key=(S,sign)
        window=next(w for w in projection["windows"] if (w["s"],w["phase"])==key)
        live,removed=mixed["derive_bands"](window,projection,rules,(floors,h30,h31,lanes),
                                          F,el,eu,scope["oriented_hits"])
        require=pending[key]
        need(len(live)==len(removed)==4 and sum(b["addresses"] for b in live)==778030035
             and require["signed_addresses"]==778030035 and require["allocation_signature"]==[[31,33]]
             and require["unit_gcd_cover"]==[31] and not require["additional_unit_gate_conflicts"]
             and {b["r"] for b in live}=={77,96,210,229},"not the pinned four-band support")
        for b in live:
            need([p["edge"] for p in b["orientations"]]==[(31,33),(33,31)]
                 and all(p["first"]==b["first"] for p in b["orientations"])
                 and original_phase(E*b["first"],sign,roots[sign]),"original allocation or phase differs")
            b["fixed_small_gates"]=unit_gate_values(b,gates,E,N,H)
            m,L,q,R=mixed["shift_wheels"](plan,b["first"])
            b["count_only_nine_gates"]=mixed["count_join"](m,L,q,R,b["addresses"])
        n=sum(b["count_only_nine_gates"] for b in live)
        need(n==EXACT_BEFORE[sign]==shortlist[key],"pre-final projection count changed")
        work[sign]=(live,removed,n)
    total=sum(v[2] for v in work.values())
    need(total==25160<=CAP and all(x["first"]!=y["first"]
         for x,y in zip(work[1][0],work[17][0])),"budget or literal signed bands differ")

    windows=[]
    for sign,(live,removed,nine) in work.items():
        stream=sha256()
        checked=[check_band(plan,b,gates,sign,roots[sign],roots[18-sign],mixed,arithmetic,
                            E,el,eu,N,b31,b33,product,stream) for b in live]
        final=sum(b["after_all_gates"] for b in checked)
        unresolved=sum(len(b["unresolved"]) for b in checked)
        windows.append(dict(key=[S,sign],allocation=[31,33],pre_final=nine,after_all_gates=final,
                            bands=checked,removed_bands=removed,stock_test_sha256=stream.hexdigest(),
                            unresolved_products=unresolved,
                            status="signed_key_excluded" if unresolved==0 else "open_stock_products"))
    scalar=sum(w["after_all_gates"] for w in windows)
    return dict(phase=9,upstream_commit=UPSTREAM,key_denominator=E,original_height=[el,eu],
                original_N_sha256=handoff["original_N_sha256"],AP_stride=STRIDE,windows=windows,
                budget=dict(one_wheel=True,crt_constructions=134166,retained_wheel_rows=126528,
                            pre_final_cap=CAP,pre_final=total,scalar_products=scalar,
                            gcd_calls=2*scalar,remainders=scalar))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    print(canonical(run(args.inputs)).decode(),end="")

