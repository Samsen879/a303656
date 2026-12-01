from bisect import bisect_left, bisect_right
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
from struct import pack
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix, str(path), "exec"), old)
for name in "F E A B G L H R e packets phi exact row read".split():
    globals()[name] = old[name]

P, Q = F[-2:]
f, g = 229, 453762754059541
W = f*g
assert W == phi(57) == 103911670679634889
assert packets.count((W,1)) == 1 and gcd(f,g) == 1
assert gcd(W,prod(F)*78) == 1
rest = [v for v in packets if v != (W,1)]
stock = prod(v**t for v,t in rest)
assert gcd(stock,W*73*P*Q*78) == 1

def products(block):
    out = [1]
    for v,t in block:
        out = [x*v**j for j in range(t+1) for x in out]
    assert len(out) == len(set(out))
    return out

X, Y = products(rest[:16]), sorted(products(rest[16:]))
assert (len(X),len(Y)) == (98304,262144)
assert 16*len(X)*len(Y) == 412316860416
M = P*Q
roots = {P: ((445424,510929),(305889,650464)),
         Q: ((65227,5236306),(2631673,2669860))}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p == 0 and A%(p*p)
    assert all((pow(3,t,p)==1) == bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    for sign,pair in zip((-26,26),roots[p]):
        assert len(set(pair)) == 2
        assert all(0<h<p and h*h%p==(sign-R)%p for h in pair)

def menu(K,T,p):
    hs = [h for pair in roots[p] for h in pair]
    if K%p:
        assert T%p == 0
        return sorted(h*pow(13*K,-1,p)%p for h in hs)
    assert T%p
    return sorted(T*pow(h,-1,p)%p for h in hs)

def digest(words):
    return sha256(b"".join(pack("<Q",v) for v in words)).hexdigest()

assert digest(x%M for x in X) == "4cd581e1ff21ecaf6f4b140529ac886789e2ccb0a583709123bfd959013587b5"
assert digest(y%M for y in Y) == "34ba058b476427cdf3e51381beafab1bda1365c6d26b6f2be6f442136d60a25e"
right = {y%M for y in Y}
assert len(right) == len(Y)
invs = {m:[pow(x,-1,m) for x in X] for m in (P,Q,M)}
buckets = {p:{} for p in (P,Q)}
for p in (P,Q):
    for y in Y:
        buckets[p].setdefault(y%p,[]).append(y)

def raw(K,T,r,m):
    return (169*pow(K*r,2,m)+pow(T*pow(r,-1,m),2,m)+R)%m

def core(bits):
    i,j,k = bits
    return exact(G,Q**(1-j))*P**i*73**k

pinv = pow(P,-1,Q)
all_targets = []
totals, best = Counter(), Counter()
for bits in product((0,1),repeat=3):
    K0 = core(bits)
    T0 = exact(A,K0)
    assert T0%(W*stock) == 0
    assert all((K0%p==0)==bool(v) for p,v in zip((P,Q,73),bits))
    for s in (f,g):
        K,T = K0*s,exact(T0,s)
        assert T%stock == 0 and K%3 and (K&-K)==8
        menus = {p:sorted(z*pow(s,-1,p)%p for z in menu(K0,T0,p))
                 for p in (P,Q)}
        assert all(menus[p]==menu(K,T,p) for p in (P,Q))
        targets = sorted(z+P*((w-z)*pinv%Q)
                         for z,w in product(menus[P],menus[Q]))
        assert len(set(targets)) == 16
        assert all(z*v%M not in right for v in invs[M] for z in targets)
        all_targets.extend(targets)
        lo,hi = -(-L//K),H//K
        bounds = [(-(-lo//x),hi//x) for x in X]
        c = Counter()
        for p in (P,Q):
            for x,iv,(l,h) in zip(X,invs[p],bounds):
                if l>h:
                    continue
                for z in menus[p]:
                    ys = buckets[p].get(z*iv%p,())
                    for y in ys[bisect_left(ys,l):bisect_right(ys,h)]:
                        c[p,0] += 1
                        r = x*y
                        if T*pow(r,-1,13)%13 != 8*e%13:
                            continue
                        # For integral U, these are U=27 mod 64 and U=2 mod 3.
                        if raw(K,T,r,384) != 26*155%384:
                            continue
                        U,ok,bad = read(K*r)
                        c[p,1] += 1
                        if p in ok and not bad:
                            c[p,2] += 1
                            best[s] = max(best[s],len(ok))
                            assert len(ok)<6
        for (p,j),n in c.items():
            totals[s,p,j] += n
        print(bits,s,[tuple(c[p,j] for j in range(3)) for p in (P,Q)])

assert digest(all_targets) == "62bc049cf02697af219b39e5ac4fc5a7838def035956018b24cc04d3077311c9"
assert [tuple(totals[s,p,j] for p in (P,Q) for j in range(3))
        for s in (f,g)] == [(1588,40,20,290,11,5),(1481,26,12,280,6,2)]
assert dict(best) == {f:3,g:2}

controls = (
 (f,(1,0,1),23532,118467,4134023259,5762,(29,53,P),13503,
  "b02e0ad24486c4453c0e523cb87d49fb2244ca4d5286c40a9bf42f286ac8a8cf"),
 (f,(1,0,0),33446,120953,1466638619,10391,(Q,),13707,
  "c42b4759fac19e2cd8e44c17ce17fa092276948bd54fb33d44ce2681b18e6f55"),
 (g,(1,0,0),60645,95165,3264871515,21706,(29,Q),18888,
  "54689ba35eb68626c462150e8a210beb10281f19bff37fd4d742dd83d3da228f"),
)
qr = {}
for s,bits,ix,iy,tag,tr,rows,h,sha in controls:
    r = X[ix]*Y[iy]
    a = core(bits)*s*r
    U,ok,bad = read(a)
    assert L<=a<=H and exact(A,a)%13==8*e%13
    assert (U%2**32,U%13**4,ok,bad) == (tag,tr,rows,())
    assert 10000*(25+U*U)//(25+B*B) == h
    assert sha256(format(U,"x").encode()).hexdigest() == sha
    if Q in rows:
        qr[s] = r
        assert (U%Q**2,U*U%P) == {
            f:(10598162081974,134902),g:(14866606552396,215182)}[s]

hs = [h for pair in roots[Q] for h in pair]
ratio = sorted({f*pow(g,-1,Q)*a*pow(b,-1,Q)%Q for a,b in product(hs,repeat=2)})
assert ratio == [224040,1070536,2050558,3250975,4230997,5077493]
assert all(pow(z,(Q-1)//2,Q)==Q-1 for z in ratio)
m = Q*Q
u = qr[g]*pow(qr[f],-1,m)%m
u0 = u%Q
assert qr[g]*pow(qr[f],-1,13)%13 == f*pow(g,-1,13)%13 == 2
assert (u0,(u-u0)//Q) == (5077493,2964478)
K = core((1,0,0))*g
T = exact(A,K)
def reading(t):
    return raw(K,T,qr[f]*t,m)*pow(26,-1,m)%m
z = reading(u0)**2%m
slope = exact((reading(u0+Q)**2-z)%m,Q)
bad = sorted(exact((pow(3,t,m)-z)%m,Q)*pow(slope,-1,Q)%Q
             for i,t in enumerate(E,1) if (i&7).bit_count()%2)
assert bad == [568403,1678855,2755497,5083945]
assert all(not row(reading(u0+Q*k),7,Q) for k in bad)
assert row(reading(u),7,Q)
print("split stock, original controls, and exact Q carry verified")
