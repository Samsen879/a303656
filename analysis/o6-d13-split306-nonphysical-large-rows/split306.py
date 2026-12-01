from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
from struct import pack
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix,str(path),"exec"),old)
for name in "F E I A B C G L H R V d e S packets phi exact row read".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
W = f*g
assert W == gcd(phi(306),3**51+1+3**26)
assert packets.count((W,1)) == 1 and gcd(f,g) == 1
rest = [v for v in packets if v != (W,1)]
stock = prod(v**t for v,t in rest)
assert gcd(stock,W*73*P*Q*78) == 1 and gcd(W,prod(F)*78) == 1

def products(block):
    out = [1]
    for v,t in block:
        out = [x*v**j for j in range(t+1) for x in out]
    assert len(out) == len(set(out))
    return out

X,Y = products(rest[:16]),sorted(products(rest[16:]))
assert (len(X),len(Y)) == (98304,262144)
assert 16*len(X)*len(Y) == 412316860416
M = P*Q
roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
panels = list(product((0,1),repeat=3))
for p in (P,Q):
    j = F.index(p)+1
    assert A%p == 0 and A%(p*p)
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    assert len(set(roots[p])) == 4
    assert all(h*h%p == (s-R)%p
               for h,s in zip(roots[p],(-26,-26,26,26)))

def core(bits):
    i,j,k = bits
    return exact(G,Q**(1-j))*P**i*73**k

def menu(K,T,p):
    b = int(K%p==0)
    u = exact(K,p**b)
    v = ([h*pow(13,-1,p)%p for h in roots[p]] if b==0
         else [exact(A,p)*pow(h,-1,p)%p for h in roots[p]])
    direct = ([h*pow(13*K,-1,p)%p for h in roots[p]] if b==0
              else [T*pow(h,-1,p)%p for h in roots[p]])
    ans = sorted(z*pow(u,-1,p)%p for z in v)
    assert ans == sorted(direct)
    return ans

