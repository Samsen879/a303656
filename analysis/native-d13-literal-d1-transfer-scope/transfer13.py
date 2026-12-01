from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import product
from math import isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

src = Path(argv[1])
assert sha256(src.read_bytes()).hexdigest() == (
    "65cba87dfa36814ca03e043a9597ac31c160553c225fa7079fe27618d0a2a055")
r = run_path(str(src))
B,C = r["B"],r["C"]
A,S = (B-C)//2,(B+C)//2
V,N = isqrt(2*B*B+25),22610
F,E,I = r["F"],r["E"],r["I"]
assert all(pow(3,e,p)==1 for j,p in enumerate(F,1)
           for i,e in enumerate(E,1) if (i&j).bit_count()%2)
minus = (613,30091)
plus = (23229617,4269313,5302369,5641553)

def val(x,p):
    k = 0
    while x%p == 0:
        x //= p
        k += 1
    return k

def strip(x,ps):
    for p in ps:
        x //= p**val(x,p)
    return x

assert [val(A,p) for p in (2,3,13,*minus)] == [4,N,1,1,1]
assert [val(S,p) for p in (2,3,13,*plus)] == [0,N,0,1,1,1,1]

def bounds(X,other):
    w = 26*(V-other)
    if w < 26*X:
        return 1,0
    dd = isqrt(w*w-676*X*X)
    return isqrt((w-dd-1)//338)+1,isqrt((w+dd)//338)

def phases(body,lo,hi):
    if lo > hi:
        return
    k = max(0,min(N,(lo.bit_length()-body.bit_length())*63093//100000))
    while k and body*3**(k-1) >= lo:
        k -= 1
    a = body*3**k
    while a < lo and k < N:
        k += 1
        a *= 3
    while lo <= a <= hi and k <= N:
        yield k,a
        k += 1
        a *= 3

def read(a,d,j=-2):
    b,e = A//a,S//d
    assert a*b == A and d*e == S
    x = 3*b-j*e-13*(3*a-j*d)
    y = j*b+3*e-13*(j*a+3*d)
    if x%26 or y%26:
        return None
    x,y = x//26,y//26
    U = B+2*(x*x+y*y)
    assert 26*U == 169*(a*a+d*d)+b*b+e*e
    for (g,h,s,t),T in (
        ((x,y,x+3*a-j*d,y+j*a+3*d),B),
        ((x+3*a,y+j*a,x-j*d,y+3*d),C),
    ):
        assert 4*((g*s-h*t)**2+(g*t+h*s)**2) == U*U-T*T
    return U

def rows(U):
    D = [U*U-3**e for e in E]
    assert min(D) > 0
    ok = tuple(p for j,p in enumerate(F,1) if all(
        (x%p==0)==bool((i&j).bit_count()%2) and x%(p*p)
        for i,x in enumerate(D,1)))
    bad = tuple((p,i) for p in I for i,x in enumerate(D,1) if x%p==0)
    return ok,bad

@cache
def phi(g,n):
    z = 3**(g*n)-1
    ds = sorted({d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)})
    for d in ds[:-1]:
        z,rem = divmod(z,phi(g,d))
        assert rem == 0
    return z

def block(g,ns):
    return prod(z//(z&-z) for n in ns for z in [phi(g,n)])

aa = 2*block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
dd = 97*3**951*block(1,(432,816,912,2448,5168,139536))
U = read(aa,dd)
assert B<U<=V and (U%64,U%3,U%2**32)==(27,2,174009051)
assert rows(U)==(F[:5],())

d0 = strip(r["d"],plus)*3**13
assert d0*5641553 == r["d"]*3**13
assert read(aa,d0) is None
U = read(aa,d0,2)
assert B<U<=V and (U%64,U%3,U%2**32)==(27,2,1133866907)
assert rows(U)==((73,29),((7,1),(7,3),(7,5),(7,7)))

def cores(bases,ps,remove):
    for i,x in enumerate(bases):
        x = strip(x,(*ps,*remove))
        for m,v in enumerate(product((0,1),repeat=len(ps))):
            yield i,m,x*prod(p**b for p,b in zip(ps,v))

def misses(T):
    def sq(x,p):
        return pow(x%p,(p-1)//2,p) in (0,1)
    def hit(p):
        if A%p==0:
            assert A%(p*p)
            return any(q%p and sq(q,p) for q in (26-T,-26-T))
        return any(sq(q+26*A,p) and sq(q-26*A,p) for q in (26-T,-26-T))
    return tuple(p for p in F if not hit(p))

for M,P in (((),()),(minus,plus)):
    ac = list(cores((r["a"],r["b"]),M,(2,3,13)))
    dc = list(cores((r["d"],r["e"]),P,(3,)))
    assert len({x for _,_,x in ac}) == len(ac)
    assert len({x for _,_,x in dc}) == len(dc)
    ds = []
    for j,n,core in dc:
        assert S%core==0
        for l,d in phases(core,*bounds(S,A)):
            ds.append((j,n,l,d,169*d*d+(S//d)**2))
    if M:
        assert [(j,n,l,misses(T)) for j,n,l,d,T in ds] == [
            (0,0,13,()),(1,7,N,(73,29)),(1,11,N-1,(29,53)),
            (1,13,N-1,(29,53)),(1,14,N-1,(29,)),
            (1,15,22595,(73,5501,53))]
    cnt,ledger = Counter(),[]
    for (i,m,core),(j,n,l,d,T) in product(ac,ds):
        for z in range(5):
            a0 = core*13*2**z
            assert A%a0==0
            for k,a in phases(a0,*bounds(A,T//26)):
                assert A%a==0
                w = 169*a*a+(A//a)**2+T
                if not 26*B<w<=26*V:
                    continue
                assert 0<k<N
                uu = [read(a,d,s) for s in (-2,2)]
                cnt["height"] += 1
                cnt["original"] += uu[0] is not None
                cnt["either"] += any(u is not None for u in uu)
                assert all(u is None or (u%64,u%3)!=(27,2) for u in uu)
                ledger.append(((i,m,j,n,z,k,l),w%26,w%1664,
                               tuple(u is not None for u in uu)))
    assert (len(ds),cnt["height"],cnt["either"],cnt["original"]) == (
        (6,236,21,10) if M else (1,10,1,0))
    digest = sha256(repr(sorted(ledger)).encode()).hexdigest()
    assert digest == (
        "1c620ae99e044c655265c5e0a9e22bb672f4581c34e08e195ba98912b98d8bbd"
        if M else
        "825132b1657e7b1675f7d3ae9bd04d8fe73013e9d9fe4ccbf931c2b898063b99")
    print(len(ds),dict(cnt),digest)
