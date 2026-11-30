from collections import Counter
from itertools import combinations_with_replacement, product
from math import lcm
import sys

VERIFY = "--verify" in sys.argv
P = (43,127,211,631,883,271,379)
PH = tuple(product(range(2),range(18)))

def order(g,p):
    return next(i for i in range(1,p) if pow(g,i,p)==1)

def tag(ps,phi,u,v):
    c,d = phi
    return tuple((pow(3,c+2*u,p)+pow(5,d+18*v,p))%p for p in ps)

def orbit_table(p,g):
    d = order(g,p)
    table = [None]*p
    table[0] = (0,0,1)
    for t in range(1,p):
        if table[t] is None:
            for e in range(d):
                x = t*pow(g,e,p)%p
                assert table[x] is None
                table[x] = (t,e,d)
    return table,d

AX = {p:(order(9,p),order(pow(5,18,p),p)) for p in P}
dense = reduced = records = source_keys = target_keys = axis_keys = literal_keys = 0
for i,j in combinations_with_replacement(range(7),2):
    ps = (P[i],) if i==j else (P[i],P[j])
    a,b = (lcm(*(AX[p][k] for p in ps)) for k in range(2))
    X = [tuple(pow(9,u,p) for p in ps) for u in range(a)]
    Y = [tuple(pow(5,18*v,p) for p in ps) for v in range(b)]
    axis_keys += a+b
    gsize = len(set(X)&set(Y))
    assert gsize and a%gsize==b%gsize==0
    g = X[(a//gsize)%a]
    assert lcm(*(order(h,p) for h,p in zip(g,ps)))==gsize

    Z = [tuple(pow(q,-1,p) for q,p in zip(y,ps)) for y in Y]
    image = {tuple(x*z%p for x,z,p in zip(X[u],Z[v],ps)):(u,v)
             for u,v in product(range(a//gsize),range(b))}
    assert len(image)*gsize==a*b
    reps,mapping = {},{}
    for phi in PH:
        c,d = phi
        for psi in reps:
            e,f = psi
            ratio = tuple(pow(3,c-e,p)*pow(5,f-d,p)%p for p in ps)
            if ratio in image:
                u,v = image[ratio]
                mult = tuple(pow(3,e-c,p)*x%p for x,p in zip(X[u],ps))
                assert mult==tuple(pow(5,f-d,p)*y%p for y,p in zip(Y[v],ps))
                mapping[phi] = psi,mult
                break
        else:
            reps[phi] = None
            mapping[phi] = phi,(1,)*len(ps)

    T,d0 = orbit_table(ps[0],g[0])
    target_keys += len(T)
    if len(ps)==2:
        p1 = ps[1]
        rest = {s:orbit_table(p1,pow(g[1],s,p1))[0] for s in {1,d0}}
        target_keys += sum(map(len,rest.values()))
        inv = [pow(g[1],-e,p1) for e in range(d0)]

        def canonical(t):
            x,e,s = T[t[0]]
            y,_,z = rest[s][t[1]*inv[e]%p1]
            return (x,y),s*z
    else:
        def canonical(t):
            x,_,s = T[t[0]]
            return (x,),s

    def spectrum(H):
        out = Counter()
        for k,w in H.items():
            out[w] += canonical(k)[1]
        return out

    for psi in reps:
        H = Counter()
        for u,v in image.values():
            k,s = canonical(tag(ps,psi,u,v))
            assert gsize%s==0
            H[k] += gsize//s
        assert sum(w*canonical(k)[1] for k,w in H.items())==a*b
        records += len(H)
        reps[psi] = H

    if ps==(43,):
        assert reps[(0,1)][(0,)]==7
        assert canonical((0,))[1]==1
    if ps==(211,379):
        control = gsize,len(reps),len(image),sum(map(len,reps.values()))
        assert control==(5,2,6615,10861)
        print("positive",*control)
    if ps==(883,379):
        control = gsize,len(reps),len({
            tuple(sorted(spectrum(H).items())) for H in reps.values()})
        assert control==(1,36,6)
        print("negative",*control)

    if VERIFY:
        for phi in PH:
            L = Counter(tag(ps,phi,u,v) for u,v in product(range(a),range(b)))
            literal_keys += len(L)
            psi,mult = mapping[phi]
            H = reps[psi]
            for key,w in L.items():
                shifted = tuple(x*y%p for x,y,p in zip(key,mult,ps))
                assert H[canonical(shifted)[0]]==w
            assert spectrum(H)==Counter(L.values())

    dense += 36*a*b
    reduced += len(reps)*len(image)
    source_keys += len(image)

counts = dense,reduced,records,source_keys,target_keys,axis_keys
assert counts==(8558784,560592,453038,53040,22577,8264)
print("counts",*counts)
if VERIFY:
    assert literal_keys==6357812
    print("literal keys",literal_keys)
