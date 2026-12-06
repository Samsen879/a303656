#!/usr/bin/env python3
"""Replay exact sparse jumps on the authentic #3453 parent 2610."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps, loads
from math import comb, gcd
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter
from types import SimpleNamespace

from differences import advance, blocks, scalar, scalar_seed, seed, self_test
from block_skip import first_strict_win, jump, kernel, work

HERE = Path(__file__).resolve().parent
FIXTURE_PIN = '8c93ddbcc0f80a8bba1aa023999c6690c0129a42d578379cae3dec616c7db1ff'
COST = (4,2,3)  # multiplication, final reduction, integer kernel step
LABELS = [(4094,[0,1,4,12,1030,1031,4096,12355]),
          (2065,[2,11,20,255,4095,4096,12355])]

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
    root = 2610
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
        "761b39bbcb4a250335c84f08d3fe93b38fedd43aa4ecd61668e963364554c0db")
    mus = [(s-a)*pow(c*w,-1,q)%q for s in q_classes]
    assert mus == [4094,2065,3236,1207]
    return dict(key=r["partial_key"],state=state,owner=owner,phase=1348,root=root,
                stock=format(M,"x"),a=a,c=c,d=d,n=n,original_n=original_n,q=q,w=w,
                mask=mask,mus=mus,e_lo=elo,e_hi=ehi,E=E,
                quotient_hex_sha256=hashint(Q),phase_classes=q_classes)




def terms(f,mu):
    a,c,q,w = (f[k] for k in ("a","c","q","w"))
    return [(a+c*(w*mu+q*j),c*q*w) for j in f["mask"]]

def full_count(f,mu):
    return ((f["n"]-1-f["w"]*mu)//f["q"]+1)//(f["d"]*f["w"])

def address(f,mu,i,j):
    return f["a"]+f["c"]*(f["w"]*mu+f["q"]*(j+f["w"]*i))

def admit(f,mu,b):
    if (type(mu) is not int or mu not in f["mus"] or type(b) is not int
            or not 0<=b<full_count(f,mu)):
        raise ValueError("Block is outside the authenticated complete-block range")

def vector_hash(xs):
    return sha256(encode([format(x,"x") for x in xs])).hexdigest()

def step(state,s,m):
    state = list(state)
    for _ in range(s):
        advance(state,m)
    return state

def skip_tests():
    rng = Random(20261203)
    cases = 0
    for m in (6,12,15,35):
        for d in range(9):
            for s in (-101,-11,-1,0,1,2,7,53):
                state = [rng.randrange(m) for _ in range(d+1)]
                coefs = (comb(s,j) if s>=0 else (-1)**j*comb(-s+j-1,j)
                         for j in range(d+1))
                reference = tuple(x%m for x in coefs)
                k = kernel(s,d,m)
                assert tuple(k+[0]*(d+1-len(k)))==reference
                shifted = jump(state,s,m)
                expected = [sum(reference[j]*state[i+j] for j in range(d+1-i))%m
                            for i in range(d+1)]
                assert shifted==expected and jump(shifted,-s,m)==state
                if s>=0:
                    assert shifted==step(state,s,m)
                assert jump(shifted,9,m)==jump(state,s+9,m)
                cases += 1
    for d in (1,7,208):
        for a,r,k in ((1,0,0),COST):
            cutoff = first_strict_win(d,a,r,k)
            for s in range(1,cutoff+3):
                w = work(d,s)
                price = (1+a)*w["weighted_terms"]+r*w["output_reductions"]+k*w["kernel_steps"]
                assert (price<w["repeated_additions"]) == (s>=cutoff)
    factors = [(2,4),(3,6),(1,-1)]
    m = 12
    initial = scalar_seed(factors,m,-22)
    assert jump(initial,119,m)==scalar_seed(factors,m,97)
    assert gcd(2,m)==2 and kernel(2,3,m)==[1,2,1]
    return dict(signed_trials=cases,composite_jump=jump(initial,119,m))

def benchmark(f,m):
    p = terms(f,LABELS[0][0])
    state = seed(p,m)
    d = len(state)-1
    print("Exact model first strict wins:",
          first_strict_win(d,1),first_strict_win(d,*COST),flush=True)
    print("gap  step_ms  jump_ms  ring_terms",flush=True)
    for s in (64,128,208,210,256,384,512,528,768,1024,2048):
        timings = []
        for method in (step,jump):
            trials = []
            for _ in range(3):
                t = perf_counter()
                value = method(state,s,m)
                trials.append(perf_counter()-t)
            timings.append(1000*median(trials))
            assert value==seed(p,m,s)
        print(f"{s:4d} {timings[0]:8.3f} {timings[1]:8.3f} "
              f"{work(d,s)['weighted_terms']:10d}",flush=True)
        if max(timings)>1000:
            raise SystemExit("Bounded benchmark stopped at one second per operation")

def native(f,m):
    assert (f["key"],f["state"],f["owner"],f["phase"],f["root"])==([443713,17],1,[31],1348,2610)
    assert hashint(m)=="380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    assert len(f["mask"])==208 and f["mask"]==sorted(set(f["mask"]))
    assert 0<=f["mask"][0]<=f["mask"][-1]<f["w"]
    assert [full_count(f,mu) for mu in f["mus"]]==[12356]*4
    degree = len(f["mask"])
    d = f["d"]
    cutoff = first_strict_win(degree,*COST)
    cells = []
    for mu,ids in LABELS:
        assert sorted(set(ids))==ids
        p = terms(f,mu)
        phase_class = f["phase_classes"][f["mus"].index(mu)]
        starting = seed(p,m)
        assert starting==scalar_seed(p,m)
        cursor,state = 0,starting
        for b in ids:
            admit(f,mu,b)
            s = d*b
            gap = s-cursor
            assert gap>=0
            method = "jump" if gap>=cutoff else "step"
            state = (jump if method=="jump" else step)(state,gap,m)
            assert state==seed(p,m,s)  # direct shifted affine factors; no gap traversal
            left = address(f,mu,s,f["mask"][0])
            right = address(f,mu,s+d-1,f["mask"][-1])
            assert f["a"]<=left<=right<=f["a"]+f["c"]*(f["n"]-1)
            assert f["e_lo"]<=left*f["E"]<=right*f["E"]<=f["e_hi"]
            assert left*f["E"]%32==right*f["E"]%32==17
            assert left%f["q"]==right%f["q"]==phase_class
            residues,end = blocks(state,m,d,1)
            expected = 1
            for i in range(s,s+d):
                expected = expected*scalar(p,m,i)%m
            assert residues==[expected] and gcd(expected,m)==1
            cells.append(dict(mu=mu,block=b,gap=gap,method=method,work=work(degree,gap),
                              u_inclusive=[left,right],state_sha256=vector_hash(state),
                              residue=format(expected,"x")))
            cursor,state = s+d,end
        assert jump(state,-cursor,m)==starting

    mu,b = LABELS[0][0],4096
    good = next(c for c in cells if (c["mu"],c["block"])==(mu,b))
    start = seed(terms(f,mu),m)
    wrong,_ = blocks(jump(start,d*b+1,m),m,d,1)
    assert format(wrong[0],"x")!=good["residue"]

    bad_id = full_count(f,mu)
    outside = address(f,mu,d*(bad_id+1)-1,f["mask"][-1])
    assert outside*f["E"]>f["e_hi"]
    try:
        admit(f,mu,bad_id)
    except ValueError:
        pass
    else:
        raise AssertionError("The incomplete successor was accepted")

    jumps = [c["work"] for c in cells if c["method"]=="jump"]
    return dict(root=f["root"],degree=degree,cells=cells,block_width=d,
                projected_addresses=len(cells)*d*degree,
                unit_model_cutoff=first_strict_win(degree,1),
                policy_cost=list(COST),policy_cutoff=cutoff,
                jump_totals={key:sum(x[key] for x in jumps) for key in jumps[0]},
                rejected=dict(wrong_group_offset=[mu,b,d*b+1],
                              incomplete_successor=[mu,bad_id],outside_factor=outside))

def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path)
    p.add_argument("--expect",type=Path)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--bench",action="store_true")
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
    m = int(f["stock"],16)
    controls = dict(seeding=self_test(),jump=skip_tests())
    if opts.bench:
        print(controls)
        benchmark(f,m)
        return
    body = encode(dict(controls=controls,certificate=native(f,m)))
    if opts.expect and body!=opts.expect.read_bytes():
        raise SystemExit("Exact sparse-block receipt differs")
    print(body.decode(),end="")

if __name__ == "__main__":
    main()
