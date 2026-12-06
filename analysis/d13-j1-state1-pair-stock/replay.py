#!/usr/bin/env python3
"""Original D13 j=1 state-1 pair exclusions. Pass the pinned source directory."""
from collections import defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
import sys

KEYS=((443713,17),(633313,17))
D=279072
STOCK="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
ORDER={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
PIN={
    "d13-j1-111361-17-cross-owner-order.py":"63da0f66901482121db6b03b020d758260c7e66e4cd7a7dc176ff7184c7cc04a",
    "d13-j1-joined-floor-square/replay.py":"c7421a3aba0bb1d576bccf077d257f26b117511f602914583e3af1ee023d69e2",
    "d13-j1-joined-floor-square/receipt.json":"a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8",
    "d13-j1-148417-17-local-order-receipt.json":"3e578500adf1ed05058a966209908e0395e9f0bf59f37c69f3751051c930b8a5",
    "d13-j1-443713-17-capped-order-receipt.json":"aaf15afa0c45358110e1beaac4a2e66d6546b3bb4016a752e1a5eec99611fc8f",
    "D13_qp3_1268081_phase_transfer/receipt.json":"f2091173817da7c8ba31869e1f64e7d42d0eb1f3d6e26a2d3f86f6c07e028e55",
    "D13_qp3_1260097_sign17/receipt.json":"0de89dc2bd0e4d721d619d91711b24ed0a1ed250df3c387f39529b855b64a4db",
    "D13_qp3_1260097_sign1/receipt.json":"85cab7f24de83dcb7924ff56c73f852b9ab7840340849ba79b5db3ea8a7ad079",
    "D13_qp3_951473_sign1_shallow/receipt.json":"192c4accb132924fbaa7d9bf1e55636874917c339621ad24878805b9ea08e06d",
    "D13_qp3_951473_sign1_deep/receipt.json":"f7fcb4c6563013421636073adaa5dcaef378249ef5a2ff09626102e915464880",
    "D13_qp3_951473_sign17/receipt.json":"bb289e35fea97dc6579fdb6e09055ee66c4bbafbecc7c998b5415be48b91633c",
    "D13_qp3_1155169_owner31/receipt.json":"4ccc9517dda206eee77053e6e944cff043171b8eaac588e46d8a290f1211123f",
}


def need(ok,why):
    if not ok:
        raise ValueError(why)


def sha(b):
    return sha256(b).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def first(lo,r):
    return lo+(r-lo)%D


def last(hi,r):
    return hi-(hi-r)%D


def ceil(n,d):
    return -(-n//d)


def pin(root,f):
    b=(root/f).read_bytes()
    need(sha(b)==PIN[f],f"pinned input changed {f}")
    return b


def stock_prefixes(root,M,B):
    old=defaultdict(list)
    def receipt(name):
        return loads(pin(root,name+"/receipt.json"))

    def add(job,tiles,name):
        if job["owner"]!=31:
            return
        a,b,r,n = (job[k] for k in ("first","last","residue","terms"))
        need(job["step"]==D and a%D==b%D==r and b==a+(n-1)*D and B<=a<=b<2*B,
             "historical numeric product or floor mismatch")
        i=0
        for t in tiles:
            j,k=t["span"]
            value=t.get("product_hex") or t.get("all_terms_product_mod_stock_hex") or t.get("prime_product_mod_stock_hex")
            need(i==j<k<=n and (t["first"],t["last"])==(a+j*D,a+(k-1)*D)
                 and not t["hits"] and gcd(int(value,16),M)==1,
                 "historical product coverage or stock mismatch")
            i=k
        need(i==n,"historical residue lane incomplete")
        old[r].append([a,b,name])

    d=receipt("D13_qp3_1268081_phase_transfer")
    need(d["whole"]["excluded"] and d["new_unit"] and d["key"]==[1268081,17],"prior phase transfer")
    lane=d["phase_plans"][0]["lanes"][0]
    add(lane,d["new_products"]["tiles"],"1268081/17")
    for sign in ("17","1"):
        d=receipt("D13_qp3_1260097_sign"+sign)
        need(d.get("owner_stock_sha256",d.get("stock_sha256"))["31"]==STOCK,"wrong predecessor stock")
        for row in d["products"]:
            add(d["jobs"][row["job"]],row["tiles"],"1260097/"+sign)
    for short,job in (("shallow","chosen_job"),("deep","common_job")):
        d=receipt("D13_qp3_951473_sign1_"+short)
        stock=d.get("owner31_sha256",d.get("stock_sha256",{}).get("31"))
        need(stock==STOCK and not d["literal_divisors"],"wrong shallow/deep source stock")
        add(d[job],d["tiles"],"951473/1/"+short)
    d=receipt("D13_qp3_951473_sign17")
    need(d["stock_sha256"]["31"]==STOCK,"wrong tag-17 source stock")
    for row in d["tiles"]:
        add(d["jobs"][row["job"]],row["tiles"],"951473/17")
    d=receipt("D13_qp3_1155169_owner31")
    need(d["owner31_sha256"]==STOCK and not d["literal_divisors"],"wrong 1155169 source stock")
    for row in d["products"]:
        add(d["owner31_jobs"][row["job"]],row["tiles"],"1155169/1")

    chosen=(31009,118865,211889,217057,155041,248065)
    cut={}
    for r in chosen:
        p=first(B,r)
        for a,b,_ in sorted(old[r]):
            need(a==p,"historical gap or overlap on a selected residue")
            p=b+D
        cut[r]=p-D
    need(cut=={31009:408005248513,217057:408005434561,118865:383386720817,
               211889:383386813841,155041:383386756993,248065:383386570945},
         "historical prefix endpoints changed")
    return cut,{r:sorted(old[r]) for r in chosen}


def project(rows,B,inherited,CUT):
    classes={o:{r for r in range(1,D,gcd(n,D)) if gcd(r,D)==1 and
               r%32==(1 if r%3==1 else 17)} for o,n in ORDER.items()}
    out=[]
    details=[]
    for state,role,L,U,d in rows:
        if len(role)==1:
            continue
        R=L%D
        need(d==D and R==U%D and state==1 and R%323==1 and R%32==17,
             "wrong state-1 band or order parity")
        o,t=role
        pairs=sorted((a,R*pow(a,-1,D)%D) for a in classes[o] if R*pow(a,-1,D)%D in classes[t])
        need(pairs==sorted((R*pow(b,-1,D)%D,b) for b in classes[t]
                           if R*pow(b,-1,D)%D in classes[o]),"two CRT joins differ")
        for a,b in pairs:
            need(a!=b,"a diagonal class cannot give product 17 mod32")
            p0=first(max(B,inherited(o,a),CUT.get(a,0)+1 if o==31 else 0),a)
            q0=first(max(B,inherited(t,b),CUT.get(b,0)+1 if t==31 else 0),b)
            delta=(b-a)%D
            hi=last(min(U//q0,(isqrt(delta**2+4*U)-delta)//2),a)
            details.append([list(role),a,b,p0,q0,hi])
            if p0>hi:
                continue
            for p in (p0,hi,hi+D):
                q=first(max(q0,p+1,ceil(L,p)),b)
                need((L<=p*q<=U)==(p<=hi),"direct physical endpoint check")
            need(p0*q0<=U and o==t==31 and a in CUT and p0==CUT[a]+D,"unexpected mixed or gapped projection")
            out.append(dict(r=a,partner=b,first=p0,last=hi,terms=(hi-p0)//D+1,
                            q0=q0,band=[L,U]))
    return sorted(out,key=lambda v:v["r"]),details


def prime_basis(cap):
    mask=bytearray(b"\1")*(cap+1)
    mask[:2]=b"\0\0"
    for p in range(2,isqrt(cap)+1):
        if mask[p]:
            mask[p*p::p]=b"\0"*((cap-p*p)//p+1)
    return [p for p in range(2,cap+1) if mask[p]]


def evaluate(job,M,B,basis,cap):
    """Prime-index marking and independent all-address modular products."""
    a,b,n=job["first"],job["last"],job["terms"]
    need(a+(n-1)*D==b<2*B and isqrt(b)<=cap,"stock cap/input geometry")
    mask=bytearray(b"\1")*n
    for p in basis:
        if p*p>b:
            break
        if D%p==0:
            need(a%p,"progression is not admissible")
            continue
        j=(-a*pow(D,-1,p))%p
        if j<n:
            mask[j::p]=b"\0"*((n-1-j)//p+1)
    P=1
    hits=[]
    prime_count=0
    for i,valid in enumerate(mask):
        if valid:
            p=a+D*i
            prime_count+=1
            P=P*p%M
            if pow(3,2584,p)==p-1:
                hits.append(p)
    # Reverse traversal split into eleven disjoint arithmetic progressions.
    pieces=[]
    for r in range(11):
        z=n-1-(n-1-r)%11
        prod_r=1
        for hi in range(z,r-1,-11*257):
            lo=max(hi-11*257,r-1)
            prod_r=prod_r*prod(range(a+D*hi,a+D*lo,-11*D))%M
        pieces.append([r,z,len(range(r,n,11)),prod_r])
    Z=prod(t[-1] for t in pieces)%M
    need(sum(t[2] for t in pieces)==n and all(t[1]<n<=t[1]+11 for t in pieces),
         "independent progression partition failed")
    g=gcd(Z,M)
    need(g==gcd(P,M),"prime-only and full stock gcd disagree")
    if g!=1:
        raise ValueError(("actual stock nonunit",job,g,hits))
    return dict(prime_count=prime_count,half_power_hits=hits,gcd=g,
                prime_mask_sha256=sha(mask),prime_product_hex=format(P,"x"),
                all_product_hex=format(Z,"x"),
                reverse_sha256=sha(canonical(pieces)))


def singleton_mask(native,E,L,U):
    g,H,N,A,C,_=native
    masks=[]
    for p in (41,4297):
        m=p*p
        need(gcd(E*D,p)==1,"unexpected nonunit singleton denominator")
        w,h=(g*N)%m,(13*H)%m
        cs=(C%m,(C+52*A)%m)
        qr={x*x%p for x in range(1,p)}
        passed=[]
        singular=[]
        for r in range(1,p):
            u2=r*r
            s=[(c*u2-(w-h*u2)**2)%p for c in cs]
            if any(y and y not in qr for y in s):
                continue
            if 0 in s:
                count=0
                for a in range(r,m,p):
                    v2=a*a%m
                    rr=[(c*v2-(w-h*v2)**2)%m for c in cs]
                    count+=all(y==0 or y%p in qr for y in rr)
                need(count==0,"singular branch survives modulo p squared")
                singular.append(r)
            else:
                passed.append(r)
        # For every accepted r both radicands are square units, at every depth.
        masks.append(dict(p=p,accepted=len(passed),singular_rejected=singular,
                          accepted_sha256=sha(canonical(passed)),index=[
                              (r-E*L)*pow(E*D,-1,p)%p for r in passed]))
    pp,qq=(x["p"] for x in masks)
    step=pp*qq
    n=(U-L)//D+1
    quot,tail=divmod(n,step)
    kept=[]
    inverse=pow(pp,-1,qq)
    for a in masks[0].pop("index"):
        for b in masks[1]["index"]:
            kept.append(a+pp*((b-a)*inverse%qq))
    del masks[1]["index"]
    need(len(set(kept))==len(kept)==43120 and
         [x["accepted"] for x in masks]==[20,2156],"singleton CRT mask differs")
    count=quot*len(kept)+sum(a<tail for a in kept)
    need(count==sum(max(0,(n-1-a)//step+1) for a in kept),"signed endpoint count disagrees")
    return dict(moduli=masks,index_period=step,classes=len(kept),blocks=quot,
                tail=tail,exact_local_admitted_addresses=count)


def singleton_adverse(native,E,Q,L,U,M,circle):
    p=308551509340593429377393
    F=190499003*9939733
    need((p-1)%F==0 and F*F>p,"Pocklington product or bound")
    for factor in (190499003,9939733):
        need(factor%2 and all(factor%d for d in range(3,isqrt(factor)+1,2))
             and pow(2,p-1,p)==1 and gcd(pow(2,(p-1)//factor,p)-1,p)==1,
             "Pocklington witness fails")
    table=circle["gates"](native,E,Q,p)
    e=E*p
    N=native[2]
    half=pow(3,2584,p)
    need(p==L+46*D and p<=U and circle["verdict"](table) and gcd(p,M)==1
         and N%e!=0 and half!=p-1,"original singleton false-positive control")
    return dict(index=46,p=p,half_power=half,gates=table,N_mod_e=N%e,
                stock_gcd=1,factored_pocklington_part=F)


def run(root):
    readproj="d13-j1-111361-17-cross-owner-order.py"
    pin(root,readproj)
    atlas=run_path(str(root/readproj))
    checkgates="d13-j1-joined-floor-square/replay.py"
    pin(root,checkgates)
    circle=run_path(str(root/checkgates))
    parent=loads(pin(root,"d13-j1-joined-floor-square/receipt.json"))
    nested=loads(pin(root,"d13-j1-443713-17-capped-order-receipt.json"))
    prior=loads(pin(root,"d13-j1-148417-17-local-order-receipt.json"))
    need(parent["remaining_open"]==44 and parent["partial_key"]==list(KEYS[0])
         and len(parent["partial_states"])==16 and nested["covered_owner_arms"] and
         prior["excluded"] and prior["r"]==25841 and prior["stride"]==D and
         not(prior["prime_half_hits"] or prior["exact_stock_hits"]),
         "incoming ledger or typed order proof differs")

    inputs=root/"D13_j9_mixed1268081_sparse_work"
    base=root/"D13_qp3_lower_phase_transfer"
    floor_path=root/"d13-owner33-global-floor-pub/PROOF.md"
    receiver_path=root/"D13_j9_951473_two_gates/replay.py"
    native=atlas["native_receiver"](inputs,receiver_path)
    g,H,N,A,C,tags=native
    recovered=[atlas["recover"](inputs,base,floor_path,k) for k in KEYS]
    stock,original,*_=recovered[0]
    F,B=original["original_denominator"],original["source_floor"]
    EL,EU=original["original_height"]
    M=stock[31]
    need(sha(format(M,"x").encode())==STOCK and pow(3,2584,M)==M-1 and
         all(gcd(pow(3,5168//p,M)-1,M)==1 for p in (2,17,19))
         and F*B**3>EU and tags==parent["anchors"]==[1694572635,337744603]
         and g*N>13*H*EU**2 and (g*N-13*H*EL**2)**2<C*EL**2,
         "native primitive order, receiver or exact signed height")
    source=[rp[3] for rp in recovered]
    target=[x for x in source[0] if x[0]==1 and x[1] not in ((31,35),(35,31))]
    sibling=source[1]
    need(recovered[1][:2]==(stock,original) and
         [[z,list(role),L,U,d] for z,role,L,U,d in target]==parent["unclosed_state_one_arms"] and
         [(z,role) for z,role,*_ in sibling]==[(1,(31,)),(1,(31,31))],
         "wrong residual native inventory")
    for key,rows in zip(KEYS,(target,sibling),strict=True):
        E=F*key[0]
        Q=atlas["exact"](N,E)
        need(E<EL and gcd(E,M)==1 and gcd(atlas["exact"](Q,M),M)==1,"original stock capacity")
        for z,_,L,U,d in rows:
            need(d==D and L%D==U%D and L%D%323==z and
                 (E*L)%32==(E*U)%32==key[1] and ceil(EL,E)<=L<=U<=EU//E and
                 (C-(13*H*E*L)**2)%27==9,"original signed state or phase")
    need(prior["first"]==first(B,25841) and prior["last"]%D==25841
         and prior["last"]-prior["first"]==(prior["terms"]-1)*D,"old order prefix bounds")
    scope_path=inputs/"scope-replay.py"
    scope=run_path(str(scope_path))
    _,_,_,_,_,_,end30,end31,lanes=scope["authenticate"](inputs)
    archived_cover=run_path(str(base/"replay.py"))["covered_ceiling"]

    def inherited(o,r):
        return max(archived_cover(o,r,D,end30,end31,lanes)+1,atlas["FLOOR"] if o==33 else 0)

    historical,provenance=stock_prefixes(root,M,B)
    current={**historical,**{int(r):h for r,h in parent["carry"].items()},25841:prior["last"]}
    old=current.copy()
    primary,rows1=project(target,B,inherited,current)
    sibling_before,_=project(sibling,B,inherited,current)
    need([x["r"] for x in primary]==[31009,118865,211889,217057] and
         [x["terms"] for x in primary]==[549715,637931,637930,549714] and
         sum(x["terms"] for x in sibling_before)==1240334,"unexpected preflight budget")
    limit=isqrt(max(x["last"] for x in primary))
    basis=prime_basis(limit)
    for job in primary:
        job["evaluation"]=evaluate(job,M,B,basis,limit)
        current[job["r"]]=job["last"]
    secondary,rows2=project(sibling,B,inherited,current)
    need([x["r"] for x in secondary]==[155041,248065] and
         [x["terms"] for x in secondary]==[35665,35666],"unexpected transfer budget")
    for job in secondary:
        job["evaluation"]=evaluate(job,M,B,basis,limit)
        current[job["r"]]=job["last"]
    need(not project(target,B,inherited,current)[0] and
         not project(sibling,B,inherited,current)[0],"pair closure fails")
    # A genuinely omitted terminal address restores a complete projected edge.
    tail=primary[0]
    a=tail["last"]
    dropped=dict(current)
    dropped[tail["r"]]=a-D
    reopen,_=project(target,B,inherited,dropped)
    need(len(reopen)==1 and reopen[0]["first"]==reopen[0]["last"]==a and
         reopen[0]["r"]==tail["r"],"terminal omission did not reopen the exact class")
    L,U=tail["band"]
    q=first(max(reopen[0]["q0"],a+1,ceil(L,a)),tail["partner"])
    need(L<=a*q<=U and N%(F*KEYS[0][0]*a*q)!=0,
         "omitted endpoint adverse fails physical height or nondivisibility")
    residual=[]
    for key,rows in zip(KEYS,(target,sibling),strict=True):
        _,_,L,U,_=next(row for row in rows if row[1]==(31,))
        E=F*key[0]
        Q=atlas["exact"](N,E)
        raw=(U-L)//D+1
        max_primes=0
        size=L
        while size<=M:
            max_primes+=1
            size*=L
        controls=circle["gates"](native,E,Q,L)
        residual.append(dict(key=key,owner=31,L=L,U=U,raw=raw,r=L%D,
                             distinct_owned_primes_upper=max_primes,endpoint_local=controls))
    need(residual[0]["raw"]==23778161465242558 and
         residual[0]["distinct_owned_primes_upper"]==46 and
         [r%D for r in [residual[0]["L"],residual[0]["U"]]]==[273905]*2,
         "remaining singleton bounds")
    # These are unit squares for every lift on the complete primary state.
    E=F*KEYS[0][0]
    Q=atlas["exact"](N,E)
    const=[]
    for p in (17,19):
        x=(g*Q-13*H*E)%p
        rr=[(c-x*x)%p for c in (C,C+52*A)]
        need(all(0<z<p and pow(z,(p-1)//2,p)==1 for z in rr),
             "unexpected state-wide odd-place singularity")
        const.append([p,rr])
    L,U=residual[0]["L"],residual[0]["U"]
    singleton_local=singleton_mask(native,E,L,U)
    adverse=singleton_adverse(native,E,Q,L,U,M,circle)
    return dict(receiver=tags[0],anchors=tags,j=1,state=1,signed_keys_open=44,
                singleton_local=singleton_local,singleton_adverse=adverse,
                both_keys_remain_open=True,carried=old,provenance=provenance,
                primary_key=KEYS[0],primary_jobs=primary,primary_joins=rows1,
                transfer_key=KEYS[1],transfer_before=sibling_before,transfer_joins=rows2,
                transfer_jobs=secondary,prime_cap=limit,prime_table_count=len(basis),
                local_constant_primary=const,singleton_remaining=residual,
                omissions=[dict(r=tail["r"],gap=[a,a],q=q,whole_gcd=None,
                                original_remainder=N%(E*a*q))])


if __name__=="__main__":
    need(len(sys.argv)==2,__doc__)
    sys.stdout.buffer.write(canonical(run(Path(sys.argv[1]).resolve())))
