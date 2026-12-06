import ast
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import sha256
from itertools import product
from multiprocessing import get_context
from pathlib import Path
from time import process_time

source = Path(sys.argv.pop(1))
base = Path(sys.argv.pop(-1))
dispatch_mode = sys.argv.pop(-1)
workers = int(sys.argv.pop(-1))
sys.argv.append(str(base))
assert sha256(source.read_bytes()).hexdigest() == 'f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916'
pins = {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json":
        "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
for name, expected in pins.items():
    assert sha256((base/name).read_bytes()).hexdigest() == expected

tree = ast.parse(source.read_text())
for i, node in enumerate(tree.body):
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'groups' for t in node.targets):
        tree.body = tree.body[:i]
        break
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        f = node.value.func
        if isinstance(f, ast.Name) and f.id == "run":
            tree.body = tree.body[:i]
            break

# Redirect only the final gate. Its loop consumes len(N1) and one representative.
target = next(n for n in tree.body
              if isinstance(n, ast.FunctionDef) and n.name == "thirteenth")
loops = [n for n in ast.walk(target) if isinstance(n, ast.For)
         and isinstance(n.target, ast.Tuple)
         and [ast.unparse(x) for x in n.target.elts[:2]] == ["q", "N1"]]
assert len(loops) == 1
loops[0].iter = ast.parse("final_gate(P,d,m)", mode="eval").body
exec(compile(ast.fix_missing_locations(tree), str(source), "exec"))

def modp(xs):
    return tuple(x % p for x in xs)

def rowbasis(rows):
    basis = {}
    for row in rows:
        v = list(modp(row))
        for i,b in sorted(basis.items()):
            if v[i]:
                v = [(a-v[i]*t)%p for a,t in zip(v,b)]
        i = next((i for i,t in enumerate(v) if t), None)
        if i is None:
            continue
        v = [pow(v[i],-1,p)*t%p for t in v]
        for j,b in list(basis.items()):
            if b[i]:
                basis[j] = [(a-b[i]*t)%p for a,t in zip(b,v)]
        basis[i] = v
    return tuple(tuple(v) for _,v in sorted(basis.items()))

def translation(P,d,m,degrees_from=1):
    derivative = {}
    for a,c in P.items():
        if sum(a) < degrees_from:
            continue
        for i,e in enumerate(a):
            if e:
                b = a[:i]+(e-1,)+a[i+1:]
                rows = derivative.setdefault(b, [[0]*d for _ in range(m)])
                for row,t in zip(rows,c):
                    row[i] = e*t%p
    return r.Frame(rowbasis(row for rows in derivative.values() for row in rows),d)

# This private replay consumes only pivots/right from these translation frames.
r.constant_translation = translation

def section(axes,digits,d):
    x = [0]*d
    for i,t in zip(axes,digits):
        x[i] = t
    return tuple(x)

@lru_cache(maxsize=4096)
def quotient_roots(key):
    d,es,rows = key
    return tuple(r.axis_roots(dict(zip(es,zip(*rows))),len(rows),d,range(d)))

def final_gate(P,d,m):
    high = rowbasis(c for a,c in P.items() if sum(a)>=2)
    W = r.Frame(list(zip(*high)) if high else [[] for _ in range(m)],
                len(high)).left
    b = r.matvec(W,P.get((0,)*d,(0,)*m))
    cols = [r.matvec(W,P.get(r.unit(d,i),(0,)*m)) for i in range(d)]
    A = r.Frame(list(zip(*cols)) if cols else [[] for _ in W],d)
    origin = A.solve(r.negative(b))
    if origin is None:
        return
    if A.rank:
        packed = tuple({} for _ in range(m))
        for a,c in P.items():
            e = sum(t<<(6*i) for i,t in enumerate(a))
            for f,t in zip(packed,c):
                if t:
                    f[e] = t
        d = len(A.right)
        P = {a:modp(c) for a,c in unpack(restrict(packed,origin,A.right),d).items()
             if any(modp(c))}

    L = translation(P,d,m,2)
    J0 = r.jacobian(P,(0,)*d,m)
    U = r.Frame([[r.dot(a,b)%p for b in L.right] for a in J0],len(L.right))
    G = {}
    for a,c in P.items():
        if all(not e or i in L.pivots for i,e in enumerate(a)):
            v = r.matvec(U.left,c)
            if any(v):
                G[tuple(a[i] for i in L.pivots)] = v
    J = translation(G,L.rank,len(U.left))
    es = sorted(a for a in G if all(not e or i in J.pivots for i,e in enumerate(a)))
    key = (J.rank,tuple(tuple(a[i] for i in J.pivots) for a in es),
           rowbasis(zip(*(G[a] for a in es))) if es else ())
    for q in quotient_roots(key):
        x = section(L.pivots,section(J.pivots,q,L.rank),d)
        h = U.solve(r.negative(val(P,x,m)))
        assert h is not None
        x = r.shift(x,L.right,h)
        if A.rank:
            x = r.shift(origin,A.right,x)
        yield x,range(d-U.rank-J.rank),None,None,None

