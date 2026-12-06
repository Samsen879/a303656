#!/usr/bin/env python3
"""Exhaustively check a bounded #3453 shared interpolation trace."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from functools import cache
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from os import environ
from pathlib import Path
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
FAST_PIN = "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608"
SHARED_PIN = "5786b7e194207ea9503d5dfa0b61a0021c585ca2fdb1b697b5bb0eda6c2ed6de"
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
    p,q,ell,d = 53,4297,47,4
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
    root = 2652
    assert P(root,C,m) == 0 and sq(P(root,S,p),p)
    A = P(root,C,p*m)//m
    B = (2*C*root+4*K*root*(V-K*root*root))%p
    assert B != 0
    a = L+D*((root-L)*pow(D,-1,m)%m)
    original_n = (U-a)//c+1
    n = q*(2*d*w+w+73)+19
    assert a-c < L <= a and n < original_n and E*(a+c*(n-1))<=ehi
    mask = [j for j in range(w) if (a+c*q*j)%ell in J47
            and sq(A+B*((a+c*q*j-root)//m),p)]
    assert len(mask) == 208
    assert sha256(encode(mask).rstrip(b"\n")).hexdigest() == (
        "c106b968493da933bcc0f1e4882d1ea5b1823ea25adbeba35eaaacdb40d20b5b")
    mus = [(s-a)*pow(c*w,-1,q)%q for s in q_classes]
    assert mus == [1661,3929,803,3071]
    return dict(key=r["partial_key"],state=state,owner=owner,phase=1348,root=root,
                stock=format(M,"x"),a=a,c=c,d=d,n=n,original_n=original_n,q=q,w=w,
                mask=mask,mus=mus,e_lo=elo,e_hi=ehi,E=E,
                quotient_hex_sha256=hashint(Q),phase_classes=q_classes)

def replace_once(src, old, new):
    if src.count(old) != 1:
        raise ValueError("Instrumentation anchor changed")
    return src.replace(old,new,1)

def instrument(fast,shared):
    prefix = pin(fast,FAST_PIN).decode().split("static Vec block_products",1)[0]
    suffix = pin(shared,SHARED_PIN).decode()
    emit = """
#include <cstdlib>
static void trace_vec(const char *kind,long a,long b,size_t k,const Vec &v) {
    std::cout<<kind<<" "<<a<<" "<<b<<" "<<k<<" "<<v.size();
    for(const Z &x:v) std::cout<<" "<<x.get_str(16);
    std::cout<<"\\n";
}
"""
    prefix = replace_once(prefix,"using Vec = std::vector<Z>;",
                          "using Vec = std::vector<Z>;\n"+emit)
    raw = "    Vec answer=convolution_slice(R,weights,inverse,degree,count);"
    prefix = replace_once(prefix,raw,raw+'\n    trace_vec("CONV",alpha,lambda,degree,answer);')
    anchor = "    for(long h=1;h<d;h*=2){"
    suffix = replace_once(suffix,anchor,'    trace_vec("TABLE",d,0,1,val);\n'+anchor)
    anchor = "        val.swap(next);"
    suffix = replace_once(suffix,anchor,anchor+'\n        trace_vec("TABLE",d,0,2*h,val);')
    anchor = "        for(const Z &x:reads) z=R.mod(z*x);"
    suffix = replace_once(suffix,anchor,"""        if(std::getenv("D13_MUTATE_READ") && mu==mus.front())
            reads[0]=R.mod(reads[0]+1);
        trace_vec("READ",mu,0,d,reads);
