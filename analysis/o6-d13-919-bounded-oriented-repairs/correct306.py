from collections import Counter
from fractions import Fraction as Fr
from hashlib import sha256
from itertools import product
from math import comb, gcd, prod
from pathlib import Path
from struct import pack
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix,str(path),"exec"),old)
for name in "A B C S d e F E I G H L V R packets phi divisors exact row read".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
rest = [v for v in packets if v != (f*g,1)]
assert len(rest)+1 == len(packets)

def products(block):
    out = [1]
    for v,t in block:
        out = [x*v**j for j in range(t+1) for x in out]
    return out

X,Y = products(rest[:16]),sorted(products(rest[16:]))
assert (len(X),len(Y)) == (98304,262144)
sources = (
 ((0,1,1),f,89048,48673,
  "0d37234936f9063aae32be120a047ee76d942460e9c2a45d70b41a73e65d6b55"),
 ((1,0,1),f,2729,56484,
  "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"),
 ((1,1,1),g,82596,233795,
  "7e40d7ba34df5ba44260e3fdee30744cec19769b15f91e3ac854635b8dbd9743"),
)

def hsh(n):
    return sha256(format(n,"x").encode()).hexdigest()

def source(item):
    (i,j,k),s,ix,iy,sha = item
    a = exact(G,Q**(1-j))*P**i*73**k*s*X[ix]*Y[iy]
    assert hsh(a) == sha
    return a,exact(A,a)

def clean(n):
    for p in (2,3,13,73,P,Q):
        while n%p==0:
            n//=p
    return n

