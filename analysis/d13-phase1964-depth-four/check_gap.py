#!/usr/bin/env python3
"""Exact depth-four gap closure on the already published #3460 phase 1964."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps,loads
from math import gcd,isqrt,prod
from pathlib import Path
from types import SimpleNamespace

from block_skip import jump
from differences import blocks,seed
from multipoint import evaluate_product,scalar

HERE = Path(__file__).resolve().parent
FIXTURE_PIN = '292d6c77e62d7005fd29203481544a854a6176eaeeccab88c9e6b22cdb6ce5b3'
P,QMOD,L47,TAG = 53,4297,47,1964
P4 = P**4
WIDTH = P*L47
RES_MOD = P**5*QMOD*L47
Q_CLASSES = [1141,2107,2190,3156]
P_CLASSES = [2,13,40,51]

INPUTS = {
    "receipt.json": "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "export_f34.py": "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e",
    "upstream-3337-receipt.json": "0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c",
    "pinned-parent.json": "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c",
}

def encode(obj):
    return (dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()

def hashint(n):
    return sha256(format(n,"x").encode()).hexdigest()

def pin(raw,digest):
    if sha256(raw).hexdigest() != digest:
        raise ValueError("Incorrect source digest")
    return raw


def prime(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def residue(u,x,k,v,m):
    u %= m
    return (x*u*u-(v-k*u*u)**2)%m

def square_unit(x,p):
    return pow(x,(p-1)//2,p)==1

def dpoly(u,C,K,V):
    return 2*C*u+4*K*u*(V-K*u*u)

def selectors(f):
    S,C,K,V = (f[n] for n in ("S","C","K","V"))
    assert all(map(prime,(P,QMOD,L47)))
    assert K%P and K%QMOD
    assert TAG!=0 and pow(TAG,12,QMOD)==1
    assert square_unit(TAG,QMOD)
    assert all(square_unit(x,QMOD) for x in (S-TAG,C-TAG,TAG+4*K*V))
    # (V-K*u^2)^2 - TAG*u^2 is quartic with nonzero leading coefficient.
    # Four verified distinct roots exhaust it. No other q-phase is visited.
    assert len(set(Q_CLASSES))==4 and all(
        0<u<QMOD and ((V-K*u*u)**2-TAG*u*u)%QMOD==0 for u in Q_CLASSES)
    assert len(set(P_CLASSES))==4 and all(residue(u,C,K,V,P)==0 for u in P_CLASSES)
    assert [dpoly(u,C,K,V)%P for u in P_CLASSES]==[10,41,12,43]
    assert all(square_unit(residue(u,S,K,V,P),P) for u in P_CLASSES)
    r,step = P_CLASSES,P
    for _ in range(3):
        enlarged = []
        for u in r:
            fval = residue(u,C,K,V,step*P)
            assert fval%step==0
            lift = (-fval//step)*pow(dpoly(u,C,K,V),-1,P)%P
            enlarged.append(u+step*lift)
        r,step = enlarged,step*P
        assert all(residue(u,C,K,V,step)==0 for u in r)
        if step == P**2:
            assert r==[2652,2610,199,157]
    assert step==P4
    unit47 = [u for u in range(1,L47)
              if all(square_unit(residue(u,x,K,V,L47),L47) for x in (S,C))]
    assert unit47==[4,10,14,15,32,33,37,43]
    return r,unit47

def layout(f):
    D,L,U = (f[n] for n in ("D","L","U"))
    S,C,K,V = (f[n] for n in ("S","C","K","V"))
    roots,unit47 = selectors(f)
    step0 = D*P4
    step = step0*QMOD
    assert gcd(D,P*QMOD*L47)==1
    assert step%P4==0 and gcd(step//P4,P)==1 and gcd(step,L47)==1
    for r in roots:
        base = L+D*((r-L)*pow(D,-1,P4)%P4)
        val = residue(r,C,K,V,P4*P)
        assert val%P4==0 and r%P
        A,B = val//P4,dpoly(r,C,K,V)%P
        assert B!=0
        for qclass in Q_CLASSES:
            first = base+step0*((qclass-base)*pow(step0,-1,QMOD)%QMOD)
            n = (U-first)//step+1
            last = first+step*(n-1)
            assert n>0 and first-step<L<=first<=last<=U<last+step
            assert (first-L)%D==0 and first%P4==r and first%QMOD==qclass
            assert f["elo"]<=f["E"]*first<=f["E"]*last<=f["ehi"]
            assert f["E"]*first%32==f["E"]*last%32==17
            assert (first-r)%P4==0
            lead0 = (A+B*((first-r)//P4))%P
            dlead = B*(step//P4)%P
            mask = [j for j in range(WIDTH)
                    if (first+step*j)%L47 in unit47 and square_unit(lead0+j*dlead,P)]
            # An independent exact check of the modular gate over its full local period.
            mask2 = []
            for j in range(WIDTH):
                u = first+step*j
                val = residue(u,C,K,V,P4*P)
                assert val%P4==0
                if square_unit(val//P4,P) and all(
                        square_unit(residue(u,x,K,V,L47),L47) for x in (S,C)):
                    mask2.append(j)
            assert mask==mask2 and len(mask)==208
            yield dict(root=r,qclass=qclass,first=first,step=step,n=n,last=last,
                       lead=lead0,dlead=dlead,mask=mask)

def controls(f,full,Q):
    row = next(layout(f))
    M = int(f["stock"],16)
    _,unit47 = selectors(f)
    first,step = row["first"],row["step"]
    lower = row["mask"][0]
    veto = next(j for j in range(WIDTH)
                if (first+step*j)%L47 in unit47 and
                pow(row["lead"]+j*row["dlead"],(P-1)//2,P)==P-1)
    assert lower!=veto and veto not in row["mask"]
    result = []
    K,V = 13*full["F"]*full["G"]*f["E"],full["g"]*Q
    for i in (lower,veto):
        u = first+step*i
        tnum = V-K*u*u
        assert f["L"]<=u<=f["U"] and (u-f["L"])%f["D"]==0
        assert f["E"]*u%32==17 and tnum>0
        assert (full["sigma"]-full["L0"]**2)*u*u<=tnum*tnum<=(full["sigma"]-full["L1"]**2)*u*u
        assert full["t0"]*u<=V<=full["t1"]*u
        assert full["V0"]*u<=V+K*u*u<=full["V1"]*u
        remainder = full["N"]%(f["E"]*u)
        assert remainder!=0 and remainder==f["E"]*(Q%u)
        assert gcd(u,M)==1
        result.append(dict(index=i,u=u,E_u=f["E"]*u,N_mod_E_u=remainder,
                           lead=(row["lead"]+row["dlead"]*i)%P,
                           accepted_local=i==lower))
    return result

def derive(path):
    if path.is_dir():
        raw = {n:(path/n).read_bytes() for n in INPUTS}
    else:
        raw = {n:s.encode() for n,s in loads(path.read_bytes()).items()}
    for name,digest in INPUTS.items():
        pin(raw[name],digest)
    r = loads(raw["receipt.json"])
    state,owner,L,U,D = r["unclosed_state_one_arms"][0]
    assert (r["j"],r["partial_key"],state,owner,D)==(1,[443713,17],1,[31],279072)
    M = dict((o,int(h,16)) for o,h in loads(raw["stocks.json"]))[31]
    assert hashint(M)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    archive = b64decode("".join(loads(raw["pinned-parent.json"])["base64"]),validate=True)
    env = {"__name__":"pinned_exporter"}
    exec(compile(raw["export_f34.py"],"export_f34.py","exec"),env)
    fields = env["fields"](SimpleNamespace(read_bytes=lambda: archive))
    stock = [int(x,16)**e for x,e in literal_eval(fields["compact_stock.txt"].decode())]
    assert M==stock[31]
    full = env["compute"](fields,loads(raw["upstream-3337-receipt.json"]))
    E = r["denominator"]*443713
    Q,remainder = divmod(full["N"],E)
    assert remainder==0 and Q%M==0 and gcd(Q//M,M)==1
    elo,ehi = r["height"]
    assert E*(L-D)<elo<=E*L<=E*U<=ehi<E*(U+D) and E*L%32==17 and (U-L)%D==0
    S,C,K,V = full["sigma"],full["sigma"]+52*full["A"],13*full["F"]*full["G"]*E,full["g"]*Q
    f = dict(key=r["partial_key"],state=state,owner=owner,phase=TAG,depth=4,
             stock=format(M,"x"),L=L,U=U,D=D,E=E,elo=elo,ehi=ehi,
             quotient_sha256=hashint(Q),S=S%RES_MOD,C=C%RES_MOD,K=K%RES_MOD,V=V%RES_MOD)
    f["controls"] = controls(f,full,Q)
    return f

def block_number(n,j):
    return max(0,(n-1-j)//WIDTH+1)

def direct_fold(first,step,n,mask,M):
    count = 0
    value = 1
    stride = step*WIDTH
    for j in mask:
        c = block_number(n,j)
        count += c
        start = first+step*j
        for k in range(0,c,128):
            value = value*prod(range(start+k*stride,start+min(k+128,c)*stride,stride))%M
    return count,value

def flow(f,rows):
    M = int(f["stock"],16)
    assert gcd(M,P*QMOD*L47)==1
    assert (f["key"],f["state"],f["owner"],f["phase"],f["depth"])==([443713,17],1,[31],TAG,4)
    assert hashint(M)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    first_row = rows[0]
    for probe in f["controls"]:
        i,u = probe["index"],probe["u"]
        assert 0<=i<first_row["n"] and u==first_row["first"]+i*first_row["step"]
        assert (i%WIDTH in first_row["mask"])==probe["accepted_local"]
        assert residue(u,f["C"],f["K"],f["V"],P4*P)==P4*probe["lead"]
        assert all(square_unit(residue(u,x,f["K"],f["V"],L47),L47) for x in (f["S"],f["C"]))
        assert u%QMOD==first_row["qclass"] and gcd(u,M)==1
        assert 0<probe["N_mod_E_u"]<f["E"]*u and probe["N_mod_E_u"]%f["E"]==0
    aggregate,count = 1,0
    records = []
    for row in rows:
        first,step,n,mask = (row[k] for k in ("first","step","n","mask"))
        full,tail = divmod(n,WIDTH)
        end_mask = [j for j in mask if j<tail]
        factors = [(first+step*j,step*WIDTH) for j in mask]
        initial = seed(factors,M)
        dense,terminal = blocks(initial,M,full,1)
        assert terminal==jump(initial,full,M) and jump(terminal,-full,M)==initial
        nodes = [0,full//2,full-1]
        points,_ = evaluate_product(factors,nodes,M,audit=True)
        assert points==tuple(jump(initial,k,M)[0] for k in nodes)
        assert points==tuple(scalar(factors,k,M) for k in nodes)
        value = dense[0]*prod(first+step*(full*WIDTH+j) for j in end_mask)%M
        size = full*len(mask)+len(end_mask)
        assert direct_fold(first,step,n,mask,M)==(size,value)
        assert gcd(value,M)==1
        actual_lo = first+step*mask[0]
        end_index = max(j+WIDTH*(block_number(n,j)-1) for j in mask)
        actual_hi = first+step*end_index
        assert f["L"]<=actual_lo<=actual_hi<=f["U"]
        if not records:
            short_size,short_value = direct_fold(first,step,end_index,mask,M)
            assert short_size==size-1 and short_value!=value
            omitted = dict(root=row["root"],qclass=row["qclass"],u=actual_hi,
                           changed_residue_sha256=hashint(short_value))
        aggregate = aggregate*value%M
        count += size
        records.append(dict(root=row["root"],qclass=row["qclass"],first=first,step=step,
                            n=n,groups=full,tail=len(end_mask),count=size,
                            physical_u_inclusive=[actual_lo,actual_hi],
                            residue=format(value,"x"),gcd=gcd(value,M)))
    assert gcd(aggregate,M)==1
    return dict(phase=TAG,depth=4,rows=records,count=count,residue=format(aggregate,"x"),
                gcd=gcd(aggregate,M),omitted_endpoint=omitted,controls=f["controls"])

def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path)
    p.add_argument("--expect",type=Path)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--plan",action="store_true")
    mode.add_argument("--emit-fixture",action="store_true")
    opts = p.parse_args()
    if opts.emit_fixture:
        if not opts.inputs:
            p.error("--emit-fixture requires --inputs")
        print(encode(derive(opts.inputs)).decode(),end="")
        return
    raw=pin((HERE/"fixture.json").read_bytes(),FIXTURE_PIN)
    f=loads(raw)
    if opts.inputs and encode(derive(opts.inputs))!=raw:
        raise SystemExit("Original fixture regeneration differs")
    rows=list(layout(f))
    assert len(rows)==16 and len({(r["root"],r["qclass"]) for r in rows})==16
    count=sum(block_number(r["n"],j) for r in rows for j in r["mask"])
    if opts.plan:
        print(encode(dict(phase=TAG,depth=4,rows=len(rows),candidate_addresses=count)).decode(),end="")
        return
    result=flow(f,rows)
    assert result["count"]==count
    body=encode(result)
    if opts.expect and body!=opts.expect.read_bytes():
        raise SystemExit("Exact depth-four receipt differs")
    print(body.decode(),end="")

if __name__=="__main__":
    main()
