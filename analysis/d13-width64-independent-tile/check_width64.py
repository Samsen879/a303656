#!/usr/bin/env python3
"""Independent width-64 product audit on an interior #3453 signed tile."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from shutil import which
from subprocess import PIPE, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PINS = {
    "source_fixture.json": "f7b4922510586b71759708885aa6a90ccc11ee8dcf1f12068cf7100ae00615b5",
    "fast_progression.cpp": "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608",
    "shared_suffix.cpp": "5786b7e194207ea9503d5dfa0b61a0021c585ca2fdb1b697b5bb0eda6c2ed6de",
}

def read(name):
    raw = (HERE/name).read_bytes()
    if sha256(raw).hexdigest() != PINS[name]:
        raise ValueError(f"Source pin differs for {name}")
    return raw

def tree_product(factors,M):
    level = [x%M for x in factors]
    while len(level)>1:
        inner = [level[i]*level[i+1]%M for i in range(0,len(level)-1,2)]
        if len(level)%2:
            inner.append(level[-1])
        level = inner
    return level[0] if level else 1

def origins(f,mu):
    return [f["w"]*mu+f["q"]*j for j in f["mask"]]

def first_index(base,step,bound):
    return base+step*(-((base-bound)//step))

def last_index(base,step,bound):
    return base+step*((bound-base)//step)

def window(f):
    q,w,d = f["q"],f["w"],64
    step = q*w
    all_lanes = [(base,mu) for mu in f["mus"] for base in origins(f,mu)]
    lo,lo_mu = min((first_index(base,step,257*step),mu) for base,mu in all_lanes)
    hi_mu = next(mu for mu in f["mus"] if mu != lo_mu)
    nominal_hi = lo+q*(3*d*w+w+73)+18
    hi = max(last_index(base,step,nominal_hi) for base in origins(f,hi_mu))
    previous = max(last_index(base,step,lo-1) for base,_ in all_lanes)
    following = min(first_index(base,step,hi+1) for base,_ in all_lanes)
    assert 0 <= previous < lo < hi < following < f["original_n"]
    return lo,hi,lo_mu,hi_mu,previous,following

def instrument(prefix,suffix):
    prefix = prefix.decode().split("static Vec block_products",1)[0]
    suffix = suffix.decode()
    def once(src,old,new):
        if src.count(old) != 1:
            raise ValueError("C++ trace anchor differs")
        return src.replace(old,new,1)
    line = "        for(const Z &x:reads) z=R.mod(z*x);"
    suffix = once(suffix,line,
        '        for(size_t j=0;j<reads.size();++j)\n'
        '            std::cout<<"READ "<<mu<<" "<<j<<" "<<reads[j].get_str(16)<<"\\n";\n'+line)
    for index in ("j-w","i+j"):
        line = f"z=R.mod(z*(a+c*(eta+q*({index}))));"
        suffix = once(suffix,line,
            f'Z term=a+c*(eta+q*({index})); z=R.mod(z*term);\n'
            f'            std::cout<<"FRINGE "<<mu<<" "<<({index})<<" "<<term.get_str(16)<<"\\n";')
    return (prefix+suffix).encode()

def independent(f,lo,hi,mu):
    # The absolute lanes come from the original origin, not the C++ retile.
    q,w = f["q"],f["w"]
    old = []
    for base in origins(f,mu):
        old.extend(range(first_index(base,q*w,lo),hi+1,q*w))
    old.sort()
    assert len(old)==len(set(old))
    return old

def audited(f,raw,lo,hi,mus,d):
    q,w,c,a = (f[k] for k in ("q","w","c","a"))
    M = int(f["stock"],16)
    n = hi-lo+1
    trace = iter(raw.decode("ascii").splitlines())
    def row():
        return next(trace,"").split()
    all_terms = []
    cells = []
    challenge = None
    for old_mu,mu in zip(f["mus"],mus,strict=True):
        eta = w*mu
        left,right = -(eta//q),(n-1-eta)//q
        blocks = (right+1)//(d*w)
        assert blocks == 3
        buckets = [[] for _ in range(blocks)]
        fringe = []
        points = independent(f,lo,hi,old_mu)
        vals = [a+c*t for t in points]
        all_terms.extend(vals)
        for t,x in zip(points,vals,strict=True):
            i,rem = divmod(t-lo-eta,q)
            assert rem==0 and left<=i<=right
            if 0 <= i < blocks*d*w:
                buckets[i//(d*w)].append(x)
            else:
                fringe.append((i,x))
        assert all(len(terms)==d*len(f["mask"]) for terms in buckets)
        reads = [tree_product(terms,M) for terms in buckets]
        for j,expected in enumerate(reads):
            data = row()
            assert len(data)==4 and data[:3]==["READ",str(mu),str(j)]
            assert int(data[3],16)==expected, f"incorrect block {mu}/{j}"
        for i,x in fringe:
            data = row()
            assert len(data)==4 and data[:3]==["FRINGE",str(mu),str(i)]
            assert int(data[3],16)==x, f"incorrect fringe {mu}/{i}"
        result = tree_product(vals,M)
        assert tree_product(reads+[x for _,x in fringe],M)==result
        data = row()
        g = gcd(result,M)
        assert g==1
        assert len(data)==5 and data[:4]==list(map(str,(mu,blocks,len(fringe),g)))
        assert int(data[4],16)==result
        cells.append(dict(old_mu=old_mu,mu=mu,first=points[0],last=points[-1],
                          count=len(points),leading=sum(i<0 for i,_ in fringe),
                          trailing=sum(i>=0 for i,_ in fringe),gcd=g,
                          blocks=[format(x,"x") for x in reads],residue=format(result,"x")))
        if mu and challenge is None:
            K = d*len(f["mask"])
            slope = c*q*w*d
            lc = pow(slope,K,M)
            assert K>2 and gcd(lc,M)==1
            # A distinct polynomial, same degree and leading coefficient.
            claimed = [(x+j*(j-1))%M for j,x in enumerate(reads)]
            assert reads[:2]==claimed[:2] and reads[2]!=claimed[2]
            adversary = tree_product(claimed+[x for _,x in fringe],M)
            assert adversary!=result
            challenge = dict(mu=mu,degree=K,leading_coefficient=format(lc,"x"),
                             passes=[0,1],rejects=2,true_at_2=format(reads[2],"x"),
                             forged_at_2=format(claimed[2],"x"),
                             forged_cell_residue=format(adversary,"x"))
    assert not row() and challenge is not None
    assert len(set(all_terms))==len(all_terms)
    union = tree_product(all_terms,M)
    assert tree_product((int(c["residue"],16) for c in cells),M)==union
    assert gcd(union,M)==1
    endpoint_omissions = {}
    for t in (lo,hi):
        term = a+c*t
        assert term in all_terms
        altered = tree_product((x for x in all_terms if x!=term),M)
        assert altered != union
        endpoint_omissions[str(t)] = sha256(format(altered,"x").encode()).hexdigest()
    return dict(cells=cells,two_point_adversary=challenge,total_addresses=len(all_terms),
                residue=format(union,"x"),gcd=gcd(union,M),
                endpoint_omissions=endpoint_omissions)

def cold(cxx):
    f=loads(read("source_fixture.json"))
    assert (f["key"],f["state"],f["owner"],f["phase"],f["root"])==([443713,17],1,[31],1348,2652)
    assert len(f["mask"])==208 and f["mask"]==sorted(set(f["mask"]))
    q,w,d = f["q"],f["w"],64
    M = int(f["stock"],16)
    assert sha256(f["stock"].encode()).hexdigest()==(
        "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c")
    lo,hi,lo_mu,hi_mu,previous,following = window(f)
    n,a = hi-lo+1,f["a"]+f["c"]*lo
    offset = lo*pow(q,-1,w)%w
    mask = sorted((j-offset)%w for j in f["mask"])
    mus = [(mu-lo*pow(w,-1,q))%q for mu in f["mus"]]
    assert mus[f["mus"].index(lo_mu)]==0 and len(set(mus))==4
    e_lo,e_hi = (f["E"]*(f["a"]+f["c"]*t) for t in (lo,hi))
    assert f["e_lo"]<=e_lo<=e_hi<=f["e_hi"] and e_lo%32==e_hi%32==17
    assert independent(f,lo,hi,lo_mu)[0]==lo and independent(f,lo,hi,hi_mu)[-1]==hi

    source=instrument(read("fast_progression.cpp"),read("shared_suffix.cpp"))
    arg=[M,a,f["c"],n,q,w,len(mask),d,len(mus),*mask,*mus]
    args=(" ".join(map(str,arg))+"\n").encode()
    compiler=which(cxx)
    if not compiler:
        raise SystemExit("C++ compiler unavailable")
    with TemporaryDirectory(prefix="d13-width64-") as directory:
        path=Path(directory)
        (path/"trace.cpp").write_bytes(source)
        run([compiler,"-O3","-std=c++17",str(path/"trace.cpp"),"-lgmpxx","-lgmp",
             "-o",str(path/"trace")],check=True)
        trace=run([path/"trace"],input=args,stdout=PIPE,check=True).stdout

    result=audited(f,trace,lo,hi,mus,d)
    residue = int(result["residue"],16)
    M = int(f["stock"],16)
    added = [(residue*(f["a"]+f["c"]*t))%M for t in (previous,following)]
    assert all(x!=residue for x in added)
    result["outside_additions"] = [sha256(format(x,"x").encode()).hexdigest() for x in added]
    result["geometry"]=dict(source_indices=[lo,hi],e_inclusive=[e_lo,e_hi],n=n,d=d,
        old_endpoint_mus=[lo_mu,hi_mu],outside_neighbors=[previous,following],
        old_mus=f["mus"],new_mus=mus,mask_rotation=offset)
    result["instrumented_source_sha256"]=sha256(source).hexdigest()
    result["trace_sha256"]=sha256(trace).hexdigest()
    return result

def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    p=ArgumentParser(description=__doc__)
    p.add_argument("--expect",type=Path)
    p.add_argument("--cxx",default="g++")
    opts=p.parse_args()
    body=(dumps(cold(opts.cxx),sort_keys=True,separators=(",",":"))+"\n").encode()
    if opts.expect and body!=opts.expect.read_bytes():
        raise SystemExit("Width-64 receipt differs")
    print(body.decode(),end="")

if __name__=="__main__":
    main()
