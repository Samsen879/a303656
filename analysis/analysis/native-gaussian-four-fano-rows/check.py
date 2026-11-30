from functools import cache
from itertools import product
from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
M,N,D = 46189,11305,13
b,a = 3**M,3**(2*N)
A,B = (b*b-a)//2,(b*b+a)//2
H = 25+b**4
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in P+I+(13,))

@cache
def phi(g,d):
    x = 3**(g*d)-1
    for e in range(1,d):
        if d%e == 0:
            x,r = divmod(x,phi(g,e))
            assert r == 0
    return x

def odd(x):
    return x//(x&-x)

def good(U,p):
    i = P.index(p)+1
    r = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
    return all(r) and all((x%p==0)==bool((i&j).bit_count()%2)
                         for j,x in enumerate(r,1))

u = 2*prod(odd(phi(17,d))
           for d in (2,3,4,12,24,38,54,108,342,456,1368,2052,4104))
assert A%u == 0 and u%13 == 0
s = A//u

def witness(h,ds):
    v = 3**h*prod(odd(phi(1,d)) for d in ds)
    assert B%v == 0
    t = B//v
    R = 3*s-2*t-D*(3*u-2*v)
    S = 2*s+3*t-D*(2*u+3*v)
    if R%26 or S%26:
        return
    x,y = R//26,S//26
    U = b*b+2*(x*x+y*y)
    n = 25+U*U
    if not H<n<=2*H:
        return
    for j,((r,k),(z,w)) in (
        (4,((x,y),(x+3*u-2*v,y+2*u+3*v))),
        (2,((x+3*u,y+2*u),(x-2*v,y+3*v))),
    ):
        X,Y = 2*(r*z-k*w),2*(r*w+k*z)
        assert X*X+Y*Y == n-25-3**C[j-1]
    return U

def inert_ok(U):
    return all((U*U-pow(3,c,p))%p for p in I for c in C)

fixed = (18508,(48,304,816,2448,2736,5168,7344,8208,15504,46512))
U = witness(*fixed)
marks = (73,1181,29,53)
assert (U%3,U%64,U%2**32)==(2,27,608661275)
assert tuple(p for p in P if good(U,p))==marks and inert_ok(U)
assert tuple(U%(p*p) for p in marks)==(1607,1328626,88,953)

ports = (73,1181,53)
mods = (13,*ports)
Q = prod(mods)
K = 26*192*prod(p*p for p in P)*prod(I)
X = (s*s+D*D*u*u)%K

def crt(rs):
    return sum(t*(Q//p)*pow(Q//p,-1,p) for p,t in zip(mods,rs))%Q

keys = {(crt((0,*ts))-X)%Q for ts in product((26,-26),repeat=3)}
assert len(keys)==8
for p in ports:
    i = P.index(p)+1
    assert any((i&j).bit_count()%2 and pow(3,C[j-1],p)==1
               for j in range(1,8))

data = []
for k in range(1,8722):
    if 8721%k == 0:
        d = 16*k
        degree = sum(gcd(j,d)==1 for j in range(1,d+1))
        f = phi(1,d)
        data.append((d,degree,(f&-f).bit_length()-1,odd(f)%K))
assert len(data)==16 and sum(e for _,_,e,_ in data)==1

states = [(0,0,1,1,())]
for d,k,e,f in data:
    states = [z for j,i,v,w,L in states for z in
              ((j,i,v,w*f%K,L),(j+k,i+e,v*f%K,w,L+(d,)))]

counts = [0]*6
survivors, negative, inert_pass = [], [], []
for k,e,v,w,ds in states:
    for delta in ((-1,) if e else (-2,-1)):
        h = M+delta-k
        if not 0<h<2*N:
            continue
        counts[0] += 1
        V = v*pow(3,h,K)%K
        W = w*pow(3,2*N-h,K)%K
        Y = (W*W+D*D*V*V)%K
        if Y%Q not in keys:
            continue
        counts[1] += 1
        z = (X+Y)%K
        if z%26:
            continue
        r = z//26
        bad = tuple(p for p in ports if not good(r,p))
        if bad:
            negative.append((h,ds,bad))
            continue
        counts[2] += 1
        if r%3!=2 or r%64!=27:
            continue
        counts[3] += 1
        if not inert_ok(r):
            continue
        counts[4] += 1
        inert_pass.append((h,ds))
        if good(r,29):
            counts[5] += 1
            survivors.append((h,ds))

assert counts==[11748,7,5,5,2,1] and survivors==[fixed]
assert all(witness(h,ds) is not None for h,ds in inert_pass)
h,ds,bad = negative[0]
R = witness(h,ds)
assert R%2**32==4242056219 and bad==(53,)
assert (R*R-pow(3,C[0],53**2))%53**2==0
print("PASS", U%2**32, marks, counts, R%2**32)
