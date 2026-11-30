import sys
from hashlib import sha256
from pathlib import Path
from collections import Counter

D = Path(sys.argv[1]).resolve()
selection = None if len(sys.argv) < 3 or sys.argv[2] == "-" else set(sys.argv[2].split(","))
export = "--export" in sys.argv[3:]
pins = {
    "fourteenth.py": "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697",
    "thirteenth.py": "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916",
    "base205/replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "base205/frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "base205/frozen/final_cpp_canonical.json": "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
for f, h in pins.items():
    assert sha256((D / f).read_bytes()).hexdigest() == h
s = (D / "thirteenth.py").read_text().split("\nh12,h13=", 1)[0]

def patch(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)

for a, b in [
    ('"MOD = p**9"', '"MOD = p**10"'),
    ('nodes((1,)+(2,)*5,12)', 'nodes((1,)+(2,)*5,13)'),
    ('raw(line(e[0]),e[1:],13)', 'raw(line(e[0]),e[1:],14)'),
    ('t%p**13 for t in h', 't%p**14 for t in h'),
    ('len(C)==1386', 'len(C)==1848'),
    ('t%p**9 for t in c', 't%p**10 for t in c'),
    ('t%p**9 for t in f', 't%p**10 for t in f'),
    ('items())%p**8', 'items())%p**9'),
    ('"%p**8 for j"', '"%p**9 for j"'),
]:
    patch(a, b)
s = s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')
patch('P=unpack(proj(divide(project(ev(A,MOD),MOD),p**8),H.left,p),d)',
      'P=unpack(proj(divide(project(ev(A,p**9),p**9),p**8),H.left,p),d)')
patch('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
      'groups=(2,)')
patch('    for j in (range(1) if mode=="--probe14" else range(p)):',
      '    for j in (9,):')
patch('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
      '                    if tuple(t%p for t in v1)==(8,10,3,0,5): zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=list(blocks(gate,d,P,m))\n'
      '    inspect13(a,X,q0,P,parts,V,A,shifted,B,D,H,chi,raw,F,ev,d)\n'
      '    n=0\n    for q,N1,*_ in parts:\n        n+=p**len(N1)\n        if "+" not in ctl:')
s = s.replace('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)',
              '    pass')

known = set("""
af92d55e63fec5149f9273af20d952a55438effeea04b65d37ce9d8883340ea1
8f1395c58b6703dc5a82c5271ea54a15b4d16d1b8cfbe71b143b27883131e194
f1ea9a77c6f621e6defcf10b22ce200e84009b9a1016e1a383d4e4900adf0243
46045e674262adb2328fcb3ed543c15c24606372b5e604b57c41fed045d5782e
d641940f35fcd770423dae7e8a453b8fe38aede284c64d1a2d90df582c94f988
ee07fbfc1ce552ce39d6c5ebd5a958c70476521655c93edd92055deffb559a83
1a99749cec7277fb95a3652faeed54e3ee8318e410f30ddbca5f8867f4e2d0b0
d6dff6804fc7675ce440eabda5ced9fbd22dcb6dfcfae7cdf0ad1329aa3f49d0
ffcf530f3a4e47f78992af378ee71c87d7eb075c7bfdece20eede0256696c88d
5f5e23e794f53f56bd04553c3bac575cfbb1a1c45720b59087cb00971d8acb45
50ed589f7ff3c3c424bc31ac3262cb587f7692074f655b846a780faa7103c5e6
""".split())
led13, led14, controls = [], [], set()

def slices(PP, parts, d):
    groups = {}
    for q, N, *_ in parts:
        groups.setdefault(tuple(N), []).append(q)
    for N, qs in groups.items():
        K = [v+(0,)*4 for v in N] + [r.unit(d+4,d+j) for j in range(4)]
        q0 = qs[0]
        ids = [j for j in range(d) if any(q[j] != q0[j] for q in qs)]
        J = [r.unit(d+4,j) for j in ids]
        h = 6*len(K)
        mask = (1 << h)-1
        big = restrict(PP,q0+(0,)*4,K+J)
        jets = [[(e&mask,tuple((e>>(h+6*j))&63 for j in range(len(J))),c)
                 for e,c in g.items()] for g in big]
        for i,q in enumerate(qs):
            v = tuple(q[j]-q0[j] for j in ids)
            m = p**10
            out, cache = [], {}
            for rows in jets:
                f = {}
                for e,k,c in rows:
                    if k not in cache:
                        z = 1
                        for a,b in zip(v,k):
                            z = z*pow(a,b,m)%m
                        cache[k] = z
                    f[e] = f.get(e,0)+c*cache[k]
                out.append({e:c%m for e,c in f.items() if c%m})
            out = tuple(out)
            if i in (0,len(qs)-1):
                assert out == restrict(PP,q+(0,)*4,K)
            yield q,K,out

def inspect13(a,X,q0,P,parts,V,A,old,B,D,H,chi,raw,F,ev,d):
    if not parts:
        return
    assert (a,X) == ((1,47,9,0),(41,32,3,0,5))
    assert (B.rank,D.rank,H.rank,len(H.right)) == (0,1,0,4)
    h = r.digest(tuple(sorted(P.items())))
    sig = (B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    led13.append((q0,h,sig,sum(p**len(N) for _,N,*_ in parts),p**23))
    if h in known or (selection is not None and h not in selection):
        return

    eta = tuple({1<<(6*(d+j)):1} for j in range(4))
    zz = old[:chi]+plus(old[chi:],eta,p**4)
    U = plus(plus(A,substitute(V,zz),1),substitute(V,old),-1)

    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)

    C = divide(proj(ev(U,p**9),B.left,p**9),p**8)
    t = [{} for _ in range(D.n)]
    for j,G in zip(D.pivots,proj(C,D.ops,p)):
        t[j] = {e:-v%p for e,v in G.items() if v%p}
    U = plus(U,proj(t,list(zip(*B.right))),p**6)
    tail = ev(U,p**10)
    assert not any(proj(proj(tail,B.left,p**9),D.ops,p**9))
    PP = project(tail,p**10)

    def change(Y):
        return plus(ev(Y,p**10),tail,-1)

    for i in range(4):
        e = tuple({0:1} if j==i else {} for j in range(4))
        z = zz[:chi]+plus(zz[chi:],e,p**5)
        delta = plus(substitute(V,z),substitute(V,zz),-1)
        assert all(v%p**6==0 for f in delta for v in f.values())
        df = change(plus(U,delta,1))
        assert all(c%p**9==0 for f in df for c in f.values())
        assert not any(project(df,p**10))
    for j in D.pivots:
        e = tuple({0:c} if c else {} for c in B.right[j])
        df = change(plus(U,e,p**7))
        assert proj(divide(proj(df,B.left,p**10),p**9),D.ops,p)==({0:1},)
        assert not any(project(df,p**10))

    stats, bundle = Counter(), []
    for q,K,T in slices(PP,parts,d):
        m = len(K)
        G = unpack(divide(T,p**9),m)
        deg = max(map(sum,G),default=-1)
        assert deg <= 2
        roots = list(blocks(lambda t:val(G,t,5),m,G,5))
        n = sum(p**len(L) for _,L,*_ in roots)
        rank = r.constant_translation(G,m,5,degrees_from=2).rank
        stats[(m,deg,rank,n)] += 1
        bundle.append((q,r.digest(tuple(sorted(G.items()))),n))
        key = (len(parts),bool(roots))
        if key in controls:
            continue
        t = roots[0][0] if roots else (0,)*m
        v = r.add(X,evalvec(U,r.shift(q+(0,)*4,K,t)),p)
        f,x = raw(a,v,14)
        assert len(F(x,p**14))==33 and not any(F(x,p**13))
        f0 = r.divide(f,p**13)
        carry = r.matvec(D.left,r.matvec(B.left,f0))
        assert carry == val(G,t,5)
        if roots:
            v = r.shift(v,B.right,D.solve(r.negative(r.matvec(B.left,f0))),p**8)
            _,x = raw(a,v,14)
            assert not any(F(x,p**14))
        else:
            assert any(carry)
        print("RAW14",key,h,q,t,v,r.digest(x),
              [(i,z//p**13) for i,z in enumerate(F(x,p**14)) if z],x,flush=True)
        controls.add(key)

    row = (h,sig,tuple(sorted(stats.items())),sum(t[-1] for t in bundle),
           r.digest(sorted(bundle)))
    led14.append(row)
    if export:
        print("BLOCKS14",h,r.packed(sorted(bundle)),end="")
    print("C14",row,flush=True)

sys.argv = ["thirteenth.py", *[str(D/f) for f in (
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py "
    "tenth.py eleventh.py base205").split()]]
exec(s)
assert len(led13) == len({v[1] for v in led13}) == 211
assert r.digest(sorted(led13)) == "2cf2daf1deac7311b6e12c5338153189d2bc80c9d8e02e751fba2de8bd0293c7"
found = {v[0] for v in led14}
assert len(led14) == len(found)
total = sum(v[-2] for v in led14)*p**23
if selection is None:
    assert len(found)==200 and {v[1] for v in led13}-found==known
    assert total == 20*p**36
    assert r.digest(sorted(v[:4] for v in led14)) == (
        "629ada0e4adb0008d2b6da119f82c0a6ab521ba253ea8aaf76a34d29c6e6b6a1")
else:
    assert found == selection
print("PARTITION14",Counter((sig,stats,n) for _,sig,stats,n,_ in led14),
      total,r.digest(sorted(led14)),flush=True)