def chi(z,p):
    v = pow(z,(p-1)//2,p)
    assert v in (1,p-1)
    return 1 if v==1 else -1

for ff,gg,n,signs in (
    (229,453762754059541,56,(-1,-1)),
    (f,g,120,(-1,1)),
):
    assert tuple(chi(ff*pow(gg,-1,p)%p,p) for p in (P,Q)) == signs
    Ks = [core(bits)*s for bits in panels for s in (ff,gg)]
    for p in (P,Q):
        tiles = [set(menu(K,exact(A,K),p)) for K in Ks]
        assert all(not (a&b) for a,b in combinations(tiles,2))
        if p==Q:
            colors = [{chi(z,Q) for z in tile} for tile in tiles]
            assert all(len(c)==1 for c in colors)
            assert sum(a==b for a,b in combinations(colors,2)) == n
ratio = sorted({f*pow(g,-1,Q)*h*pow(w,-1,Q)%Q
                for h,w in product(roots[Q],repeat=2)})
assert ratio == [517221,818148,1212693,4088840,4483385,4784312]

def digest(words):
    return sha256(b"".join(pack("<Q",w) for w in words)).hexdigest()

assert digest(x%M for x in X) == "4cd581e1ff21ecaf6f4b140529ac886789e2ccb0a583709123bfd959013587b5"
assert digest(y%M for y in Y) == "0bfe0e4141933d39000d8e1ae2c281c4c3ed470d9d38ff6b08d65959e8a5daf0"
right = {y%M:j for j,y in enumerate(Y)}
assert len(right) == len(Y)
invs = {m:[pow(x,-1,m) for x in X] for m in (P,Q,M)}
buckets = {p:{} for p in (P,Q)}
for p in (P,Q):
    for y in Y:
        buckets[p].setdefault(y%p,[]).append(y)

def raw(K,T,r,m):
    return (169*pow(K*r,2,m)+pow(T*pow(r,-1,m),2,m)+R)%m

pinv = pow(P,-1,Q)
targets_all, hits = [],set()
counts,best = Counter(),Counter()
for bits in panels:
    K0 = core(bits)
    T0 = exact(A,K0)
    assert T0%(W*stock) == 0
    for s in (f,g):
        K,T = K0*s,exact(T0,s)
        assert T%stock == 0 and (K&-K)==8 and K%3
        assert all((K%p==0)==bool(b) for p,b in zip((P,Q,73),bits))
        menus = {p:menu(K,T,p) for p in (P,Q)}
        targets = sorted(z+P*((w-z)*pinv%Q)
                         for z,w in product(menus[P],menus[Q]))
        assert len(set(targets)) == 16
        targets_all.extend(targets)
        for ix,inv in enumerate(invs[M]):
            for z in targets:
                iy = right.get(z*inv%M)
                if iy is not None:
                    hits.add((bits,s,ix,iy))
        lo,hi = -(-L//K),H//K
        bounds = [(-(-lo//x),hi//x) for x in X]
        for p in (P,Q):
            for x,iv,(l,h) in zip(X,invs[p],bounds):
                if l>h:
                    continue
                for z in menus[p]:
                    ys = buckets[p].get(z*iv%p,())
                    for y in ys[bisect_left(ys,l):bisect_right(ys,h)]:
                        counts[s,p,0] += 1
                        r = x*y
                        if T*pow(r,-1,13)%13 != 8*e%13:
                            continue
                        if raw(K,T,r,384) != 26*155%384:
                            continue
                        U,ok,bad = read(K*r)
                        counts[s,p,1] += 1
                        if p in ok and not bad:
                            counts[s,p,2] += 1
                            best[s] = max(best[s],len(ok))

assert digest(targets_all) == "19971c21ecfc870f801c75d96f779d2c02948b4b3b79db1747a1ff52df92fc0c"
assert [tuple(counts[s,p,j] for p in (P,Q) for j in range(3))
        for s in (f,g)] == [(1610,23,11,310,2,1),(1595,30,17,291,6,3)]
assert dict(best) == {f:2,g:2}

receipts = (
 ((0,1,1),f,89048,48673,-1,1,(59,2),157732256642,16578063340055,
  ((7,1),(7,3),(7,5),(7,7),(31,1),(31,5)),
  "0d37234936f9063aae32be120a047ee76d942460e9c2a45d70b41a73e65d6b55"),
 ((1,0,1),f,2729,56484,-1,2,(27,2),854729017515,26315161035236,
  ((7,1),(7,3),(7,5),(7,7)),
  "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"),
 ((1,1,1),g,82596,233795,1,7,(59,2),60050361222,11837363611528,
  ((23,1),),
  "7e40d7ba34df5ba44260e3fdee30744cec19769b15f91e3ac854635b8dbd9743"),
)
assert hits == {v[:4] for v in receipts}

def res(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

for bits,s,ix,iy,side,b13,heads,uP,uQ,fail,sha in receipts:
    a = core(bits)*s*X[ix]*Y[iy]
    b = exact(A,a)
    assert sha256(format(a,"x").encode()).hexdigest() == sha
    x = Fraction(3*b+2*e-13*(3*a+2*d),26)
    y = Fraction(-2*b+3*e-13*(-2*a+3*d),26)
    U = B+2*(x*x+y*y)
    t,v = 2*x+3*a+2*d,2*y-2*a+3*d
    assert (3*t-2*v,2*t+3*v)==(b,e) and a*b==A and d*e==S
    norms = (x*x+y*y,(x+3*a)**2+(y-2*a)**2,
             (x+2*d)**2+(y+3*d)**2,
             (x+3*a+2*d)**2+(y-2*a+3*d)**2)
    assert tuple(2*w for w in norms) == (U-B,U-C,U+C,U+B)
    assert 26*U == 169*a*a+b*b+R and U>V
    assert (a>H)-(a<L) == side
    assert tuple(w.denominator for w in (x,y,U)) == (13,13,13)
    assert b%13 == b13 != 8*e%13
    assert (res(U,64),res(U,3)) == heads
    assert (res(U,P*P),res(U,Q*Q)) == (uP,uQ)
    assert tuple(p for j,p in enumerate(F,1) if row(res(U,p*p),j,p)) == (P,Q)
    assert tuple((p,i) for p in I for i,k in enumerate(E,1)
                 if (res(U,p)**2-pow(3,k,p))%p==0) == fail

for s,ix,iy,tag,tr,sha in (
 (f,26185,141133,625170651,22456,
  "2479f72d873f160b66236cefec6eb637d6ebbbf3ef7720ae563f70c334731f52"),
 (g,65871,99694,2847759899,19604,
  "2bccd9861e263743e8ba9929d59cd8fbdc4e8eab62099a70ed846d71f5b54fcf"),
):
    a = core((0,1,0))*s*X[ix]*Y[iy]
    U,ok,bad = read(a)
    assert L<=a<=H and exact(A,a)%13==8*e%13
    assert (U%2**32,U%13**4,ok,bad) == (tag,tr,(73,P),())
    assert sha256(format(U,"x").encode()).hexdigest() == sha
print("16 panels, three rejected joint hits, two literal controls verified")
