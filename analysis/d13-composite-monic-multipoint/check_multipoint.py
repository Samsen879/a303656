#!/usr/bin/env python3
"""Replay an exact sparse batch on the authentic #3453 parent 199."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from time import perf_counter
from types import SimpleNamespace

from multipoint import evaluate_product, scalar, digest, self_test

HERE = Path(__file__).resolve().parent
FIXTURE_PIN = '8a63e4751f034edac2293cb1d1a0196c8f62dc8731853c008d08b70aaa89cbd8'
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

def derive(path):
    if path.is_dir():
        raw = {n:(path/n).read_bytes() for n in INPUTS}
    else:
        raw = {n:s.encode() for n,s in loads(path.read_bytes()).items()}
    for name,digest in INPUTS.items():
        pin(raw[name],digest)
    r = loads(raw["receipt.json"])
    state, owner, L, U, D = r["unclosed_state_one_arms"][0]
    assert (r["j"],r["partial_key"],state,owner,D) == (1,[443713,17],1,[31],279072)
    M = dict((index,int(value,16)) for index,value in loads(raw["stocks.json"]))[31]
    assert hashint(M) == "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    archive = b64decode("".join(loads(raw["pinned-parent.json"])["base64"]),validate=True)
    env = {"__name__":"pinned_exporter"}
    exec(compile(raw["export_f34.py"],"export_f34.py","exec"),env)
    fields = env["fields"](SimpleNamespace(read_bytes=lambda: archive))
    stock = [int(x,16)**e for x,e in literal_eval(fields["compact_stock.txt"].decode())]
    assert M == stock[31]
    f = env["compute"](fields,loads(raw["upstream-3337-receipt.json"]))
    E = r["denominator"]*443713
    Q,rem = divmod(f["N"],E)
    assert rem == 0 and Q%M == 0 and gcd(Q//M,M) == 1
    elo,ehi = r["height"]
    assert E*(L-D) < elo <= E*L <= E*U <= ehi < E*(U+D) and E*L%32 == 17
    S,C,K,V = f["sigma"],f["sigma"]+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    p,q,ell,d = 53,4297,47,64
    m,w,c = p*p,p*ell,D*p*p
    def P(u,x,mod):
        return ((x%mod)*u*u-((V%mod)-(K%mod)*u*u)**2)%mod
    def phase(u):
        return ((V%q)*pow(u,-1,q)-(K%q)*u)**2%q
    def sq(x,prime):
        return pow(x,(prime-1)//2,prime) == 1
    q_classes = [u for u in range(1,q) if phase(u)==1348]
    assert q_classes == [1,2064,2233,4296]
    assert all(sq(P(u,S,q),q) and sq(P(u,C,q),q) for u in q_classes)
    J47 = [u for u in range(1,ell) if sq(P(u,S,ell),ell) and sq(P(u,C,ell),ell)]
    root = 199
    assert P(root,C,m) == 0 and sq(P(root,S,p),p)
    A = P(root,C,p*m)//m
    B = (2*C*root+4*K*root*(V-K*root*root))%p
    assert B != 0
    a = L+D*((root-L)*pow(D,-1,m)%m)
    original_n = (U-a)//c+1
    n = original_n
    assert a-c < L <= a and E*(a+c*(n-1))<=ehi
    mask = [j for j in range(w) if (a+c*q*j)%ell in J47
            and sq(A+B*((a+c*q*j-root)//m),p)]
    assert len(mask) == 208
    assert sha256(encode(mask).rstrip(b"\n")).hexdigest() == (
        "99bea146b6c223188f80e18436e97a037bea44d1ed67884981523507fcb94cb0")
    mus = [(s-a)*pow(c*w,-1,q)%q for s in q_classes]
    assert mus == [1627,3895,769,3037]
    return dict(key=r["partial_key"],state=state,owner=owner,phase=1348,root=root,
                stock=format(M,"x"),a=a,c=c,d=d,n=n,original_n=original_n,q=q,w=w,
                mask=mask,mus=mus,e_lo=elo,e_hi=ehi,E=E,
                quotient_hex_sha256=hashint(Q),phase_classes=q_classes)


BLOCKS = [
    [0,1,7,94,1009,4103,9762,12355],
    [0,5,37,311,1827,5793,12011,12355],
    [0,8,83,442,2349,7107,11019,12355],
    [0,9,101,593,3163,9991,12355],
]

def scale(f):
    return f["q"]*f["d"]

def full_count(f,mu):
    return ((f["n"]-1-f["w"]*mu)//f["q"]+1)//(f["d"]*f["w"])

def query(f,mu,block):
    if type(mu) is not int or mu not in f["mus"] or type(block) is not int or not 0<=block<full_count(f,mu):
        raise ValueError("Block is outside the authenticated complete-block range")
    return mu+scale(f)*block

def factors(f,h=None):
    a,c,q,w = (f[k] for k in ("a","c","q","w"))
    h = f["d"] if h is None else h
    return [(a+c*q*(j+w*v),c*w) for v in range(h) for j in f["mask"]]

def pilot(f):
    m = int(f["stock"],16)
    for h,k in ((1,7),(4,15),(8,31)):
        terms = factors(f,h)
        nodes = list(range(-(k//2),k//2+1))
        start = perf_counter()
        values,_ = evaluate_product(terms,nodes,m,audit=True)
        elapsed = perf_counter()-start
        assert values[0]==scalar(terms,nodes[0],m)
        print(f"{len(terms)} factors, {len(nodes)} nodes: {elapsed:.3f} seconds")
        if elapsed>8:
            raise SystemExit("Stopped the pilot at its 8-second per-case cap")

def verify_batch(f,labels,values,claims,m):
    if len(claims)!=len(labels):
        return False
    for (mu,b),expected,row in zip(labels,values,claims,strict=True):
        try:
            index = query(f,row["mu"],row["block"])
        except (KeyError,ValueError,TypeError):
            return False
        if (row["mu"],row["block"])!=(mu,b) or type(row.get("node")) is not int or row["node"]!=index:
            return False
        if row.get("residue")!=format(expected,"x") or not 0<=expected<m:
            return False
    return True

def replay(f):
    m = int(f["stock"],16)
    assert hashint(m)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    assert (f["key"],f["state"],f["owner"],f["phase"],f["root"])==([443713,17],1,[31],1348,199)
    assert len(f["mask"])==208 and sorted(set(f["mask"]))==f["mask"]
    assert [full_count(f,mu) for mu in f["mus"]]==[12356]*4
    # Inputs are affine factors in an integral shared argument Y=mu+q*d*block.
    terms = factors(f)
    labels = [(mu,b) for mu,bs in zip(f["mus"],BLOCKS,strict=True) for b in bs]
    nodes = [query(f,mu,b) for mu,b in labels]
    assert len(set(nodes))==len(nodes)==31
    values,root_remainder = evaluate_product(terms,nodes,m,audit=True)
    claims = []
    scalar_spots = []
    for (mu,b),node,r in zip(labels,nodes,values,strict=True):
        first = terms[0][0]+terms[0][1]*node
        last = terms[-1][0]+terms[-1][1]*node
        assert f["a"]<=first<=last<=f["a"]+f["c"]*(f["n"]-1)
        assert f["e_lo"]<=first*f["E"]<=last*f["E"]<=f["e_hi"]
        assert first*f["E"]%32==last*f["E"]%32==17
        phase_class = f["phase_classes"][f["mus"].index(mu)]
        assert first%f["q"]==last%f["q"]==phase_class
        if b in (0,12355):
            assert scalar(terms,node,m)==r
            scalar_spots.append([mu,b])
        assert gcd(r,m)==1
        claims.append(dict(mu=mu,block=b,node=node,first=first,last=last,residue=format(r,"x")))
    assert verify_batch(f,labels,values,claims,m)
    # A correct label with a forged value and a past-end label both fail.
    mutated = claims.copy()
    mutated[-1] = dict(mutated[-1],residue=format((values[-1]+1)%m,"x"))
    assert not verify_batch(f,labels,values,mutated,m)
    mu,b = labels[-1]
    successor = b+1
    formal_node = mu+scale(f)*successor
    outside = terms[-1][0]+terms[-1][1]*formal_node
    assert outside>f["a"]+f["c"]*(f["n"]-1)
    mutated[-1]=dict(claims[-1],block=successor,node=formal_node)
    assert not verify_batch(f,labels,values,mutated,m)
    assert not verify_batch(f,labels,values,claims[:-1],m)
    return dict(root=f["root"],factor_count=len(terms),query_count=len(nodes),
                factor_sha256=digest(terms),root_remainder_sha256=digest(root_remainder),
                claims=claims,scalar_spots=scalar_spots,
                rejected=dict(changed_residue=labels[-1],
                              outside_complete_block=[mu,successor],
                              actual_outside_factor=outside,omission=labels[-1]))

def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,help="also rebuild the fixture from immutable inputs")
    p.add_argument("--expect",type=Path,help="require exact canonical receipt")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--pilot",action="store_true")
    mode.add_argument("--emit-fixture",action="store_true")
    opts = p.parse_args()
    if opts.emit_fixture:
        if not opts.inputs:
            p.error("--emit-fixture requires --inputs")
        print(encode(derive(opts.inputs)).decode(),end="")
        return
    raw = (HERE/"fixture.json").read_bytes()
    pin(raw,FIXTURE_PIN)
    f = loads(raw)
    if opts.inputs and encode(derive(opts.inputs))!=raw:
        raise SystemExit("Native fixture regeneration differs")
    controls = self_test()
    if opts.pilot:
        print(controls)
        pilot(f)
        return
    body = encode(dict(controls=controls,certificate=replay(f)))
    if opts.expect and body!=opts.expect.read_bytes():
        raise SystemExit("Multipoint receipt differs")
    print(body.decode(),end="")

if __name__ == "__main__":
    main()
