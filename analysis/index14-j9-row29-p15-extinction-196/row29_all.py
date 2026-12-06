import ast
import sys
from pathlib import Path

src = Path(sys.argv.pop(1)).read_text()
assert len(sys.argv) in (3, 4)
if len(sys.argv) == 3:
    sys.argv.append("-")
node = next(x for x in ast.parse(src).body if isinstance(x, ast.Assign)
            and any(isinstance(v, ast.Name) and v.id == "patches" for v in x.targets))
old = ast.literal_eval(node.value)
funcs = '''
led15 = []
strata29 = []
rawdone = set()

def lift15(h,a,X,V,U,zz,B,D,chi,raw,F,ev,d,source,Gkids):
    m = p**11
    env = dict(zip(ev.__code__.co_freevars,(c.cell_contents for c in ev.__closure__)))
    terms = env["terms"]

    def row(W):
        f, cache = {}, {}
        for e,c,_ in terms:
            t = c[3]%m
            if not t:
                continue
            scale = 1
            while t%(p*scale)==0:
                scale *= p
            mod = m//scale
            key = (e,mod)
            if key not in cache:
                a0 = {0:1}
                for j in e:
                    a0 = mul(a0,W[j],mod)
                cache[key] = a0
            f = add(f,cache[key],t,m)
        return f

    M = [r.matvec(list(zip(*B.left)),w) for w in D.left]
    assert r.Frame(list(zip(*M)),len(M)).solve(r.unit(6,3)) is not None

    def pivot(data,mod):
        return proj(proj(data,B.left,mod),D.ops,mod)

    I = list(zip(*B.right))
    eta = tuple({1<<(6*(d+4+j)):1} for j in range(4))
    z = zz[:chi]+plus(zz[chi:],eta,p**5)
    Y = plus(plus(U,substitute(V,z),1),substitute(V,zz),-1)
    y0 = ev(Y,p**10)
    C = divide(pivot(y0,p**10),p**9)
    b = [{} for _ in range(D.n)]
    for j,g in zip(D.pivots,C):
        e = tuple({0:c} if c else {} for c in B.right[j])
        diff = tuple(add(f,g,-1,p**10)
                     for f,g in zip(ev(plus(Y,e,p**7),p**10),y0))
        assert divide(pivot(diff,p**10),p**9) == ({0:1},)
        b[j] = {i:-c%p for i,c in g.items() if c%p}
    S = plus(Y,proj(b,I),p**7)
    assert not any(pivot(ev(S,p**10),p**10))
    Q29 = row(S)
    for j in range(4):
        e = tuple({0:1} if k==j else {} for k in range(4))
        z1 = z[:chi]+plus(z[chi:],e,p**6)
        delta = plus(substitute(V,z1),substitute(V,z),-1)
        assert all(c%p**7==0 for f in delta for c in f.values())
        assert row(plus(S,delta,1)) == Q29
    for j in D.pivots:
        e = tuple({0:c} if c else {} for c in B.right[j])
        assert row(plus(S,e,p**8)) == Q29

    hist,rec = Counter(),[]
    for q,K,T in slices((Q29,),source,d,8,m):
        d0 = len(K)-4
        for b,L,*_ in Gkids[q]:
            L1 = [v+(0,)*4 for v in L]+[r.unit(d0+4,d0+j) for j in range(4)]
            f = divide(restrict(T,b+(0,)*4,L1),p**10)[0]
            n = len(L1)
            kind = "V" if set(f)-{0} else f.get(0,0)
            if kind == "V":
                assert max(sum((k>>(6*j))&63 for j in range(n)) for k in f)<p
            hist[kind] += 1
            rec.append((q,b,n,tuple(sorted(f.items()))))
            typ = (kind if kind in (0,"V") else "N",
                   sum(len(v) for v in Gkids.values()),len(K))
            if typ in rawdone:
                continue
            w = r.shift(q+(0,)*8,K,r.shift(b+(0,)*4,L1,(0,)*n))
            v = r.add(X,evalvec(S,w),p)
            _,x = raw(a,v,15)
            ff = F(x,p**15)
            assert len(ff)==33 and not any(t%p**14 for t in ff)
            assert ff[29]==p**14*f.get(0,0)
            assert all(F(r.add(x,r.unit(32,j),p**14),p**15)[29]==ff[29]
                       for j in range(32))
            print("RAW29",h,q,b,kind,v,r.digest(x),
                  [(i,z//p**14) for i,z in enumerate(ff) if z],x,flush=True)
            rawdone.add(typ)

    counts = tuple(hist[i] for i in range(p))+(hist["V"],)
    recsha = r.digest(sorted(rec))
    strata29.append((h,counts,recsha))
    led15.append((h,len(rec),0,recsha))
    print("ROW29",h,counts,len(rec),recsha,flush=True)

'''
patches = old[:old.index("led15")]+funcs
lines = src.splitlines(keepends=True)
src = ("".join(lines[:node.lineno-1])+"patches="+repr(patches)+"\n"
       +"".join(lines[node.end_lineno:]))
i = src.index('\nexec(compile(s14,')
assert src.rfind('\nprint("TOTAL15"') >= i
src = src[:i]+"\n"+src[i:].split("\n")[1]+"\n"
exec(compile(src,"<inherited-lift15-row29>","exec"))

skip = set(targets)
new = sorted(t for t in strata29 if t[0] not in skip)
counts = tuple(sum(v[1][j] for v in new) for j in range(12))
if len(strata29) == 200:
    assert len(new)==len({v[0] for v in new})==196
    assert all(sum(v[1])==121 and v[1][0]==v[1][-1]==0 for v in new)
    assert counts == (0,0,3993,0,0,0,5324,3872,5324,0,5203,0)
    assert r.digest(new) == "7e506810968c59e0bfb9b8937feb853b801a09ea170251bd29e0a113211afbae"
    assert r.digest([v[:2] for v in new]) == (
        "f662174b508b0a93f0860dd7617d5d3a5829563e7e032f3ff4052b55c561a318")
print("TOTAL29",len(new),counts,r.digest(new),flush=True)

