#!/usr/bin/env python3
"""Replay two fixed-U D13 j=1 signed slices without scanning an original AP.

Pass these six dependencies in order: #3021 INPUTS directory, #3158 analysis
directory, #3285 PROOF.md, #3038 receiver replay.py, the pinned (111361,17)
receipt and the pinned (443713,17) state-1 order receipt.
"""
from collections import defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

D = 279072
FLOOR33 = 800000008705
ORD = {29:2448, 30:2736, 31:5168, 32:7344, 33:8208, 35:46512}
WHOLE, PART = (693617,1), (443713,17)
RETIRED = {(1268081,17),(1260097,17),(1260097,1),(951473,17),(951473,1),
           (1155169,1),(279089,17),(148417,1),(148417,17),(111361,17)}
RECEIVER = [1694572635,337744603]
PIN = {
    "source": "43bfadc9f83c4fed4cbb169bae966d2dc72f39449cb8f097f89d99b39f056280",
    "archive": "04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b",
    "scope": "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "stock": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "floor": "8017512ed98964e0bd59c890b0d74a3561ffee228c33b68d9381154d78d7296e",
    "receiver": "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b",
    "older": "428acc2d8c633ac91d007ae4fc20439fe947e4fe330fe8734038fd09968bfe95",
    "newer": "aaf15afa0c45358110e1beaac4a2e66d6546b3bb4016a752e1a5eec99611fc8f",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def encode(value):
    return (dumps(value, sort_keys=True, separators=(",",":"))+"\n").encode()


def read(path, key):
    raw = path.read_bytes()
    need(sha256(raw).hexdigest()==PIN[key], f"wrong {key} bytes")
    return raw


def exact(n, d):
    q, r = divmod(n,d)
    need(r==0, "nonintegral original quotient")
    return q


def first(lo, r):
    return lo+(r-lo)%D


def ceil(n, d):
    return -(-n//d)


def square(value, p, h):
    """Integer square class modulo p**h, cross-checked by the residue table."""
    if value==0:
        return True
    v = 0
    while value%p==0:
        v+=1
        value//=p
    need(v<h, "invalid nonzero representative")
    square_class = pow(value,(p-1)//2,p)==1
    need(square_class==any(x*x%p==value%p for x in range(p)),
         "independent unit-square check")
    return v%2==0 and square_class


def gates(native, E, Q, u):
    g,H,N,A,C,_ = native
    need(N==E*Q, "wrong quotient before adjoining u")
    result = []
    for p,h in ((17,3),(19,2),(41,2),(4297,2)):
        m = p**h
        need(gcd(u,m)==1, "unanticipated nonunit residual factor")
        T = ((g*Q%m)*pow(u,-1,m)-13*(H%m)*(E*u%m))%m
        r = [(c-T*T)%m for c in (C,C+52*A)]
        cleared = [((c%m)*(u*u%m)-((g*Q%m)-13*(H%m)*(E%m)*(u*u%m))**2)%m
                   for c in (C,C+52*A)]
        need([(x*u*u)%m for x in r]==cleared, "signed radicand mismatch")
        result.append([p,h,r,[square(x,p,h) for x in r]])
    return result


def verdict(table):
    return all(all(bits) for _,_,_,bits in table)


def run(inputs, base, floor_path, receiver_path, old_path, prefix_path):
    read(floor_path,"floor")
    stock = {b:int(h,16) for b,h in loads(read(inputs/"stocks.json","stock"))}
    need(stock[31]==exact((3**2584+1)*(3**8+1),(3**152+1)*(3**136+1)*149873)
         and stock[33]==exact((3**4104+1)*(3**72+1),(3**1368+1)*(3**216+1)*34226703361),
         "reduced owner stock mismatch")
    scope_path=inputs/"scope-replay.py"
    read(scope_path,"scope")
    scope = run_path(str(scope_path))
    _,F,B,EL,EU,_,end30,end31,lanes = scope["authenticate"](inputs)
    need(scope["ORDERS"]==ORD and F*B**3>EU, "wrong order or cubic floor")
    read(receiver_path,"receiver")
    native = run_path(str(receiver_path))["receiver"](inputs,scope)
    g,H,N,A,C,tags = native
    need(tags==RECEIVER and g%27==0 and g*N>13*H*EU**2
         and (g*N-13*H*EL**2)**2<C*EL**2, "wrong receiver or physical cuts")
    M=prod(stock.values())

    path=base/"replay.py"
    source=read(path,"source").decode()
    loop, hook = "for j in range(1,9):", "                            refined.append(n)"
    need(source.count(loop)==source.count(hook)==1,"unexpected source replay flow")
    source=source.replace(loop,"for j in (1,):").replace(
        hook,hook+"\n                            capture[(s, phi)].append((z, tuple(orient), start, lim, D))")
    archival=loads(read(base/"receipt.json","archive"))

    def recover(use_floor):
        rows=defaultdict(list)
        env={"__name__":"in_memory_replay","__file__":str(path),"capture":rows}
        exec(compile(source,str(path),"exec"),env)
        old=env["covered_ceiling"]

        def covered(owner,*args):
            return max(old(owner,*args),FLOOR33-1 if owner==33 else 0)

        if use_floor:
            env["covered_ceiling"]=covered
        phase=env["replay"](inputs,scope_path)["phases"][0]
        for w in phase["windows"]:
            ordered=[[z,list(role)] for z,role,*_ in rows[tuple(w["key"])]]
            need(len(ordered)==w["open_orientation_count"] and
                 sha256(encode(ordered)).hexdigest()==w["open_orientation_sha256"],
                 "bad source orientation coverage")
        return phase,rows,covered

    need(recover(False)[0]==archival["phases"][0] and
         (F,B,EL,EU)==(archival["original_denominator"],archival["source_floor"],
                       *archival["original_height"]),"archival j=1 replay mismatch")
    _,rows,covered=recover(True)
    live={k for k,v in rows.items() if v}-RETIRED
    need(len(live)==45 and {WHOLE,PART}<=live,"unexpected predecessor live inventory")
    old,new=loads(read(old_path,"older")),loads(read(prefix_path,"newer"))
    need((old["key"],new["key"])==([111361,17],list(PART)) and
         old["excluded"] and not new["whole_key_excluded"] and
         old["signed_keys_open"]==new["signed_keys_open"]==45 and
         old["j"]==new["j"]==new["state"]==1 and old["anchors"]==new["anchors"]==tags,
         "wrong order certificate scope")
    prefix={}
    p0=old["finite_owner31"]
    need(p0["owner"]==31,"wrong transferred owner")
    for row in [p0,*new["fresh"]]:
        lo,hi=row["first"],row["last"]
        r=lo%D
        need(row.get("r",r)==r and lo==first(B,r) and (hi-lo)%D==0
             and row["terms"]==(hi-lo)//D+1 and not(row["stock_hits"] or row["half_hits"]),
             "wrong owner-31 prefix")
        need(r not in prefix,"overlapping receipt owners")
        prefix[r]=hi
    need(prefix=={87857:1062207004049,180881:1569812274161,273905:1062207190097},
         "wrong carried cover")

    def floor(owner, r, drop=None):
        b=max(B,covered(owner,r,D,end30,end31,lanes)+1)
        if owner==31 and r in prefix and r!=drop:
            b=max(b,prefix[r]+1)
        return first(b,r)

    cls={o:{r for r in range(1,D,gcd(D,v))
            if gcd(r,D)==1 and r%32==(1 if r%3==1 else 17)} for o,v in ORD.items()}
    inverse={v:pow(v,-1,D) for v in set.union(*cls.values())}
    compact=[]
    terminal={}
    scalar=[]
    geometric_count={WHOLE:0,PART:0}
    owner31_caps=[]

    def hit(key, E, Q, L, U, r, p, q):
        u=p*q
        e=E*u
        need(p<q and L<=u<=U and EL<=e<=EU and u%D==r and e%32==key[1]
             and (C-(13*H*e)**2)%27==9, "literal signed endpoint/gate")
        if e not in terminal:
            terminal[e]=gates(native,E,Q,u)
        return u,e,terminal[e]

    for key in (WHOLE,PART):
        E=F*key[0]
        Q=exact(N,E)
        need(E<EL and gcd(E,M)==1 and Q%M==0 and
             all(gcd(m,exact(Q,m))==1 for m in stock.values()),
             "wrong denominator or original stock multiplicity")
        for z,role,L,U,d in rows[key]:
            if key==PART and z==1:
                continue
            r=L%D
            need(len(role)==2 and role[0]!=role[1] and 31 in role and d==D and
                 r==U%D and r%323==z and (E*r)%32==key[1] and
                 ceil(EL,E)<=L<=U<=EU//E and
                 (C-(13*H*E*r)**2)%27==9, "unaccounted original allocation")
            o,t=role
            pairs=sorted((a,r*inverse[a]%D) for a in cls[o] if r*inverse[a]%D in cls[t])
            need(pairs==sorted((r*inverse[b]%D,b) for b in cls[t] if r*inverse[b]%D in cls[o]),
                 "reverse CRT join disagrees")
            slots=[]
            for a,b in pairs:
                p0,q0=floor(o,a),floor(t,b)
                smaller_hi=min(isqrt(U),U//q0)
                upper_no_prefix=U//B if t==31 else isqrt(U)
                if key==WHOLE:
                    owner31_caps.append(upper_no_prefix)
                    need((b if t==31 else a) in prefix and upper_no_prefix<
                         (q0 if t==31 else p0), "whole key must have a direct interval contradiction")
                n=max(0,(smaller_hi-p0)//D+1)
                geometric_count[key]+=n
                need(geometric_count[key]<=8,"unexpected enumeration size")
                slots.append([a,b,p0,q0,smaller_hi,n])
                for p in range(p0,smaller_hi+1,D):
                    lo=first(max(q0,p+1,ceil(L,p)),b)
                    hi=U//p
                    need(hi<lo+2*D,"unexpected short companion length")
                    for q in range(lo,hi+1,D):
                        u,e,table=hit(key,E,Q,L,U,r,p,q)
                        passed=verdict(table)
                        test=None
                        if passed:
                            remainders=[gcd(p,stock[o]),gcd(q,stock[t])]
                            qn,nrem=divmod(N,e)
                            if nrem==0:
                                T=g*qn-13*H*e
                                squares=[v>=0 and isqrt(v)**2==v for v in (C-T*T,C+52*A-T*T)]
                                raise ValueError((key,z,role,p,q,qn,squares,remainders))
                            need(remainders==[1,1],"new proper stock overlap")
                            test={"stock_gcds":remainders,"original_remainder":nrem}
                        scalar.append(dict(state=z,role=role,p=p,q=q,u=u,e=e,
                                           gates=table,passes=passed,stock_test=test))
            compact.append(dict(key=key,state=z,role=role,physical=[L,U],r=r,joins=slots))

    w=[row for row in compact if tuple(row["key"])==WHOLE]
    v=[row for row in compact if tuple(row["key"])==PART]
    whole_states=sorted({row["state"] for row in w})
    part_states=sorted({row["state"] for row in v})
    need(len(whole_states)==14 and len(w)==56 and sum(len(row["joins"]) for row in w)==112
         and len(part_states)==16 and len(v)==55 and sum(len(row["joins"]) for row in v)==107
         and geometric_count=={WHOLE:0,PART:8} and len(terminal)==8 and len(scalar)==9
         and sorted(row["state"] for row in scalar if row["passes"])==[18,18,52],
         "unexpected exact interval/terminal coverage")

    factor_pairs=len(terminal)
    E=F*WHOLE[0]
    p,q=296729570881,665199734993
    need(all(n%2 and all(n%d for d in range(3,isqrt(n)+1,2)) for n in (p,q)),
         "omission control primality")
    row=next(w for w in compact if tuple(w["key"])==WHOLE
             and w["state"]==35 and tuple(w["role"])==(29,31))
    L,U=row["physical"]
    R=row["r"]
    zr,zs=p%D,q%D
    need(zr in cls[29] and zs in cls[31] and p>=floor(29,zr) and q<floor(31,zs)
         and zs==87857 and floor(31,zs,87857)<=q<=prefix[zs],
         "omission must restore a previously cut original class")
    u,e,table=hit(WHOLE,E,exact(N,E),L,U,R,p,q)
    need(verdict(table) and gcd(p,stock[29])==gcd(q,stock[31])==1 and N%e!=0,
         "omission adverse is not a genuine projected nondivisor")
    half=[pow(3,ORD[29]//2,p),pow(3,ORD[31]//2,q)]
    need(half[0]!=p-1 and half[1]!=q-1,"adverse must fail both order reads")
    residual=[row for row in rows[PART] if row[0]==1
              and row[1] not in ((31,35),(35,31))]
    need(len(residual)==7 and any(x[1]==(31,) for x in residual),
         "wrong residual state scope")
    return dict(j=1,receiver=tags[0],anchors=tags,predecessor_open=45,remaining_open=44,
                whole_key=WHOLE,partial_key=PART,whole_states=whole_states,
                partial_states=part_states,unclosed_state_one_arms=residual,
                carry=prefix,height=[EL,EU],denominator=F,B=B,
                max_whole_owner31_before_new_carry=max(owner31_caps),
                orientation_counts=[len(w),len(v)],crt_counts=[112,107],
                factor_pairs=factor_pairs,ordered_pair_incidences=len(scalar),
                local_stock_tests=sum(x["passes"] for x in scalar),
                terminals=scalar,bands=compact,omission=dict(
                    drop_owner=31,drop_class=zs,state=35,role=(29,31),p=p,q=q,u=u,
                    e=e,half=half,gates=table,original_remainder=N%e))


if __name__=="__main__":
    need(len(sys.argv)==7,__doc__)
    sys.stdout.buffer.write(encode(run(*map(Path,sys.argv[1:]))))
