#!/usr/bin/env python3
"""Division-free AP batch on the authentic #3453 parent 157."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from time import perf_counter
from types import SimpleNamespace

from differences import advance, blocks, scalar, scalar_seed, seed, self_test, verify

HERE = Path(__file__).resolve().parent
FIXTURE_PIN = '30a07869828930e81927fea73af9b5fde83fca877428d21ef6f88501022485a2'
BATCH = 256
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
    root = 157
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
        "b911c269bdcfb5b1c8516351bf537e41a70f152701e67aa8e10fa183c4f75713")
    mus = [(s-a)*pow(c*w,-1,q)%q for s in q_classes]
    assert mus == [4129,2100,3271,1242]
    return dict(key=r["partial_key"],state=state,owner=owner,phase=1348,root=root,
                stock=format(M,"x"),a=a,c=c,d=d,n=n,original_n=original_n,q=q,w=w,
                mask=mask,mus=mus,e_lo=elo,e_hi=ehi,E=E,
                quotient_hex_sha256=hashint(Q),phase_classes=q_classes)



def term_list(f,mu):
    a,c,q,w = (f[k] for k in ("a","c","q","w"))
    return [(a+c*(w*mu+q*j),c*q*w) for j in f["mask"]]

def full_count(f,mu):
    return ((f["n"]-1-f["w"]*mu)//f["q"]+1)//(f["d"]*f["w"])

def reject_uncovered(f,mu,lo,hi):
    if (type(mu) is not int or mu not in f["mus"] or type(lo) is not int
            or type(hi) is not int or not 0<=lo<hi<=full_count(f,mu)):
        raise ValueError("Range is not covered by complete blocks")

def address(f,mu,i,j):
    return f["a"]+f["c"]*(f["w"]*mu+f["q"]*(j+f["w"]*i))

def vector_hash(xs):
    return sha256(encode([format(x,"x") for x in xs])).hexdigest()

def product(xs,m):
    a = 1
    for x in xs:
        a = a*x%m
    return a

def pilot(f,m):
    d = f["d"]
    mu = f["mus"][0]
    factors = term_list(f,mu)
    start = d*(full_count(f,mu)-BATCH)
    initial = seed(factors,m,start)
    for n in (64,512,2048):
        t = perf_counter()
        vals,end = blocks(initial,m,d,n//d)
        secs = perf_counter()-t
        assert len(vals)==n//d and end==seed(factors,m,start+n)
        print(f"{n} groups, {len(vals)} blocks: {secs:.4f} s",flush=True)
        if secs>3:
            raise SystemExit("Pilot cap exceeded")

def replay(f,m):
    assert (f["key"],f["state"],f["owner"],f["phase"],f["root"])==([443713,17],1,[31],1348,157)
    assert hashint(m)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    assert len(f["mask"])==208 and sorted(set(f["mask"]))==f["mask"]
    assert 0<=f["mask"][0]<=f["mask"][-1]<f["w"]
    assert len(f["mus"])==len(set(f["mus"]))==4 and all(0<=mu<f["q"] for mu in f["mus"])
    assert [full_count(f,mu) for mu in f["mus"]]==[12356]*4
    cells = []
    d = f["d"]
    all_values = []
    for mu,phase_class in zip(f["mus"],f["phase_classes"],strict=True):
        hi = full_count(f,mu)
        lo = hi-BATCH
        reject_uncovered(f,mu,lo,hi)
        l,r = address(f,mu,d*lo,f["mask"][0]),address(f,mu,d*hi-1,f["mask"][-1])
        assert f["a"]<=l<=r<=f["a"]+f["c"]*(f["n"]-1)
        assert f["e_lo"]<=l*f["E"]<=r*f["E"]<=f["e_hi"]
        assert l*f["E"]%32==r*f["E"]%32==17
        assert l%f["q"]==r%f["q"]==phase_class
        factors = term_list(f,mu)
        initial = seed(factors,m,d*lo)
        assert initial==scalar_seed(factors,m,d*lo)
        values,end = blocks(initial,m,d,hi-lo)
        # Check the exclusive endpoint from the last degree+1 in-window samples.
        checkpoint = scalar_seed(factors,m,d*hi-len(factors)-1)
        for _ in range(len(factors)+1):
            advance(checkpoint,m)
        assert end==checkpoint
        for b,value in ((lo,values[0]),(hi-1,values[-1])):
            assert product((scalar(factors,m,d*b+j) for j in range(d)),m)==value
        assert len(values)==BATCH and all(gcd(r,m)==1 for r in values)
        all_values.extend(values)
        cells.append(dict(mu=mu,blocks=[lo,hi],u_inclusive=[l,r],
                          seed_sha256=vector_hash(initial),checkpoint_sha256=vector_hash(end),
                          ordered_products_sha256=vector_hash(values),
                          residue=format(product(values,m),"x"),
                          first=format(values[0],"x"),last=format(values[-1],"x")))
    mu,c0 = f["mus"][0],cells[0]
    lo,hi = c0["blocks"]
    factors = term_list(f,mu)
    shifted,_ = blocks(seed(factors,m,d*lo+1),m,d,1)
    assert shifted[0]!=all_values[0] and not verify(factors,m,d*lo,d,shifted)
    try:
        reject_uncovered(f,mu,hi,hi+1)
    except ValueError:
        pass
    else:
        raise AssertionError("Incomplete successor accepted")
    outside = address(f,mu,d*(hi+1)-1,f["mask"][-1])
    assert outside>f["a"]+f["c"]*(f["n"]-1) and outside*f["E"]>f["e_hi"]
    whole = product(all_values,m)
    assert gcd(whole,m)==1
    return dict(root=f["root"],cells=cells,group_count=len(all_values)*d,
                block_count=len(all_values),address_count=len(all_values)*d*len(f["mask"]),
                residue=format(whole,"x"),gcd=gcd(whole,m),
                rejects=dict(first_group_shift=[mu,lo],incomplete_successor=[mu,hi],
                             outside_factor=outside))

def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path)
    p.add_argument("--expect",type=Path)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--pilot",action="store_true")
    mode.add_argument("--emit-fixture",action="store_true")
    opts = p.parse_args()
    if opts.emit_fixture:
        if not opts.inputs:
            p.error("--emit-fixture requires --inputs")
        print(encode(derive(opts.inputs)).decode(),end="")
        return
    raw = pin((HERE/"fixture.json").read_bytes(),FIXTURE_PIN)
    f = loads(raw)
    if opts.inputs and encode(derive(opts.inputs))!=raw:
        raise SystemExit("Native fixture regeneration differs")
    controls = self_test()
    m = int(f["stock"],16)
    if opts.pilot:
        print(controls)
        pilot(f,m)
        return
    body = encode(dict(controls=controls,certificate=replay(f,m)))
    if opts.expect and body!=opts.expect.read_bytes():
        raise SystemExit("Exact AP receipt differs")
    print(body.decode(),end="")

if __name__ == "__main__":
    main()
