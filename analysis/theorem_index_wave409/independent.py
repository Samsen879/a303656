"""Independent sparse certificate for the original D13 (693617,17), j=9."""
from argparse import ArgumentParser
from ast import literal_eval
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations, combinations_with_replacement
from json import dumps, loads
from lzma import decompress
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile


KEY = (693617, 17)
M, P = 3**19, 32*323
D = M*P
ORDERS = {29:2448, 30:2736, 31:5168, 32:7344, 33:8208, 35:46512}
PINS = {
    "projection.xz": "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "order-caps.zip": "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "block30-fold.json": "0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
    "block30-tail.json": "b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b",
    "block31-fold.json": "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7",
    "block33-fold.json": "a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
    "block33-scope.json": "461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "signed-bounds.json": "3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "signed-route.json": "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
RECEIPTS = {
    3035:"5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244",
    3038:"f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de",
    3041:"5d5a6d4b67d34f23b02d1f52e29f3972f80b00c62af83e825955aea4f36542c1",
    3044:"134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29",
    3048:"8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac",
    3052:"1068091a8934d611bdf1375f7f27b6000bfe3e58b60d7a4df6fc103987c3bfae",
    3056:"cae6fbf6ea47a942eb281e49d618a11f338dae0d7094e0daaaa5e84c97c20487",
}


def sha(data):
    return sha256(data).hexdigest()


def pin(path, digest):
    data = path.read_bytes()
    assert sha(data) == digest, path
    return data


def ihash(n):
    return sha(format(n,"x").encode())


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def ceil(a,b):
    return -((-a)//b)


def first(lo,r,step):
    return lo+(r-lo)%step


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n)


def primes(n):
    result=[]
    p=2
    while p*p<=n:
        if n%p==0:
            result.append(p)
            while n%p==0:
                n//=p
        p+=1
    return result+[n] if n>1 else result


def phi3(n):
    ps=primes(n)
    top=bottom=1
    for k in range(len(ps)+1):
        v=prod(3**(n//prod(x))-1 for x in combinations(ps,k))
        if k%2:
            bottom*=v
        else:
            top*=v
    q,r=divmod(top,bottom)
    assert r==0
    return q


def stock_origin(g, H, N, sigma, F, E, stocks, e_bounds, archive):
    # Read only the native pinned arithmetic constants. No search module executes.
    with ZipFile(BytesIO(archive)) as z:
        raw=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    levels=(
        "interpolated_phases","mixed_and_phase49","residual_classes",
        "inverse_square_axis","signed_height_phase","weighted_complement",
        "192bit_order_factors","primitive_divisor_gap","common_order_bridge")
    proof=None
    for name in levels:
        with ZipFile(BytesIO(raw)) as z:
            if name=="primitive_divisor_gap":
                proof=z.read("verify_192bit_order_factors.py").decode()
            raw=z.read("D13_fixed_U_"+name+".zip")
    with ZipFile(BytesIO(raw)) as z:
        packed=z.read("D13_fixed_U_linked_slopes_13adic.zip")
        bridge_archive=z.read("D13_fixed_U_shallow_top_complement.zip")
    with ZipFile(BytesIO(bridge_archive)) as z:
        bridge=z.read("bridge_case.json")
    assert sha(bridge)=="a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
    lower,upper=e_bounds
    left,right=(int(x,16) for x in loads(bridge)["bridge"])
    assert left<right<0
    S=g*H*N
    def bracket(L):
        rad=sigma-L*L
        assert rad>0
        def sign(k):
            tr=g*k*k-13*H*N
            assert tr>0
            diff=tr*tr-rad*k*k
            return (diff>0)-(diff<0)
        k=(isqrt(rad)+isqrt(rad+52*S))//(2*g)
        if sign(k+1)<=0:
            k+=1
        assert sign(k)<=0<sign(k+1)
        return k,k+int(sign(k)<0)
    kmin=bracket(left)[1]
    kmax=bracket(right)[0]
    assert lower==ceil(N,kmax) and upper==N//kmin
    assert (lower-1)*kmax<N<=lower*kmax and upper*kmin<=N<(upper+1)*kmin
    print("Exact signed bridge endpoints from adjacent integer radicands PASS")
    with ZipFile(BytesIO(packed)) as z:
        raw=z.read("compact_stock.txt")
    assert sha(raw)=="5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
    q=[(int(p,16),e) for p,e in literal_eval(raw.decode())]
    assert len(q)==37 and q[0]==(17,2)
    f=[p**e for p,e in q]
    assert prod(f)==(3**69768+1)//2 and H==f[34]*f[36]
    assert all(gcd(a,b)==1 for a,b in combinations(f,2))
    # Trial prime base and checked elliptic-order lifts for the overheight block.
    chain=loads(next(line.split('"',2)[1] for line in proof.splitlines()
                     if line.startswith('chain=json.loads("')))
    p0=chain[-1][-1]
    assert p0==201233 and primes(p0)==[p0]
    for n,a,b,x,y,p in reversed(chain):
        u=isqrt(isqrt(n))
        u+=u**4<n
        assert p==p0 and n%2 and n%3 and p>(u+1)**2
        assert gcd(4*a**3+27*b*b,n)==1 and (y*y-x*x*x-a*x-b)%n==0
        # Maintain affine points using invertible slopes. A zero sum is
        # checked in the original ring, so all reductions see the identity.
        Q=None
        def add(U,V):
            if U is None or V is None:
                return V if U is None else U
            r,s=U
            t,w=V
            if r==t:
                if (s+w)%n==0:
                    return None
                assert s==w
                slope=(3*r*r+a)*pow(2*s,-1,n)%n
            else:
                slope=(w-s)*pow(t-r,-1,n)%n
            X=(slope*slope-r-t)%n
            return X,(slope*(r-X)-s)%n
        for bit in bin(p)[2:]:
            Q=add(Q,Q)
            if bit=="1":
                Q=add(Q,(x,y))
        assert Q is None
        p0=n
    assert p0==f[28]>upper
    anchor_q, anchor_p2, anchor_p3 = (
        797493430081,18989666581892763852612577,55432752090077377)
    # Pocklington: the excluded p2 is a prime, so a proper factor
    # cannot enter the original window without the height obstruction.
    pp=(14022781,7717664509)
    assert all(primes(x)==[x] for x in pp)
    assert (anchor_p2-1)%prod(pp)==0 and prod(pp)**2>anchor_p2
    assert pow(2,anchor_p2-1,anchor_p2)==1
    assert all(gcd(pow(2,(anchor_p2-1)//p,anchor_p2)-1,anchor_p2)==1 for p in pp)
    stripped={29:(1326817,689735055169),32:(1069228162081,),
              33:(2084833,),35:(3650447809,)}
    known=prod(f[:28])*prod(prod(x) for x in stripped.values())
    raw_residual=prod(stocks.values())*anchor_q*anchor_p2*anchor_p3
    assert gcd(known,raw_residual)==1 and N==f[28]*known*raw_residual
    assert F==anchor_q*anchor_p3 and known%KEY[0]==0 and E*anchor_p2>upper
    for b,x in stocks.items():
        assert f[b]==x*prod(stripped.get(b,()))*gcd(f[b],anchor_q*anchor_p2*anchor_p3)
        assert phi3(ORDERS[b])%f[b]==0 and gcd(f[b],ORDERS[b])==1
    remainder, r=divmod(N,E)
    assert r==0 and remainder==f[28]*(known//KEY[0])*anchor_p2*prod(stocks.values())
    print("Exact quotient stock partition and overheight block-28 certificate PASS")


def consecutive(records,count):
    next_index=0
    pins=set()
    for row in sorted(records,key=lambda r:r["indices"]):
        b,e=row["indices"]
        assert b==next_index<e<=count and row["receipt_sha256"] not in pins
        next_index=e
        pins.add(row["receipt_sha256"])
    assert next_index==count
    return pins


def old_covers(data,stocks,floor):
    hand,bounds,scope=(data[k] for k in ("handoff.json","signed-bounds.json","block33-scope.json"))
    folds={k:data[f"block{k}-fold.json"] for k in (30,31,33)}
    for k,r in folds.items():
        assert [r["phase"],r["key"],r["whole_branch_gcd"]]==[9,[1,17],1]
        assert hand["blocks"][str(k)]==dict(
            covered=r["covered_count"],gaps=[],whole_gcd=1,fold_sha256=PINS[f"block{k}-fold.json"])
    h30=bounds["factor_intervals"]["30"]
    start30=first(floor,1,5472)
    assert [h30["first"],h30["step"],h30["last"]]==[
        start30,5472,start30+(h30["count"]-1)*5472]
    assert h30["count"]==folds[30]["covered_count"]
    assert folds[30]["coverage"]==[[0,h30["count"]]] and not folds[30]["gaps"]
    consecutive(folds[30]["interval_receipts"],h30["count"])
    tail=data["block30-tail.json"]
    assert tail["last"]==h30["last"] and tail["indices"][1]==h30["count"]
    assert tail["block30_sha256"]==ihash(stocks[30])
    assert folds[30]["tile_sha256"]["23"]==PINS["block30-tail.json"]
    assert gcd(int(tail["primary"]["product_hex"],16),stocks[30])==1
    c31=crt(crt(5,9,17,32),288,1,323)
    length=folds[31]["covered_count"]
    last31=first(floor,c31,93024)+(length-1)*93024
    assert c31==56849 and last31==bounds["block31_floor"]-93024==373968869086193
    assert last31<=isqrt(bounds["u_raw_inclusive"][1])<last31+93024
    assert folds[31]["block31_sha256"]==ihash(stocks[31])
    assert folds[31]["coverage"]==[[0,length]] and not folds[31]["gaps"]
    consecutive(folds[31]["interval_receipts"],length)
    h33={}
    seen=set()
    total=0
    for lane in scope["lanes"]:
        r=lane["x_mod17"]
        residue=crt(1,16416,r,17)
        a=first(floor,residue,279072)
        cnt=lane["count"]
        h33[r]=a+(cnt-1)*279072
        assert [lane["residue"],lane["step"],lane["first"],lane["last"]]==[residue,279072,a,h33[r]]
        covered=folds[33]["lanes"][str(r)]
        assert covered["coverage"]==[[0,cnt]] and not covered["gaps"]
        ids=consecutive(covered["receipts"],cnt)
        assert not seen&ids
        seen|=ids
        total+=cnt
    assert set(h33)=={2,3,4,5,12,13,14,15} and len(seen)==160
    assert total==folds[33]["covered_count"]==10711829063
    P33=int(folds[33]["covered_product_hex"],16)
    assert gcd(P33,stocks[33])==1 and ihash(P33)==folds[33]["covered_product_sha256"]
    print("Inherited stock progression endpoints and complete partitions PASS")
    return h30["last"],last31,h33


def orders_geometry(proj, E, u3, lo, hi, B, gate17, gate19, old, stocks):
    h30,h31,h33=old
    floor={b:first(B,1,o) for b,o in ORDERS.items()}
    s32=KEY[1]*pow(E,-1,32)%32
    assert (u3%9,s32)==(1,1)
    edges=[(b,) for b in ORDERS]+list(combinations_with_replacement(ORDERS,2))
    assert all(D%gcd(*(ORDERS[b] for b in e))==0 for e in edges)
    live,removed={},{}
    possible={}
    for r in range(323):
        if r%17 not in gate17 or r%19 not in gate19:
            continue
        residue=crt(crt(r,323,s32,32),P,u3,M)
        a=first(lo,residue,D)
        last=a+D*((hi-a)//D)
        n=(last-a)//D+1
        hits,dead=set(),set()
        for edge in edges:
            minimum=prod(floor[b] for b in edge)
            if residue%gcd(*(ORDERS[b] for b in edge))!=1 or first(max(lo,minimum),residue,D)>hi:
                continue
            assert minimum<=lo
            for o in {edge,edge[::-1]}:
                if len(o)==1:
                    tests=[(o[0],None,hi)]
                else:
                    i,j=o
                    tests=[(i,j,min(isqrt(hi),hi//floor[j])),(j,i,hi//floor[i])]
                caught=set()
                for b,partner,limit in tests:
                    if b==30 and limit<=h30:
                        caught.add(30)
                    if b==31 and partner!=31 and (u3%9,s32)==(5,17) and limit<=h31:
                        caught.add(31)
                    if b==33 and (partner is None or ORDERS[partner]%17==0) and limit<=h33.get(r%17,0):
                        caught.add(33)
                if caught:
                    dead |= caught
                else:
                    hits.add(o)
        assert n>0 and (hits or dead) and (a-D<lo<=a<=last<=hi<last+D)
        possible[r]=n
        if hits:
            oriented=sorted(hits)
            sg={tuple(sorted(e)) for e in hits}
            cover=minimum_cover(sg,stocks)
            live[r]=(a,last,n,oriented,cover)
        else:
            removed[r]=dict(r=r,first=a,addresses=n,cover_blocks=sorted(dead))
    # Only now compare the independently constructed residue sets with projection evidence.
    win=next(w for w in proj["windows"] if [w["s"],w["phase"]]==list(KEY))
    assert win["physical"]==[lo,hi]
    assert len(win["states"])==len(possible) and {v[0]:v[-1][8] for v in win["states"]}==possible
    assert len(live)==84 and len(removed)==56 and sum(possible.values())==win["counts"][8]==49470768408
    return live,removed


def minimum_cover(edges,stocks):
    good=[]
    v=list(sorted(stocks))
    for mask in range(1,1<<len(v)):
        blocks=tuple(b for i,b in enumerate(v) if (mask>>i)&1)
        if all(set(blocks).intersection(e) for e in edges):
            good.append((sum(stocks[b].bit_length() for b in blocks),blocks))
    return min(good)[1]


def gate_tables(g,H,N,A,sigma,E):
    def sq(p):
        return {z*z%p for z in range(p)}
    def unit(p,base):
        assert gcd(p,base)==1
        good=set()
        squares=sq(p)
        gN,h,low,high=g*N%p,13*H%p,sigma%p,(sigma+52*A)%p
        for u in range(1,p):
            e2=(base*u)**2%p
            # Cleared denominator gives the same square criterion.
            t=gN-h*e2
            if all((C*e2-t*t)%p in squares for C in (low,high)):
                good.add(u)
        return good
    nine=(11,23,31,37,41,47,61,79,89)
    assert (52*A)%41**2!=0
    gates={p:unit(p,E) for p in nine+(7,13,19,29,53,43)}
    for u in tuple(gates[41]):
        e=E*u
        T=(g*N*pow(e,-1,41)-13*H*e)%41
        if (sigma-T*T)%41==0:
            gates[41].remove(u)
    q=N//E
    assert E%17==0 and E%289 and N%289==0 and N%4913 and q%17==0
    assert sigma%17==9 and (sigma+52*A)%4913==289
    scaled={}
    for u in range(1,17):
        T=(g*q*pow(u,-1,4913)-13*H*E*u)%4913
        raw=(sigma+52*A-T*T)%4913
        assert T%17==0 and raw%289==0
        w=E//17*u
        upper=(1-(g*(N//289)*pow(w,-1,17)-13*H*w)**2)%17
        assert raw//289==upper and (sigma-T*T)%17==9
        scaled[u]=upper
    gate17={u for u,h in scaled.items() if h in sq(17)}
    assert sorted(gate17)==[1,2,4,6,8,9,11,13,15,16]
    e43=unit(43,1)
    assert {E*u%43 for u in gates[43]}==e43 and gates[43]!=e43 and E%43==4
    assert (g*N%43,13*H%43,sigma%43,(sigma+52*A)%43)==(24,1,42,29)
    print("Native 17^3, translated 43 and mod-41 zero control PASS")
    return gates,gate17,e43,nine


def wheel(keys,gates):
    m,values=1,[0]
    for p in keys:
        values=[crt(u,m,v,p) for u in values for v in sorted(gates[p])]
        m*=p
    return m,values


def sparse(a,n,left,right):
    m,uu=left
    q,vv=right
    assert 0<n<=m*q
    im=pow(D,-1,m)
    iq=pow(D*m,-1,q)
    ord1=sorted((v-a)*iq%q for v in vv)
    orbit=ord1+[x+q for x in ord1]
    out=[]
    for r in uu:
        z=(r-a)*im%m
        count=(n-1-z)//m+1
        if count>0:
            base=z*pow(m,-1,q)%q
            out.extend(z+m*(j-base) for j in orbit[bisect_left(orbit,base):bisect_left(orbit,base+count)])
    out.sort()
    assert len(out)==len(set(out)) and all(0<=i<n for i in out)
    return out


def fold(values,m):
    row=[x%m for x in values]
    while len(row)>1:
        row=[row[i]*row[i+1]%m for i in range(0,len(row)-1,2)]+(row[-1:] if len(row)%2 else [])
    return row[0] if row else 1


def ledger(proj,scope,previous,live):
    keys={(w["s"],w["phase"]) for w in proj["windows"]}
    op={tuple(w["key"]) for w in scope["keys"] if w["status"]=="open"}
    assert len(keys)==74 and len(op)==54 and op<=keys
    pre={tuple(w["key"]) for w in previous[3035]["scope_map"]}
    assert len(pre)==50 and pre<op
    op=pre
    for i,num in enumerate((3035,3038,3041,3044,3048,3052),1):
        receipt=previous[num]
        entries=([receipt["selected"]] if num==3035 else
                 [r for r in receipt["shortlist"] if r["status"]=="signed_key_excluded"] if num==3041 else
                 receipt["windows"])
        closed={tuple(r["key"]) for r in entries}
        assert all(r["status"]=="signed_key_excluded" for r in entries)
        assert closed<=op and len(closed)==(1 if num==3035 else 2)
        op-=closed
        assert len(op)==51-2*i
    carry=previous[3052]["cover_control"]
    assert tuple(carry["key"])==KEY and carry["stock_tests"]==0 and carry["status"]=="open_metadata_only"
    retained={r["r"]:r for r in carry["retained_bands"]}
    assert set(retained)==set(live)
    for r,(a,last,n,edges,cover) in live.items():
        src=retained[r]
        assert (src["first"],src["addresses"],tuple(src["cover"]["blocks"]))==(a,n,cover)
    assert KEY in op and len(op)==39
    assert len(op-{KEY})==38
    print("Pinned ledger 39 -> 38; sorted remaining keys sha256",sha(canonical(sorted(op-{KEY}))))


def main(args):
    prior={int(k):Path(v) for k,v in (s.split("=",1) for s in args.prior)}
    previous={k:loads(pin(prior[k]/"receipt.json",d)) for k,d in RECEIPTS.items()}
    receipt=previous[3056]
    scope=loads(pin(args.scope,"0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"))
    data={k:pin(args.inputs/k,d) for k,d in PINS.items()}
    archive=data.pop("order-caps.zip")
    raw=decompress(data.pop("projection.xz"))
    assert sha(raw)=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    proj=loads(raw)
    data={k:loads(v) for k,v in data.items()}
    hand=data["handoff.json"]
    F,B=hand["denominator"],hand["prime_floor"]
    el,eu=hand["e_inclusive"]
    s,sign=KEY
    E=F*s
    lo,hi=ceil(el,E),eu//E
    assert B==296728550909 and B>89 and E<el and E*B**3>eu and gcd(E,D//323)==1
    assert hand["prime_floor_proof_sha256"]==PINS["order-caps.zip"]
    assert hand["signed_bounds_sha256"]==PINS["signed-bounds.json"] and [el,eu]==data["signed-bounds.json"]["e_inclusive"]
    assert (lo,hi)==(197383160828011318234475,201628153655262053371237)
    stocks={k:int(v,16) for k,v in data["stocks.json"]}
    assert stocks.keys()==ORDERS.keys()
    all_stocks=prod(stocks.values())
    for b,o in ORDERS.items():
        n=stocks[b]
        assert gcd(n,all_stocks//n)==1 and pow(3,o,n)==1
        assert all(gcd(pow(3,o//p,n)-1,n)==1 for p in primes(o))
    recv=prior[3038]/"replay.py"
    pin(recv,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    # Only the authenticated anchor reconstruction is shared with #3038.
    g,H,N,A,sigma,tags=run_path(str(recv))["receiver"](args.inputs,{"prime_divisors":primes})
    assert H==phi3(15504)*(phi3(139536)//5302369) and phi3(139536)%5302369==0
    assert 2*H*N==3**69768+1 and ihash(N)==hand["original_N_sha256"]
    assert tags==[1694572635,337744603]
    stock_origin(g,H,N,sigma,F,E,stocks,(el,eu),archive)
    assert gcd(E,all_stocks)==1
    gates,gate17,e43,nine=gate_tables(g,H,N,A,sigma,E)
    assert sorted(gates[43])==receipt["allowed43_u"]
    assert sorted(e43)==previous[3052]["mod43_allowed_e"]
    inherited=dict(data["signed-route.json"]["gate_data"])
    for p in nine+(7,13,19):
        assert {s*u%p for u in gates[p]}==set(inherited[p])
    # Solve the actual j=9 residue, digit by digit from the pinned oriented root.
    r=proj["root"][str(sign)]%3
    C,c=(sigma-3**18)%M,(13*H)%M
    for j in range(1,19):
        good=[r+d*3**j for d in range(3) if (C-(c*(r+d*3**j))**2)%3**(j+1)==0]
        assert len(good)==1
        r=good[0]
    assert r==772140047 and r==(proj["root"][str(sign)]*(1+3**18))%M
    u3=r*pow(E,-1,M)%M
    old=old_covers(data,stocks,B)
    live,dead=orders_geometry(proj,E,u3,lo,hi,B,gate17,gates[19],old,stocks)
    ledger(proj,scope,previous,live)
    assert [dead[r] for r in sorted(dead)]==receipt["inherited_covered_bands"]
    assert sum(b["addresses"] for b in dead.values())==19788307363
    assert set(dead).isdisjoint(live) and len(live)+len(dead)==140
    omitted_values=set(live)|set(dead)
    omitted_values.remove(min(live))
    assert len(omitted_values)==139
    signature=sorted({tuple(sorted(e)) for *_,edges,_ in live.values() for e in edges})
    assert [list(e) for e in signature]==receipt["original_allocation_signature"]
    assert minimum_cover(signature,stocks)==(29,32)
    assert [e for e in signature if 29 not in e]==[(31,32),(32,35)]
    distinct={tuple(sorted(e)) for e in live[35][3]}
    assert {(29,),(31,32),(32,35)}<=distinct
    assert set(live[35][4])=={29,32}
    print("Band 35 missing-block control: omitting 29 misses singleton; omitting 32 misses (31,32) and (32,35)")
    assert min(live)==6 and dead[min(dead)]["r"]==2
    assert e43-gates[43] and gates[43]-e43
    joined={b["band"]["r"]:b for b in receipt["bands"]}
    assert len(joined)==len(receipt["bands"])==len(live) and set(joined)==set(live)
    # Deliberately use a different wheel split from the author.
    ar=(11,23,31,37,41)
    br=tuple(p for p in nine if p not in ar)
    W,V=wheel(ar,gates),wheel(br,gates)
    print("Independent wheels",[(m,len(v)) for m,v in (W,V)])
    grouped=defaultdict(lambda:[0,0,0,0,0,0,0])
    stream=defaultdict(sha256)
    products=defaultdict(list)
    controls={}
    for r0,(a,last,n,edges,cover) in sorted(live.items()):
        expect=joined[r0]
        assert expect["band"]==dict(r=r0,first=a,addresses=n,
                                    orientations=[dict(edge=list(e),first=a) for e in edges])
        assert expect["last"]==last and tuple(expect["cover"]["blocks"])==cover
        assert {tuple(edge) for edge,b in expect["cover"]["witnesses"] if b in edge and b in cover}=={
            tuple(sorted(e)) for e in edges}
        i0=sparse(a,n,W,V)
        def filt(ids,*pp):
            return [i for i in ids if all((a+D*i)%p in gates[p] for p in pp)]
        i1=filt(i0,7,13)
        i2=filt(i1,29)
        i3=filt(i2,53)
        i4=filt(i3,43)
        hist=Counter((a+D*i)%43 for i in i3)
        assert [len(v) for v in (i0,i1,i2,i3,i4)]==expect["counts"]
        assert [list(x) for x in sorted(hist.items())]==expect["mod43_histogram"]
        assert sha(canonical(i4))==expect["candidate_indices_sha256"]
        for i in i3:
            u=a+D*i
            y=u%43
            if (y in e43)!=(y in gates[43]):
                kind="lost" if y in gates[43] else "added"
                if kind not in controls and (r0,i) not in {(v["r"],v["i"]) for v in receipt["controls"]}:
                    e=E*u
                    assert el<=e<=eu and e%32==sign and e%M==r
                    x=e%43
                    T=(24*pow(x,-1,43)-x)%43
                    controls[kind]=(r0,i,y,x,((42-T*T)%43,(29-T*T)%43),N%e!=0)
        # This bounded oracle uses the original u coordinates, independent of wheel selection.
        for check in expect["direct_controls"]:
            j,k=check["indices"]
            hits=[i for i in range(j,k) if (a+D*i)%17 in gate17 and
                  all((a+D*i)%p in gates[p] for p in gates)]
            assert hits==check["passing"] and hits==[i for i in i4 if j<=i<k]
        mod=prod(stocks[b] for b in cover)
        values=[a+D*i for i in i4]
        for u in values:
            assert lo<=u<=hi and el<=E*u<=eu and E*u%32==sign and E*u%M==r
            assert gcd(u,mod)==1
        residue=fold(values,mod)
        assert gcd(residue,mod)==expect["product_gcd"]==1
        assert format(residue,"x")==expect["product_residue_hex"]
        products[cover].append(residue)
        sub=sha256()
        for i,u in zip(i4,values):
            row=canonical([r0,i,u,1])
            sub.update(row)
            stream[cover].update(row)
        assert sub.hexdigest()==expect["stock_stream_sha256"]
        stats=grouped[cover]
        stats[0]+=1
        stats[1]+=n
        for k,x in enumerate(expect["counts"],2):
            stats[k]+=x
    for item in receipt["groups"]:
        cover=tuple(item["blocks"])
        v=grouped[cover]
        assert v==[item["bands"],item["signed_addresses"],*item["counts"]]
        modulus=prod(stocks[b] for b in cover)
        residue=fold(products[cover],modulus)
        assert ihash(modulus)==item["modulus_sha256"]
        assert format(residue,"x")==item["product_residue_hex"]
        assert gcd(residue,modulus)==item["product_gcd"]==1
        assert stream[cover].hexdigest()==item["stock_stream_sha256"]
        print("Group",cover,v,"group product gcd",gcd(residue,modulus),
              "residue hex sha256",ihash(residue))
    assert set(controls)=={"lost","added"}
    assert sum(v[-1] for v in grouped.values())==receipt["admitted"]==22236
    assert receipt["unresolved"]==[] and receipt["open_after"]==38
    print("Live / inherited",len(live),len(dead),"missing-band control",min(live),live[min(live)][2])
    print("Untranslated mod-43 adverse controls",controls)
    print("Signed original (693617,17), j=9 exact independent replay PASS")


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",required=True,type=Path)
    p.add_argument("--scope",required=True,type=Path)
    p.add_argument("--prior",action="append",required=True,metavar="PR=DIR")
    main(p.parse_args())
