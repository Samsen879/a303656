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

from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, prod
import numpy as np

def axes(i, j):
    bits = int(i) | (int(j) << 22)
    selected = [(u,v) for n,(u,v) in enumerate(pairs) if bits >> n & 1]
    u = prod(x for x,y in selected)
    v = prod(y for x,y in selected)
    aa,bb = div(a*u,v),div(b*v,u)
    assert aa*bb == A
    return aa,bb

P2 = {p:[pow(3,e,p*p) for e in E] for p in F}
Is = {p:{pow(3,e,p) for e in E} for p in I}

def exact_rows(U):
    out = []
    for j,p in enumerate(F,1):
        r = [(U*U-w)%(p*p) for w in P2[p]]
        if all(v and (v%p==0)==bool((i&j).bit_count()%2)
               for i,v in enumerate(r,1)):
            out.append(p)
    return tuple(out)

def physical(aa,bb,T):
    t = div(S,T)
    U = div(169*aa*aa+bb*bb+169*T*T+t*t,26)
    if not B<U<=V or (U%64,U%3)!=(27,2):
        return None
    if any(U*U%p in Is[p] for p in I):
        return None
    x = div(3*bb+2*t-13*(3*aa+2*T),26)
    y = div(-2*bb+3*t-13*(-2*aa+3*T),26)
    Z = ((x,y),(x+3*aa,y-2*aa),(x+2*T,y+3*T),
         (x+3*aa+2*T,y-2*aa+3*T))
    def G(i,j):
        r,s = Z[i]
        u,v = Z[j]
        return 2*(r*u-s*v),2*(r*v+s*u)
    g,h = G(0,3),G(1,2)
    assert [2*(r*r+s*s) for r,s in Z] == [U-B,U-C,U+C,U+B]
    assert [r*r+s*s for r,s in (g,h)] == [U*U-B*B,U*U-C*C]
    assert tuple(v-u for u,v in zip(g,h)) == (24*aa*T,10*aa*T)
    return U,exact_rows(U)

small = (73,29,53,1181,5501)
q = prod(small[:-1])
L,H = pairs[:22],pairs[22:]
R0 = 169*d*d+div(S,d)**2

def vals(block,p,e):
    out = np.array([1],dtype=np.int64)
    for u,v in block:
        k = pow(u*pow(v,-1,p)%p,e,p)
        out = np.concatenate((out,out*k%p))
    return out

def menu(p):
    c,h = 169*(a%p)**2%p,(b%p)**2%p
    return {y for y in {r*r%p for r in range(1,p)}
            if (c*y+h*pow(y,-1,p)+R0)%p in (26%p,-26%p)}

menus = [menu(p) for p in small]
assert menus == [{12,23},{1,13,20,28},{4,10,42,52},
                 {987,1120},{561,1445,4603,5315}]
crt = [(q//p)*pow(q//p,-1,p) for p in small[:-1]]
targets = sorted(sum(x*y for x,y in zip(v,crt))%q
                 for v in product(*menus[:-1]))
assert len(set(targets)) == 64

x = vals(L,q,2)
order = np.argsort(x,kind="stable").astype(np.int32)
xx = x[order]
del x
first = np.full(q,-1,dtype=np.int32)
starts = np.flatnonzero(np.r_[True,xx[1:]!=xx[:-1]])
first[xx[starts]] = starts
y = vals(H,q,-2)

dom = 13*128
r13 = -3*b*d*pow(2*S,-1,13)%13
head = np.array([
    gcd(r,dom)==1 and r%13==r13 and
    (169*(a%128)**2*r*r+(b%128)**2*pow(r,-2,128)+R0-26*27)%128==0
    for r in range(dom)
])
al,ar = vals(L,dom,1),vals(H,dom,1)
pl,pr = vals(L,5501,2),vals(H,5501,2)
f55 = np.zeros(5501,dtype=bool)
f55[list(menus[-1])] = True

mod = 3*prod(p*p for p in F)*prod(I)
rmod = [u*pow(v,-1,mod)%mod for u,v in pairs]
inv26 = pow(26,-1,mod)
baseleft,baseright = 169*(a%mod)**2,(b%mod)**2
cnt = Counter()
ledger = []

for target in targets:
    wanted = target*y%q
    ri = np.flatnonzero(first[wanted]>=0)
    ix = first[wanted[ri]]
    keys = wanted[ri]
    while len(ix):
        li = order[ix]
        cnt["join"] += len(li)
        ok = head[al[li]*ar[ri]%dom]
        cnt["heads"] += int(np.count_nonzero(ok))
        ok &= f55[pl[li]*pr[ri]%5501]
        cnt["fifthBase"] += int(np.count_nonzero(ok))
        for i,j in zip(li[ok].tolist(),ri[ok].tolist()):
            bits = i|(j<<22)
            r = prod(z for n,z in enumerate(rmod) if bits>>n&1)%mod
            U = (baseleft*pow(r,2,mod)+baseright*pow(r,-2,mod)+R0)*inv26%mod
            rows = exact_rows(U)
            if not set(small)<=set(rows):
                continue
            cnt["fiveExact"] += 1
            if U%3!=2 or any(U*U%p in Is[p] for p in I):
                continue
            cnt["inert"] += 1
            aa,bb = axes(i,j)
            result = physical(aa,bb,d)
            if result is None:
                continue
            U,actual = result
            assert actual==rows==F[:5]
            ledger.append((i,j,actual,(169*aa*aa+bb*bb)%73))
        ix += 1
        ok = ix<len(xx)
        ix,ri,keys = ix[ok],ri[ok],keys[ok]
        ok = xx[ix]==keys
        ix,ri,keys = ix[ok],ri[ok],keys[ok]

assert cnt==dict(join=145641865,heads=3033352,fifthBase=4340,
                 fiveExact=3247,inert=947)
assert Counter(k for _,_,_,k in ledger)=={49:122,70:123}
assert sha256(repr(sorted(ledger)).encode()).hexdigest()==(
    "e5d9f829e759a3611ab281fed5beb104290706c7a841167fe155f12a95e26be7")
print("TERMINAL",sorted(ledger))

d70 = 3**21645*prod((
    193,97,349918500307081833359618810507137,
    708131403798018443084836295117657597218779649,
    div(phi(912),69929503740236240365126534067025254191201),
    div(phi(2736),651169),div(phi(5168),149873),
    phi(8208),phi(15504),phi(46512)))
d49 = 3**18567*prod((
    17,74593,56227703611393,2670091735108484737,
    5552112548788369827470068636077979009,5302369,
    div(phi(912),1938407959056140478925730113),
    div(phi(2448),4269313),div(phi(2736),651169),
    div(phi(5168),149873),phi(7344),div(phi(8208),16417),
    phi(15504),phi(46512)))
z = 16187679256625677867052160809881835442529400691831521617453559041
for i,j,T,K,tag,expected,hashU in (
    (4123455,636277,d70,70,1177936667,(73,29,5301533),
     "6761ca6a9dd0c5567b7dca7e6e24113a91fd050449de87994b24cff417de9c96"),
    (925310,486686,d49,49,1175598171,(73,5301533),
     "427b7357062a6acfacfebe88141da77ed49b4c954965d48ffaec123d332c7ea0"),
):
    assert T%6529==0 and div(S,T)%div(z,6529)==0
    aa,bb = axes(i,j)
    assert (169*aa*aa+bb*bb)%73==K
    U,rows = physical(aa,bb,T)
    assert (U%2**32,rows,digest(U))==(tag,expected,hashU)
    print("VERIFIED_NEW",K,tag,rows)
