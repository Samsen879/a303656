#!/usr/bin/env python3
"""Check the exact unit-inversion schedule of D13 #3453 without running GMP.

Default: exact small shared-table receipt and two sharp composite controls.
--native DIR: verify immutable #3453 inputs, rebuild the phase-1348 schedules,
and emit an exact denominator-product certificate. No native term products.
"""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from json import dumps, loads
from math import factorial, gcd, prod
from pathlib import Path
from types import SimpleNamespace

PINS = {
    "receipt.json": "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "export_f34.py": "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e",
    "upstream-3337-receipt.json": "0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c",
    "pinned-parent.json": "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c",
    "fast_progression.cpp": "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608",
    "shared_suffix.cpp": "5786b7e194207ea9503d5dfa0b61a0021c585ca2fdb1b697b5bb0eda6c2ed6de",
    "replay.py": "beee1526149a7d7f09ca08d42e8ff09b7503d2f91782b8f1644d70a6e11d52bf",
}

def hx(x):
    return sha256(format(x, "x").encode()).hexdigest()

def fold(xs, M):
    r = 1
    for x in xs:
        r = r*x % M
    return r

def batch(k, alpha, scale, count):
    return range(alpha-scale*k, alpha+scale*count, scale)

def charts(n, q, w, d, mask, mus):
    assert n > q*w and q > 0 and w > 0 and d >= 2 and d & (d-1) == 0
    assert mask and list(mask) == sorted(set(mask)) and 0 <= mask[0] <= mask[-1] < w
    assert mus and len(mus) == len(set(mus)) and all(0 <= u < q for u in mus)
    for mu in mus:
        eta = w*mu
        lo, hi = -(eta//q), (n-1-eta)//q
        blocks = (hi+1)//(d*w)
        assert -w < lo <= 0 and blocks > 0
        assert mu != 0 or blocks <= len(mask)*d+1
        fringe = sum(j-w >= lo for j in mask) + sum(
            i+j <= hi for i in range(blocks*d*w,hi+1,w) for j in mask)
        count = sum((hi-j)//w-(lo-1-j)//w for j in mask)
        assert count == blocks*d*len(mask)+fringe
        yield dict(mu=mu, lo=lo, hi=hi, blocks=blocks, fringe=fringe, count=count)

def steps(q, d, m, data):
    h = 1
    while h < d:
        k = h*m
        yield ("right",k,h,d,2*k+1)
        yield ("left",k,k+1,1,k)
        h *= 2
    for row in data:
        if row["mu"]:
            yield ("translate",m*d,row["mu"],q*d,row["blocks"])

def literal_factors(q, d, m, data):
    yield from range(1,m*d+1)
    for _, k, alpha, scale, count in steps(q,d,m,data):
        yield from batch(k,alpha,scale,count)
        if scale != 1:
            yield scale

def reduced_factors(q, d, m, data):
    yield from range(1,m*d+1)
    if any(row["mu"] for row in data):
        yield q
    for kind, k, alpha, scale, count in steps(q,d,m,data):
        if kind == "right":
            yield from batch(k,1,d//alpha,count)
        elif kind == "translate":
            yield from batch(k,alpha,scale,count)

def summary(xs, M):
    n, r, bound = 0, 1, 0
    for x in xs:
        n += 1
        bound = max(bound,abs(x))
        r = r*x % M
    return n, r, bound

def denominator_certificate(M, n, q, w, d, mask, mus):
    assert M > 1
    data = list(charts(n,q,w,d,mask,mus))
    m = len(mask)
    size, value, bound = summary(reduced_factors(q,d,m,data),M)
    raw_size, raw_value, raw_bound = summary(literal_factors(q,d,m,data),M)
    unit = gcd(value,M)
    assert (unit == 1) == (gcd(raw_value,M) == 1)
    cert = dict(
        n=n,q=q,w=w,d=d,mask_size=m,cells=data,
        mask_sha256=sha256(dumps(mask,separators=(",",":")).encode()).hexdigest(),
        normalized_terms=size,normalized_max=bound,normalized_residue=format(value,"x"),
        literal_terms=raw_size,literal_max=raw_bound,literal_residue=format(raw_value,"x"),
        gcd=unit,
    )
    if unit == 1:
        inv = pow(value,-1,M)
        assert value*inv % M == 1
        cert["inverse"] = format(inv,"x")
    return cert

def shift(values, alpha, scale, count, M):
    k = len(values)-1
    ds = batch(k,alpha,scale,count)
    inverse = [pow(x,-1,M) for x in ds]
    weights = [(-1)**(k-i)*v*pow(factorial(i)*factorial(k-i),-1,M) % M
               for i,v in enumerate(values)]
    scale_power = pow(pow(scale,-1,M),k,M)
    return [
        scale_power*fold(ds[j:j+k+1],M)*
        sum(v*inverse[k+j-i] for i,v in enumerate(weights)) % M
        for j in range(count)
    ]

def reference_product(M, a, c, n, q, w, d, mask, mus):
    # Intentionally a small exact control. The native path never calls this.
    assert n <= 10_000 and len(mask)*d <= 128
    b = c*q
    values = [fold((a+b*(j+w*d*x) for j in mask),M) for x in range(len(mask)+1)]
    h = 1
    while h < d:
        k = h*len(mask)
        right = shift(values,h,d,2*k+1,M)
        left = values+shift(values,k+1,1,k,M)
        values = [x*y % M for x,y in zip(left,right)]
        h *= 2
    result = {}
    for row in charts(n,q,w,d,mask,mus):
        mu, lo, hi, blocks = (row[x] for x in ("mu","lo","hi","blocks"))
        reads = values[:blocks] if mu == 0 else shift(values,mu,q*d,blocks,M)
        fringe = [j-w for j in mask if j-w >= lo] + [
            i+j for i in range(blocks*d*w,hi+1,w) for j in mask if i+j <= hi]
        eta = w*mu
        r = fold(reads+[a+c*(eta+q*i) for i in fringe],M)
        literal = [a+c*t for t in range(n) if (t-eta)%q == 0 and (t-eta)//q % w in mask]
        assert len(literal) == row["count"] and fold(literal,M) == r
        result[mu] = {"count": len(literal), "residue": r, "gcd": gcd(r,M)}
    return result

def self_test():
    n,q,w,d,mask,mus = 103,3,5,2,[0,4],[0,1,2]
    good = denominator_certificate(29*31,n,q,w,d,mask,mus)
    assert good["gcd"] == 1
    assert good["cells"][1]["lo"] == -1 and good["cells"][1]["fringe"] == 2
    outputs = reference_product(29*31,2,3,n,q,w,d,mask,mus)
    print("shared composite control", dumps(outputs,sort_keys=True))
    bad = denominator_certificate(13*29,n,q,w,d,mask,[1])
    assert bad["gcd"] == 13 and gcd(factorial(4),13*29) == 1
    assert bad["cells"][0]["blocks"] == 3 and 1+6*2 == 13
    # The scale can fail even when all difference denominators are units.
    charts29 = list(charts(1000,29,w,d,mask,[1]))
    assert gcd(fold(batch(4,1,58,charts29[0]["blocks"]),29*31),29*31) == 1
    assert denominator_certificate(29*31,1000,29,w,d,mask,[1])["gcd"] == 29
    assert denominator_certificate(29*31,1000,29,w,d,mask,[0])["gcd"] == 1
    reference_product(29*31,2,3,1000,29,w,d,mask,[0])
    print("controls: translated difference 13; independent nonunit scale 58; direct read passes")

def native(path):
    if path.is_dir():
        raw = {name:(path/name).read_bytes() for name in PINS}
    else:
        # Allows an in-memory JSON transport of the named UTF-8 inputs.
        raw = {name:val.encode() for name,val in loads(path.read_bytes()).items()}
    assert set(raw) == set(PINS)
    assert all(sha256(raw[name]).hexdigest() == pin for name,pin in PINS.items())
    r = loads(raw["receipt.json"])
    state, owner, L, U, D = r["unclosed_state_one_arms"][0]
    assert (r["j"],r["partial_key"],state,owner,D) == (1,[443713,17],1,[31],279072)
    M = dict((o,int(h,16)) for o,h in loads(raw["stocks.json"]))[31]
    stock_hash = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
    assert hx(M) == stock_hash and M.bit_length() == 3635
    archive = b64decode("".join(loads(raw["pinned-parent.json"])["base64"]), validate=True)
    env = {"__name__":"pinned_archive"}
    exec(compile(raw["export_f34.py"],"export_f34.py","exec"),env)
    fields = env["fields"](SimpleNamespace(read_bytes=lambda: archive))
    literal = [int(h,16)**e for h,e in literal_eval(fields["compact_stock.txt"].decode())]
    assert literal[31] == M
    f = env["compute"](fields,loads(raw["upstream-3337-receipt.json"]))
    E = r["denominator"]*443713
    Q, remainder = divmod(f["N"],E)
    assert remainder == 0 and Q%M == 0 and gcd(Q//M,M) == 1
    EL, EU = r["height"]
    assert E*(L-D)<EL<=E*L<=E*U<=EU<E*(U+D) and (U-L)%D==0 and E*L%32==17
    S, C, K, V = f["sigma"],f["sigma"]+52*f["A"],13*f["F"]*f["G"]*E,f["g"]*Q
    p,q,ell,d = 53,4297,47,64
    m,w,c = p*p,p*ell,D*p*p

    def P(u, x, mod):
        return ((x%mod)*u*u-((V%mod)-(K%mod)*u*u)**2)%mod
    def dp(u, x, mod):
        return (2*(x%mod)*u+4*(K%mod)*u*((V%mod)-(K%mod)*u*u))%mod
    def square(x, prime):
        return pow(x,(prime-1)//2,prime)==1

    def phase(u):
        return ((V%q)*pow(u,-1,q)-(K%q)*u)**2%q

    bucket = [u for u in range(1,q) if phase(u) == 1348]
    assert bucket == [1,2064,2233,4296]
    assert all(square(P(u,S,q),q) and square(P(u,C,q),q) for u in bucket)
    J47 = [u for u in range(1,ell) if square(P(u,S,ell),ell) and square(P(u,C,ell),ell)]
    assert J47 == [4,10,14,15,32,33,37,43]

    parents = []
    for v in range(1,p):
        if P(v,C,p):
            continue
        root = v+p*(-(P(v,C,m)//p)*pow(dp(v,C,p),-1,p)%p)
        assert P(root,C,m) == 0 and square(P(root,S,p),p)
        A,B = P(root,C,p*m)//m,dp(root,C,p)
        a = L+D*((root-L)*pow(D,-1,m)%m)
        n = (U-a)//c+1
        assert L<=a<=U and a-c<L<=a+c*(n-1)<=U<a+c*n
        mask = [j for j in range(w) if (a+c*q*j)%ell in J47
                and square(A+B*((a+c*q*j-root)//m),p)]
        assert len(mask)==208
        mus = [(s-a)*pow(c*w,-1,q)%q for s in bucket]
        assert [(a+c*w*mu)%q for mu in mus] == bucket
        cert = denominator_certificate(M,n,q,w,d,mask,mus)
        assert cert["gcd"] == 1
        parents.append(dict(root=root,first=a,last=a+c*(n-1),stride=c,**cert))
    assert [p["root"] for p in parents] == [2652,2610,199,157]
    assert sum(x["count"] for p in parents for x in p["cells"]) == 2631908384
    return dict(phase=1348,stock_hex_sha256=stock_hash,parents=parents)

def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--native",type=Path,help="directory of eight pinned inputs")
    p.add_argument("--expect",type=Path,help="exact JSON certificate to compare")
    opts = p.parse_args()
    if opts.native is None:
        if opts.expect:
            p.error("--expect requires --native")
        self_test()
    else:
        result = native(opts.native)
        if opts.expect is not None and result != loads(opts.expect.read_bytes()):
            raise SystemExit("Denominator certificate differs")
        print(dumps(result,sort_keys=True,separators=(",",":")))

if __name__ == "__main__":
    main()