parts = []
for n in divisors(69768):
    z = phi(n)
    if n%12==6:
        q = gcd(z,3**(n//6)+1+3**((n+6)//12))
        parts.extend((clean(q),clean(exact(z,q))))
    else:
        parts.append(clean(z))
assert prod(parts) == clean(A)

def slices(a,b):
    a,b = clean(a),clean(b)
    ups,downs = [],[]
    for w in parts:
        v = gcd(a,w)
        u = exact(w,v)
        a,b = exact(a,v),exact(b,u)
        if u>1:
            ups.append(u)
        if v>1:
            downs.append(v)
    assert a==b==1
    return ups,downs

def words(vals,m):
    vals = [v%m for v in vals]
    def visit(start,r,mask,left):
        yield r,mask
        if left:
            for j in range(start,len(vals)):
                yield from visit(j+1,r*vals[j]%m,mask|(1<<j),left-1)
    return visit(0,1,0,6)

def take(vals,mask):
    return prod(v for j,v in enumerate(vals) if (mask>>j)&1)

def residue(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def rows(U):
    ok = tuple(p for j,p in enumerate(F,1) if row(residue(U,p*p),j,p))
    bad = tuple((p,i) for p in I for i,t in enumerate(E,1)
                if (residue(U,p)**2-pow(3,t,p))%p==0)
    return ok,bad

def reading(a,b):
    return Fr(169*a*a+b*b+R,26)

def geometry(a,b):
    x = Fr(3*b+2*e-13*(3*a+2*d),26)
    y = Fr(-2*b+3*e-13*(-2*a+3*d),26)
    U = B+2*(x*x+y*y)
    t,v = 2*x+3*a+2*d,2*y-2*a+3*d
    assert (3*t-2*v,2*t+3*v)==(b,e) and a*b==A and d*e==S
    norms = (x*x+y*y,(x+3*a)**2+(y-2*a)**2,
             (x+2*d)**2+(y+3*d)**2,
             (x+3*a+2*d)**2+(y-2*a+3*d)**2)
    assert tuple(2*w for w in norms)==(U-B,U-C,U+C,U+B)
    assert U == reading(a,b)
    return x,y,U

roots = {P:(445424,510929,305889,650464),
         Q:(65227,5236306,2631673,2669860)}
for p in (P,Q):
    j = F.index(p)+1
    assert A%p==0 and A%(p*p)
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    assert len(set(roots[p]))==4 and all(
        h*h%p==(sign-R)%p for h,sign in zip(roots[p],(-26,-26,26,26)))

def targets(a,b):
    menus = []
    for p in (P,Q):
        h0 = (b if a%p==0 else 13*a)%p
        assert h0 in roots[p]
        menus.append([h0*pow(h,-1,p)%p if a%p==0 else h*pow(h0,-1,p)%p
                      for h in roots[p]])
    return sorted(x+P*((y-x)*pow(P,-1,Q)%Q) for x,y in product(*menus))

ledger = (
 (37,37,29,1,1,2,961,(17515446912,6517981184),
  "7a259d7c8bb10c92c29300a92b953e5b7c58a9be574875d6a38361ed86e473a8"),
 (40,35,25,1,1,1,901,(554092990464,9965666340),
  "01119ad11e4da6f75b993d5ae1ebdc3d59d39c71494fcaadeb08b0e2c0007dc4"),
 (39,36,31,1,0,1,2892,(19327452162,706741504),
  "133ced56f317bca837c371d4b82eebf7c55859b75bcd8eb92e8af504220c896a"),
)

m = P*Q
for item,proof in zip(sources,ledger):
    a,b = source(item)
    ups,downs = slices(a,b)
    assert (len(ups),len(downs)) == proof[:2]
    zs = targets(a,b)
    assert len(set(zs)) == 16
    table = {}
    for r,mask in words(ups,m):
        hit = table.get(r)
        if hit is None:
            table[r] = mask
        elif isinstance(hit,list):
            hit.append(mask)
        else:
            table[r] = [hit,mask]
    pairs = []
    for r,vm in words(downs,m):
        for z in zs:
            hit = table.get(z*r%m)
            if hit is not None:
                pairs.extend((um,vm) for um in
                             (hit if isinstance(hit,list) else [hit]))
    del table
    dg = sha256(b"".join(pack("<QQ",*p) for p in sorted(pairs))).hexdigest()
    assert len(pairs)==proof[2] and dg==proof[-1]

    oldU = reading(a,b)
    c = Counter()
    for um,vm in pairs:
        u,v = take(ups,um),take(downs,vm)
        aa,bb = exact(a*u,v),exact(b*v,u)
        assert aa*bb==A and (aa<L or aa>H)
        U = reading(aa,bb)
        ok,inert = rows(U)
        assert {P,Q}<=set(ok)
        same = all(residue(U-oldU,p*p)==0 for p in (P,Q))
        assert same == all((u*u-v*v)%(p*p)==0 for p in (P,Q))
        if same:
            assert aa==a
            c["same"]+=1
        if bb%13==8*e%13:
            c["orientation"]+=1
            x,y,U = geometry(aa,bb)
            assert x.denominator==y.denominator==U.denominator==1
            c["heads"] += (U%64,U%3)==(27,2)
            assert (um,vm)==proof[7]
            margin = max(Fr(L,aa),Fr(aa,H))
            assert 2**proof[6]<=margin<2**(proof[6]+1)
            if item==sources[2]:
                assert ok==(29,P,Q) and inert==() and U%64==59
    assert (c["orientation"],c["heads"],c["same"])==proof[3:6]
    print(item[0],len(pairs),dict(c),dg,flush=True)

# Original integer height and orientation control from the middle source.
a,b = source(sources[1])
ups,downs = slices(a,b)
aa = exact(a*take(ups,134217730),take(downs,34))
assert exact(A,aa)%13==8*e%13 and L<=aa<=H
U,ok,bad = read(aa)
assert (U%2**32,U%13**4,ok,bad)==(649696987,7268,(29,),())
assert hsh(U)=="892dc57ec3c831c6a6643f483336ac71d70d668f59415362b8397c2cad4f39f0"

# Rational correction of the same source, retaining both literal large readings.
Z = {13:5,3:1,32:1,P*P:1,Q*Q:1,
     73**2:20,1181**2:102,29**2:3,5501**2:716,53**2:10,
     7:2,11:1,19:1,23:1,31:1,101399:1}
M = prod(Z)
z = sum(r*(M//q)*pow(M//q,-1,q) for q,r in Z.items())%M
den = 101*M+1
assert 100*a < H-L
mid = Fr(L+H,2*a)
k = (mid*den-z+Fr(M,2))//M
lam = Fr(z+M*k,den)
aa,bb = a*lam,b/lam
assert L<=aa<=H and residue(bb,13)==8*e%13
assert aa.denominator>1 and bb.denominator>1
x,y,U = geometry(aa,bb)
assert (residue(U,64),residue(U,3))==(27,2)
assert rows(U)==(F,())
assert tuple(residue(U,p*p) for p in (P,Q))==(854729017515,26315161035236)
assert 10000*(25+U*U)//(25+B*B)==13749
print("bounded correction obstruction and both controls verified")
