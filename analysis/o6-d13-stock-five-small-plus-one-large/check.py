from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod

F = (73,1181,29,5501,53,956353,5301533)
E = (20748,45220,13260,184756,15708,20020,12540)
I = (7,11,19,23,31,101399)
P,Q = F[-2:]
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2

def exact(x,y):
    q,r = divmod(x,y)
    assert r == 0
    return q

def divisors(n):
    return sorted({d for k in range(1,isqrt(n)+1) if n%k==0
                   for d in (k,n//k)})

@cache
def phi(n):
    return exact(3**n-1,prod(phi(k) for k in divisors(n)[:-1]))

def aur(n):
    return gcd(phi(n),3**(n//6)+1+3**((n+6)//12))

d = exact(3**13*23676985187207678801*
          prod(phi(j) for j in (272,304,816,2448,2736,8208,139536)),
          1155979998277555969873265235621575441*5641553)
e = exact(S,d)
R,V = 169*d*d+e*e,isqrt(2*B*B+25)
W = 26*V-R
dd = isqrt(W*W-676*A*A)
L,H = isqrt((W-dd-1)//338)+1,isqrt((W+dd)//338)
assert R+26*A>26*B and 3*L>H and 3*P<Q
assert all(A%p==0 and A%(p*p)!=0 for p in (P,Q))

def row(U,j,p):
    m = p*p
    return all(z and (z%p==0)==bool((i&j).bit_count()%2)
               for i,k in enumerate(E,1)
               for z in [(U*U-pow(3,k,m))%m])

def residue(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def read(a):
    integral = isinstance(a,int)
    b = exact(A,a) if integral else A/a
    div = exact if integral else lambda x,y: x/y
    x = div(3*b+2*e-13*(3*a+2*d),26)
    y = div(-2*b+3*e-13*(-2*a+3*d),26)
    U = B+2*(x*x+y*y)
    norms = (x*x+y*y,(x+3*a)**2+(y-2*a)**2,
             (x+2*d)**2+(y+3*d)**2,
             (x+3*a+2*d)**2+(y-2*a+3*d)**2)
    t,v = 2*x+3*a+2*d,2*y-2*a+3*d
    assert (3*t-2*v,2*t+3*v)==(b,e) and a*b==A and d*e==S
    assert tuple(2*q for q in norms)==(U-B,U-C,U+C,U+B)
    assert 26*U==169*a*a+b*b+R and B<U<=V and L<=a<=H
    assert gcd(x.denominator*y.denominator,26)==1
    assert (residue(U,64),residue(U,3))==(27,2)
    ok = tuple(p for j,p in enumerate(F,1) if row(residue(U,p*p),j,p))
    bad = tuple((p,i) for p in I for i,k in enumerate(E,1)
                if (residue(U,p)**2-pow(3,k,p))%p==0)
    return U,ok,bad

J = (
 (3,6,17,19,24,36,72,108,114,153,228,306,459,646,684,1224,2907,
  3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,76,323,342),
 (3,6,17,24,27,36,51,57,114,153,216,459,612,646,684,1224,2907,
  3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,54,68,76,102,306,323,342),
 (3,9,12,19,24,27,57,76,102,136,152,153,171,204,228,459,646,684,
  1224,2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,68,323))
D = (4*19*19441*25480398173*647*806238245474547206594600647,
     4*37*19441*956353*25480398173*30091*58207944947919348661687*
     647*184550026574684996930158826967425388484887691903651,
     4*37*956353*647)
tags = (3368738971,3247669595,993846107)
traces = (19040,16133,8609)
hashes = (
 "5c3477705d749bc1219795567a257f21212c0c968e6ccf345e3b42888d33c3b2",
 "e55a02f47205a82afd027fa7a1209cc6665fb97fdfe526bdfc9d7d4578dbc993",
 "477ff1dc7fdb8989868834b78a68fd6ca121be3ffc05b0050dd47bb309d1c316")
aa = []
for j,g,f,tag,trace,digest in zip(J,((918,1026),(1026,),(918,)),
                                   D,tags,traces,hashes):
    a = 8*exact(prod(map(phi,j))*prod(map(aur,g)),f)
    U,ok,bad = read(a)
    assert (U%2**32,U%13**4,ok,bad)==(tag,trace,F[:5],())
    assert sha256(format(U,"x").encode()).hexdigest()==digest
    assert a%3 and (a&-a)==8 and a//13%13==10 and a%P and a%Q==0
    aa.append(a)

assert [pow(a//Q,(Q-1)//2,Q) for a in aa]==[Q-1,1,1]
for i,j,want in ((0,1,(4,0)),(0,2,(8,0)),(1,2,(4,12))):
    for p,n in zip((P,Q),want):
        s = int(p==Q)
        base = (aa[i]//p**s)*(aa[j]//p**s)%p
        sig = {(z-R)%p for z in (-26,26)
               if pow((z-R)%p,(p-1)//2,p)==1}
        pair = {x*y%p for x,y in product(sig,repeat=2)}
        for t,c in enumerate((169*base%p,pow(A//p,2,p)*pow(base,-1,p)%p)):
            assert 4*sum(pow(z*pow(c,-2,p)%p,(p-1)//4,p)==1
                         for z in pair)==n
            if s==t:
                assert c*c%p not in pair

m = Q*Q
M = 32*13*3*prod(p*p for p in F)*prod(I)
def near(z):
    n = M//m
    c = 1+n*((z-1)*pow(n,-1,m)%m)
    den = 100*M+1
    diff = (c-den)%M
    return Fraction(den+diff-(M if 2*diff>M else 0),den)

a,c = aa[1:]
h = 65227
tau = near(976499)
r = near((A//a)*pow(h,-1,m)%m)
for k,want,hwant in zip((a*r,c*tau*tau/r),
                       (4923321635779,24400088269646),(14093,15624)):
    U,ok,bad = read(k)
    assert ok==F[:5]+(Q,) and not bad and residue(U,m)==want
    assert residue(k/13,13)==10
    assert k.denominator>1 and (A/k).denominator>1
    assert (10000*(25+U*U))//(25+B*B)==hwant

G,Z = gcd(*aa),lcm(*aa)
assert A%(Z*647)==0 and Z%647 and A%(647*647)
orig = n = Z//G
parts = []
for j in divisors(69768):
    sources = (aur(j),phi(j)//aur(j)) if j%12==6 else (phi(j),)
    for v in sources:
        q = gcd(n,v)
        if q>1:
            parts.append(q)
            n //= q
assert n==1
atoms = set(parts)|{p for p in (19,73,109,433,613,30091) if orig%p==0}
atoms.update(gcd(a//G,v) for a in aa for v in parts if gcd(a//G,v)>1)
while True:
    z = sorted(atoms)
    hit = next(((v,w,gcd(v,w)) for i,v in enumerate(z) for w in z[:i]
                if gcd(v,w)>1),None)
    if hit is None:
        break
    v,w,q = hit
    atoms.difference_update((v,w))
    atoms.update({q,v//q,w//q}-{1})
packets = [(647,1)]
for v in sorted(atoms):
    j = 0
    while orig%v==0:
        j += 1
        orig //= v
    packets.append((v,j))
packets.sort()
assert orig==1 and len(packets)==36 and G%73
assert prod(j+1 for _,j in packets)==103079215104
packets.remove((73,1))
stock = prod(v**j for v,j in packets)

def products(block):
    out = [1]
    for v,j in block:
        out = [x*v**k for k in range(j+1) for x in out]
    assert len(set(out))==len(out)
    return out

X,Y = products(packets[:17]),products(packets[17:])
mods = (32,13,73,53)
M0 = prod(mods)
assert all(gcd(v,M0)==1 for v in X+Y)
buckets = {}
for y in sorted(Y):
    buckets.setdefault(y%M0,[]).append(y)
inv = [pow(x,-1,M0) for x in X]

for j,p in enumerate(F,1):
    assert all((pow(3,k,p)==1)==bool((i&j).bit_count()%2)
               for i,k in enumerate(E,1))
receipt = (
 (4377,0,"b89009a6114343f3dc59563d99fd7f3c503f149eda45ce9e280f0ab2b8a5d440"),
 (4259,0,"fc7c8e2a3a49d06c823e0ba364635d531169561b21a9415ebc28f576340b413c"),
 (4199,2,"4ca513f1ba71779aa5f4520cc9181355362cf0e8cd1c20a13a2984f05f0c875f"),
 (4194,1,"d9c8f051f5d7635c015bc602e0fc8fa7fbfb9816dc172296a01be1b7bf7ae301"),
 (4129,0,"685ebf39cc30fa4f4798575feef5cc67beea6630e1791686a3cf7bc17df76e98"),
 (4210,0,"2579d4cd99cd7607bf46eabcd5e2836fd6a02875a27152b5a217765c1f353458"),
 (4086,0,"51061f3d93dede69b4c8712a4de4baf55d8a7b6f34ec488852793a3e36ba067b"),
 (4098,0,"1c13c91fef7793c63db5048ae3e5f1aa5ea9d9719bf334eb436e96a133b57e07"))
found = set()
for (i,j,k),expected in zip(product((0,1),repeat=3),receipt):
    K = G//(1 if j else Q)*P**i*73**k
    T = exact(A,K)
    assert T%stock==0
    assert all(bool(K%p==0)==bool(b) and stock%p for p,b in zip((P,Q,73),(i,j,k)))
    def raw(r,m):
        return 169*pow(K*r,2,m)+pow(T*pow(r,-1,m),2,m)+R
    choices = ([r for r in range(1,32,2) if (raw(r,128)-26*27)%128==0],
               [T*pow(8*e,-1,13)%13],
               *([r for r in range(1,p) if raw(r,p)%p in (26,p-26)]
                 for p in (73,53)))
    terms = [[r*(M0//m)*pow(M0//m,-1,m)%M0 for r in v]
             for m,v in zip(mods,choices)]
    targets = sorted(sum(z)%M0 for z in product(*terms))
    assert len(targets)==len(set(targets))==32
    joins = five = 0
    digest = sha256()
    for x,iv in zip(X,inv):
        low,high = -(-L//(K*x)),H//(K*x)
        if low>high:
            continue
        for z in targets:
            ys = buckets.get(z*iv%M0,())
            for y in ys[bisect_left(ys,low):bisect_right(ys,high)]:
                joins += 1
                digest.update(f"{x},{y}\n".encode())
                r = x*y
                if all(row(raw(r,p*p)*pow(26,-1,p*p)%(p*p),t,p)
                       for t,p in enumerate(F[:5],1)):
                    a = K*r
                    U,ok,bad = read(a)
                    assert ok==F[:5] and not bad and a not in found
                    found.add(a)
                    five += 1
    result = joins,five,digest.hexdigest()
    assert result==expected
    print((i,j,k),*result)
assert found==set(aa)