raw,F = build(14)
line = lambda j:(1,2+5*j,j,0)
packet = linepacket(raw,line)
for level,v,cert in [
    (13,(98787573,40290898,9641941,1728694,126052),None),
    (12,(4238261,1725085,436756,69278,7956),([(15,1)],6)),
]:
    assert modp(v) == (5,10,1,0,3)
    y = raw(line(1),v,level)[1]
    raw_rows = F(y,p**level)
    assert len(raw_rows)==33 and not any(raw_rows)
    assert ambient(F,tuple(t%p**12 for t in y))[1] == cert

known = {
    0: "74687b6bce31356d333358d0a5615e98c120a331840dbd83c280baeaa7c12034",
    1: "0f54acc8995c67193cad0728dd2b4757a4e15824ab068cbbd29ec127f3097811",
    4: "a94bb95e8226b9a72c4cc74b07e91a050fd34f4d79b2001b575f66ec3d49bae4",
    10:"833b68bc9a3e7defedc11a50bc57d17f3bfe2edaf950c57fdc9e5cc06d102286",
}
known_seven={
2:"da0499dfb4a52d7898d815e7f0d0cfe213c125517e9a049a3df06b33fce3ea5c",
3:"7afd46bdda1f37bcf4d0ddddf939fa6027d35280bc76d4cf2760d87e5544c00f",
5:"dec9e2d04e5b2b7afd76458536fd8ee7dba6904bd31cdca17a5889e00579a9ac",
6:"49209e82c6c05484429412c4ed63f3cf8cfe0384175075f648b3108d0ea14217",
7:"25afcb0c70a5335bab998266023dfa401e975db52e85c99104bddfe434ed93e5",
8:"85930a5caa745357c13619910ffbcc48597f49cbf2bfd25a723442d112c9804d",
9:"0a04148ca489dafbbb9e5aa90ac1cc13582a2797d691de48867082582c577e8b",
}
assert dispatch_mode in ('all','seven','known')
js = range(11) if dispatch_mode=="all" else sorted(known_seven if dispatch_mode=="seven" else known)
print('dispatch',dispatch_mode,list(js),flush=True)
known.update(known_seven)
packets = {j:packet(j) for j in js}
jobs = {(j,b):[] for j in js for b in range(p)}

for j in js:
    Q = packets[j]
    seen = set()
    for v,N,P,*_ in blocks(lambda x:modp(Q(x)),5):
        B = r.Frame(r.jacobian(P,v,6),5)

        def carry(w):
            return r.matvec(B.left,r.divide(Q(r.shift(v,N,w)),p))

        A2 = {e:c for e,c in P.items() if sum(e)==2}

        def hom(z):
            return r.matvec(B.left,val(A2,r.lin(B.right,z,5),6))

        HP,_ = r.interpolate(hom,len(B.right),2)
        units = [hom(r.unit(len(B.right),i)) for i in range(len(B.right))]
        for w,NN,*_ in blocks(carry,len(N)):
            for q in product(range(p),repeat=len(NN)):
                x = r.shift(v,N,r.shift(w,NN,q))
                key = modp(x)
                assert key not in seen
                seen.add(key)
                jobs[j,key[-1]].append((key,x,B,HP,units))

def replay(task):
    j,b = task
    Q = packets[j]
    ledger = []
    begin = process_time()
    for key,x,B,HP,units in sorted(jobs[task],key=lambda e:e[0]):
        ctl={k:set() for k in ('checked9','checked','checked11','c12','c13')}
        ctl.update(stats=Counter(),n9=0,n10=0,n11=0,n12=0,n13=0,control=False)
        zero8(Q,B,x,raw,F,line(j),ctl,HP,units,set())
        ledger.append((key,ctl['n12'],ctl['n13']))
    return task, ledger, r.digest(ledger), process_time()-begin

by_j = {j:[] for j in js}
with ProcessPoolExecutor(max_workers=workers,mp_context=get_context("fork")) as pool:
    for (j,b),part_rows,h,seconds in pool.map(replay,sorted(jobs)):
        assert h == r.digest(part_rows)
        print("shard",j,b,len(part_rows),h,round(seconds,3),flush=True)
        by_j[j].extend(part_rows)

ledger = []
for j,rows in sorted(by_j.items()):
    rows.sort()
    assert len(rows)==len({key for key,_,_ in rows})
    n12,n13 = (sum(row[i] for row in rows) for i in (1,2))
    assert n12 == (322202-(j==9))*p**30
    h = r.digest(rows)
    if j in known:
        assert h == known[j] and n13 == 21*(p**35+p**37)+(j==2)*p**31
    ledger.append((line(j),raw(line(j),O,2)[1],len(rows),n12,n13,h))
    print("parent",j,len(rows),n12,n13,h)
print("ledger",r.digest(ledger))
if dispatch_mode=='seven': assert r.digest(ledger)=='500dadc23ef622f603e3a552b552e4d92223446d0e7607498a9e9098b2a6c7e7'
if dispatch_mode=='all': assert r.digest(ledger)=='6ad06f7f73926444d48bef4dac5d1d23906074cbb18d5cc9ee08dd032024fa08'
Path('index14_'+dispatch_mode+'_exact_ledger.txt').write_text(repr(ledger)+'\n')
if dispatch_mode=="known":
    assert r.digest(ledger) == (
        "811e9f56f10c79483794a485335df9865bb773b70543a482eaaef1c0d1768c7a"
    )
