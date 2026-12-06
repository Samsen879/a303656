from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
H,K = 4992,4030
M = H*prod(F)
N,Q = 22610,65536

def ds(n):
    return sorted({d for j in range(1,isqrt(n)+1) if n%j==0
                   for d in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in ds(n)[:-1]:
        z,r = divmod(z,phi(g,d))
        assert not r
    return z

def odd(z):
    return z//(z&-z)

def ceil(a,b):
    return -(-a//b)

a0 = 2*prod(odd(phi(19,d)) for d in
            (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
assert A%a0==S%d0==0
assert A%32==16 and A%13==0 and A%169 and S%13
assert K//26%64==27 and K//26%3==2

def refine(values):
    values = set(values)-{1}
    while True:
        v = sorted(values)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v) for y in v[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        values.difference_update((x,y))
        values.update({g,x//g,y//g}-{1})

def valuation(n,q):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

indices = ds(69768)
signed = []
for d in indices:
    if d%12==6:
        k = d//6
        signed.extend(gcd(phi(1,d),3**k+1+e*3**((k+1)//2))
                      for e in (-1,1))
la = [q for q in refine([phi(1,d) for d in indices]+signed+[a0,A//C//a0])
      if any(z%q==0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]
            +[d0,S//C//d0])

def stock(P,z,atoms):
    atoms = [(q,valuation(P,q)) for q in sorted(atoms)]
    D = prod(q**e for q,e in atoms)
    f,g = z//gcd(z,D),(P//z)//gcd(P//z,D)
    assert f*g*D==P and gcd(f*g,D)==1
    return atoms,f,g

left,right = stock(A//C,a0,la),stock(S//C,d0,ra)
assert (len(la),len(ra))==(23,18) and right[1:]==(1,1)
assert left[1]%13==0 and left[2]%13!=0 and left[1]!=13*left[2]
mirror = (left[0],13*left[2],left[1]//13)

def decode(st,key):
    i,k = divmod(key,N+1)
    a = st[1]*3**k
    for q,e in st[0]:
        i,j = divmod(i,e+1)
        a *= q**j
    assert i==0
    return a

def quantity(a,d):
    assert A%a==S%d==0 and a%13==0
    s,t = A//a,S//d
    u,r = divmod(169*(a*a+d*d)+s*s+t*t,26)
    assert r==0 and u%64==27 and u%3==2
    return u

def physical(u,j,p):
    return all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

for j,p in enumerate(F,1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def certify(a,d):
    u = quantity(a,d)
    assert B<u<=V
    assert all((u*u-pow(3,e,p))%p for p in I for e in E)
    s,t = A//a,S//d
    hits = []
    for j in (-2,2):
        x,xr = divmod(3*s-j*t-13*(3*a-j*d),26)
        y,yr = divmod(j*s+3*t-13*(j*a+3*d),26)
        if xr or yr:
            continue
        assert u==B+2*(x*x+y*y)
        for i,v,w in ((4,(x,y),(x+3*a-j*d,y+j*a+3*d)),
                      (2,(x+3*a,y+j*a),(x-j*d,y+3*d))):
            r,t0 = v
            z,f = w
            assert 4*((r*z-t0*f)**2+(r*f+t0*z)**2)==u*u-3**E[i-1]
        hits.append(j)
    assert len(hits)==1
    return u,hits[0],tuple(p for j,p in enumerate(F,1) if physical(u,j,p))

parents = (
    (221633022,4788535920,174009051,F[:5]),
    (117848532,4447814377,1411479835,(73,29,53)),
    (100302396,4634215948,2492174555,(73,1181,29)),
    (218444871,4701347145,518975259,(1181,29,53)),
)
pairs = []
for l,r,w,rows in parents:
    a,d = decode(left,l),decode(right,r)
    u,j,panel = certify(a,d)
    assert (u%2**32,panel)==(w,rows)
    pairs.append((a,d,u))
assert pairs[0][:2]==(a0,d0*3**951)
for st,j,expected in ((left,0,1536),(right,1,16384)):
    assert prod(len({valuation(v[j],q) for v in pairs}) for q,_ in st[0])==expected

aa,dd,u = pairs[0]
aa2,dd2,v = pairs[2]
cross,j,rows = certify(aa2,dd)
cross2 = quantity(aa,dd2)
assert cross+cross2==u+v and cross2>V
assert (u%29,v%29,cross%29,cross2%29)==(1,28,26,3)
assert (cross%2**32,j,rows)==(619443419,-2,(73,))
print("cross",cross%2**32,rows)

# Outward rational bounds for Q*log_3. The omitted terms are bounded
# by a geometric series using the first omitted denominator.
def log_series(x):
    t = (x-1)/(x+1)
    y,s = t,Fraction(0)
    for k in range(34):
        s += 2*y/(2*k+1)
        y *= t*t
    return s,s+2*y/(69*(1-t*t))

L2,L3 = log_series(Fraction(2)),log_series(Fraction(3))

@cache
def logs(x):
    e = x.bit_length()-1
    k = max(0,e-34)
    n = x>>k
    lo = log_series(Fraction(n,1<<(e-k)))[0]
    hi = log_series(Fraction(n+int(k>0),1<<(e-k)))[1]
    lo = Q*(e*L2[0]+lo)/L3[1]
    hi = Q*(e*L2[1]+hi)/L3[0]
    return lo.numerator//lo.denominator,ceil(hi.numerator,hi.denominator)

three = [1]
for _ in range(N):
    three.append(3*three[-1]%M)

def terms(P,st,side):
    atoms,f,g = st
    lo,hi = logs(f)
    # T_P(x)<=26V implies both bounds on x.
    low = logs(ceil(P,isqrt(26*V)))[0]
    high = logs(isqrt(2*V//13))[1]
    items = [(e,logs(q),[pow(q,i,M) for i in range(e+1)])
             for q,e in reversed(atoms)]
    tail = [0]*(len(items)+1)
    for i in range(len(items)-1,-1,-1):
        e,(_,u),_ = items[i]
        tail[i] = tail[i+1]+e*u

    def visit(i,x,y,l,h,c):
        if l>high or h+tail[i]+N*Q<low:
            return
        if i==len(items):
            for k in range(max(0,ceil(low-h,Q)),min(N,(high-l)//Q)+1):
                a = x*three[k]%M
                b = y*three[N-k]%M
                yield (169*a*a+b*b)%M,c*(N+1)+k,side
            return
        e,(l0,h0),pw = items[i]
        for j in range(e+1):
            yield from visit(i+1,x*pw[j]%M,y*pw[e-j]%M,
                             l+j*l0,h+j*h0,c*(e+1)+j)

    return list(visit(0,f%M,g%M,lo,hi,0))

l0,l1,r = terms(A,left,0),terms(A,mirror,1),terms(S,right,0)
assert (len(l0),len(l1),len(r))==(9825,10625,75384)
l = l0+l1
assert len(l)*len(r)==1541602800
lh = Counter(x%H for x,_,_ in l)
rh = Counter(x%H for x,_,_ in r)
head_pairs = sum(v*rh[(K-u)%H] for u,v in lh.items())
assert head_pairs==933376
print("projected heads",head_pairs)

def join(panel):
    addr,m = [K],H
    for p in panel:
        inv = pow(m,-1,p)
        addr = [u+m*((v-u)*inv%p) for u in addr for v in (26,-26)]
        m *= p
    tab = defaultdict(list)
    for x,i,_ in r:
        tab[x%m].append(i)
    return {(s,i,j) for x,i,s in l for a in addr
            for j in tab.get((a-x)%m,())}

assert not join((F[5],)) and not join((F[6],))
res = [join(panel) for panel in combinations(F[:5],4)]
good = (0,221633022,4788535920)
bad = (0,187264302,4547391628)
assert res==[{good,bad}]+[{good}]*4
assert quantity(decode(left,bad[1]),decode(right,bad[2]))>V
print("four-row base pairs",sorted(set().union(*res)))