"""+anchor)
    for index in ("j-w","i+j"):
        anchor = f"z=R.mod(z*(a+c*(eta+q*({index}))));"
        suffix = replace_once(suffix,anchor,
            f'Z term=a+c*(eta+q*({index})); z=R.mod(z*term);\n'
            f'            std::cout<<"FRINGE "<<mu<<" "<<({index})<<" "<<term.get_str(16)<<"\\n";')
    return prefix+suffix

class Mismatch(ValueError):
    pass

class Trace:
    def __init__(self, raw):
        self.rows = iter(raw.decode("ascii").splitlines())

    def line(self):
        return next(self.rows,"").split()

    def vector(self,kind,a,b,k,n):
        line = self.line()
        if line[:5] != [kind,*map(str,(a,b,k,n))] or len(line) != n+5:
            raise Mismatch(f"{kind} header {(a,b,k,n)}")
        return [int(s,16) for s in line[5:]]

def verify(f, raw):
    M = int(f["stock"],16)
    a,c,d,n,q,w = (f[x] for x in ("a","c","d","n","q","w"))
    mask,mus = f["mask"],f["mus"]
    m = len(mask)
    mask_set = set(mask)
    trace = Trace(raw)
    tally = {"table_samples":0,"convolution_slots":0,"translated_samples":0,"fringe_terms":0}

    @cache
    def group(u,eta):
        base = a+c*(eta+q*w*u)
        return prod(base+c*q*j for j in mask)%M

    def direct(h,x,eta=0):
        # The exact scalar alternative. Calls only literal masked groups.
        return prod(group(x+v,eta) for v in range(h))%M

    def equal(values, expected, label):
        for i,(x,y) in enumerate(zip(values,expected,strict=True)):
            if not 0 <= x < M or x != y:
                raise Mismatch(f"{label}[{i}]")

    def table(h):
        vals = trace.vector("TABLE",d,0,h,h*m+1)
        equal(vals,(direct(h,d*x) for x in range(h*m+1)),f"table(h={h})")
        tally["table_samples"] += len(vals)

    def shift(h,alpha,scale,targets):
        k = h*m
        count = len(targets)
        vals = trace.vector("CONV",alpha,scale,k,count)
        D = [alpha+scale*t for t in range(-k,count)]
        if gcd(scale*prod(D),M) != 1:
            raise Mismatch("bounded translation lacks cancellation")
        power = pow(scale,k,M)
        # Cross-multiply against direct scalar output. No convolution or
        # inverse is used to obtain the independent reference.
        for j,(C,val) in enumerate(zip(vals,targets,strict=True)):
            window_product = prod(D[j:j+k+1])
            if not 0 <= C < M or (C*window_product-val*power)%M:
                raise Mismatch(f"convolution(k={k},alpha={alpha},scale={scale})[{j}]")
        tally["convolution_slots"] += count

    table(1)
    h = 1
    while h < d:
        k = h*m
        shift(h,h,d,[direct(h,d*j+h) for j in range(2*k+1)])
        shift(h,k+1,1,[direct(h,d*(k+1+j)) for j in range(k)])
        table(2*h)
        h *= 2

    certificates = []
    for mu in mus:
        eta = w*mu
        lo,hi = -(eta//q),(n-1-eta)//q
        blocks = (hi+1)//(d*w)
        assert -w < lo < 0 and blocks == 2 and mu != 0
        targets = [direct(d,d*j,eta) for j in range(blocks)]
        shift(d,mu,q*d,targets)
        reads = trace.vector("READ",mu,0,d,blocks)
        equal(reads,targets,f"translated(mu={mu})")
        tally["translated_samples"] += blocks
        literal = [(i,a+c*(eta+q*i)) for i in range(lo,hi+1) if i%w in mask_set]
        fringe = [(i,x) for i,x in literal if i < 0 or i >= blocks*d*w]
        leading = sum(i<0 for i,_ in fringe)
        assert 0 < leading < len(fringe)
        for i,x in fringe:
            line = trace.line()
            if line[:3] != ["FRINGE",str(mu),str(i)] or len(line) != 4 or int(line[3],16)!=x:
                raise Mismatch(f"fringe(mu={mu},index={i})")
        tally["fringe_terms"] += len(fringe)
        count = blocks*d*m+len(fringe)
        r = prod(reads)*prod(x for _,x in fringe)%M
        line = trace.line()
        if len(line)!=5 or line[:4]!=list(map(str,(mu,blocks,len(fringe),gcd(r,M)))) or int(line[4],16)!=r:
            raise Mismatch(f"final fold(mu={mu})")
        if len(literal)!=count or prod(x for _,x in literal)%M != r:
            raise Mismatch(f"literal coverage(mu={mu})")
        assert all(0<=eta+q*i<n for i,_ in literal)
        certificates.append(dict(mu=mu,count=count,blocks=blocks,leading=leading,
                                 trailing=len(fringe)-leading,gcd=gcd(r,M),
                                 residue_sha256=hashint(r),
                                 reads_sha256=[hashint(x) for x in reads]))
    if trace.line():
        raise Mismatch("trailing trace records")
    return dict(tally=tally,trace_sha256=sha256(raw).hexdigest(),cells=certificates)

def cold(f,compiler):
    fast,shared = ((HERE/n).read_bytes() for n in ("fast_progression.cpp","shared_suffix.cpp"))
    source = instrument(fast,shared).encode()
    M = int(f["stock"],16)
    fields = [M,*[f[n] for n in ("a","c","n","q","w")],len(f["mask"]),f["d"],
              len(f["mus"]),*f["mask"],*f["mus"]]
    args = (" ".join(map(str,fields))+"\n").encode()
    compiler = which(compiler)
    if compiler is None:
        raise SystemExit("C++ compiler unavailable")
    with TemporaryDirectory(prefix="d13-trace-") as tmp:
        code,exe = Path(tmp)/"trace.cpp",Path(tmp)/"trace"
        code.write_bytes(source)
        run([compiler,"-O2","-std=c++17",str(code),"-lgmpxx","-lgmp","-o",str(exe)],check=True)
        clean_env = {k:v for k,v in environ.items() if k != "D13_MUTATE_READ"}
        plain = run([exe],input=args,capture_output=True,env=clean_env,check=True).stdout
        report = verify(f,plain)
        bad = run([exe],input=args,capture_output=True,
                  env={**clean_env,"D13_MUTATE_READ":"1"},check=True).stdout
        expected = f"translated(mu={f['mus'][0]})[0]"
        try:
            verify(f,bad)
        except Mismatch as exc:
            if str(exc) != expected:
                raise
        else:
            raise AssertionError("Translated-sample mutation accepted")
        report["rejected_mutation"] = expected
        report["instrumented_source_sha256"] = sha256(source).hexdigest()
    return report

def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,help="also regenerate fixture from immutable original inputs")
    p.add_argument("--emit-fixture",action="store_true",help="print regenerated fixture and exit")
    p.add_argument("--expect",type=Path,help="require exact replay JSON")
    p.add_argument("--cxx",default="g++")
    opts = p.parse_args()
    f = derive(opts.inputs) if opts.inputs else loads((HERE/"fixture.json").read_bytes())
    if opts.emit_fixture:
        if not opts.inputs:
            p.error("--emit-fixture requires --inputs")
        print(encode(f).decode(),end="")
        return
    if encode(f) != (HERE/"fixture.json").read_bytes():
        raise SystemExit("Original fixture regeneration differs")
    report = encode(cold(f,opts.cxx))
    if opts.expect and report != opts.expect.read_bytes():
        raise SystemExit("Trace receipt differs")
    print(report.decode(),end="")

if __name__ == "__main__":
    main()
