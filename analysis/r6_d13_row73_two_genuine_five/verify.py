from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

def div(x, y):
    q, r = divmod(x, y)
    assert r == 0
    return q

def digest(z):
    return sha256(format(z, "x").encode()).hexdigest()

raw = Path(__file__).with_name("stock.json").read_bytes()
assert sha256(raw).hexdigest() == "6cd0c04e27832826aabd57ee06e9cf966e3cd0fc24dc3cf5eb3c8cdd8936ab77"
stock = [(int(z,16),k) for z,k in json.loads(raw)]
assert stock == sorted(stock)

B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)

mask = 0x454114011441444011454001101141141505145451551011010400151405405151050450405554401025
a = 8*13*73*956353*16437736153*div(stock[156][0],42145615009)
a *= prod(z**((mask>>(2*i))&3) for i,(z,k) in enumerate(stock))
b = div(A,a)
assert digest(a) == "97361a440781b0191895936437e7d79e2204da0eecbdccdb87d098ded35d24d2"

@cache
def phi(n):
    ds = sorted({k for j in range(1,isqrt(n)+1) if n%j==0 for k in (j,n//j)})
    return div(3**n-1,prod(phi(k) for k in ds[:-1]))

d = 3**22061*prod((193,74593,131051115475201,205633,4269313,16417))
d *= prod(phi(n) for n in (304,2736,5168,7344,15504,46512))
t = div(S,d)
assert digest(d) == "75e0c950e390f8a1f853763499caa9c5b3b8b27e36c28fee2f219cd8a8495872"

ga,gb = [],[]
for z,k in stock:
    if z == 19:
        continue
    u,v = gcd(a,z),gcd(b,z)
    assert u*v==z and gcd(u,v)==1
    if u>1:
        ga.append(u)
    if v>1:
        gb.append(v)
indices = (
    (42,36),(20,22),(49,52),(80,49),(44,43),(17,17),(15,15),(45,45),
    (7,3),(10,11),(19,20),(2,2),(14,14),(43,40),(18,18),(26,27),
    (37,33),(54,57),(22,23),(16,16),(8,10),(23,25),
    (12,12),(27,30),(34,32),(32,31),(11,13),(46,48),(39,34),(21,24),
    (59,60),(57,59),(6,4),(51,55),(28,29),(50,53),(65,63),(25,26),
    (9,9),(29,28),(53,56),(5,5),(48,50),(41,35),
)
assert len({i for i,j in indices})==len({j for i,j in indices})==44
pairs = [(gb[i],ga[j]) for i,j in indices]
num,den = prod(u for u,v in pairs),prod(v for u,v in pairs)
assert b%num==a%den==0 and gcd(num,den)==1

for K,L,R,tag,h in (
    (70,1187275,461023,514524059,
     "24a4477b2bedc6032ed208677683aea8abbb193a85aa2fcc2e1ccacefa537f18"),
    (49,166079,128436,3900128667,
     "9543a975338fff22d58edc5182c880193d5dd3c671c6939010dcbe77c320e94f"),
):
    bits = L|(R<<22)
    sel = [(u,v) for i,(u,v) in enumerate(pairs) if bits>>i&1]
    u,v = prod(u for u,v in sel),prod(v for u,v in sel)
    aa,bb = div(a*u,v),div(b*v,u)
    assert aa*bb==A and (169*aa*aa+bb*bb)%73==K

    x = div(3*bb+2*t-13*(3*aa+2*d),26)
    y = div(-2*bb+3*t-13*(-2*aa+3*d),26)
    U = B+2*(x*x+y*y)
    Z = ((x,y),(x+3*aa,y-2*aa),(x+2*d,y+3*d),
         (x+3*aa+2*d,y-2*aa+3*d))
    def G(i,j):
        r,s = Z[i]
        v,w = Z[j]
        return 2*(r*v-s*w),2*(r*w+s*v)
    g,h1 = G(0,3),G(1,2)
    assert [2*(r*r+s*s) for r,s in Z]==[U-B,U-C,U+C,U+B]
    assert tuple(s-r for r,s in zip(g,h1))==(24*aa*d,10*aa*d)
    assert [r*r+s*s for r,s in (g,h1)]==[U*U-B*B,U*U-C*C]
    assert 26*U==169*aa*aa+bb*bb+169*d*d+t*t
    assert (U%64,U%3)==(27,2) and B<U<=V
    assert all((U*U-pow(3,e,p))%p for p in I for e in E)

    rows = []
    for j,p in enumerate(F,1):
        z = [(U*U-pow(3,e,p*p))%(p*p) for e in E]
        if all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,r in enumerate(z,1)):
            rows.append(p)
    assert rows==list(F[:5]) and U%2**32==tag and digest(U)==h
    print("VERIFIED",K,tag,U%73**2)
