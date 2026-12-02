from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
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

def refine(words):
    words = set(words)-{1}
    while True:
        v = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(v) for y in v[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return v
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

def val(n,q):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

a0 = 2*prod(odd(phi(19,d)) for d in
            (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
indices = ds(69768)
signed = []
for d in indices:
    if d%12==6:
        j = d//6
        signed.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                      for e in (-1,1))
la = [q for q in refine([phi(1,d) for d in indices]+signed+[a0,A//C//a0])
      if any(z%q==0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]+[d0,S//C//d0])

def stock(P,z,atoms):
    atoms = [(q,val(P,q)) for q in sorted(atoms)]
    D = prod(q**e for q,e in atoms)
    f,g = z//gcd(z,D),(P//z)//gcd(P//z,D)
    assert f*g*D==P and gcd(f*g,D)==1
    return atoms,f,g

left,right = stock(A//C,a0,la),stock(S//C,d0,ra)
assert (len(la),len(ra))==(23,18)

def decode(st,code):
    i,k = divmod(code,N+1)
    a = st[1]*3**k
    for q,e in st[0]:
        i,j = divmod(i,e+1)
        a *= q**j
    assert i==0
    return a

def row(u,j,p):
    return all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

assert all(S%p for p in F+I)
for j,p in enumerate(F,1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def witness(D,j,k,a,d):
    assert A%a==S%d==0 and D==j*j+k*k
    s,t = A//a,S//d
    x,xr = divmod(j*s-k*t-D*(j*a-k*d),2*D)
    y,yr = divmod(k*s+j*t-D*(k*a+j*d),2*D)
    assert xr==yr==0
    u = B+2*(x*x+y*y)
    assert 2*D*u==D*D*(a*a+d*d)+s*s+t*t
    assert B<u<=V and (u%64,u%3)==(27,2)
    for i,(r,t0),(z,f) in (
        (4,(x,y),(x+j*a-k*d,y+k*a+j*d)),
        (2,(x+j*a,y+k*a),(x-k*d,y+j*d)),
    ):
        assert 4*((r*z-t0*f)**2+(r*f+t0*z)**2)==u*u-3**E[i-1]
    return u

a,d = decode(left,163183587),decode(right,4463031434)
dU = witness(1,1,0,a,d)
assert witness(1,1,0,a,S//d)==dU
assert dU%2**32==2839633499
assert tuple(p for j,p in enumerate(F,1) if row(dU,j,p))==(29,956353)
assert all((dU*dU-pow(3,e,p))%p for p in I for e in E)

k0 = val(d,3)
assert k0==4421
z0 = d//3**k0
body = S//C
other = body//z0
assert other*z0==body
ell = a*a+(A//a)**2
assert ell%128==4 and ell%3==1 and S*S%128==113
for k in (0,1):
    assert {(x*x+S*S*pow(x,-2,128))%128
            for j in range(1,128,16) for x in [3**k*j]}=={114-64*k}
W = 2*V-ell
J = isqrt(W*W-4*S*S)
lo,hi = isqrt(ceil(W-J,2)-1)+1,isqrt((W+J)//2)
assert lo<=d<=hi

def crt(rs,n,ss,m):
    k = pow(n,-1,m)
    return [a+n*((b-a)*k%m) for a in rs for b in ss],n*m

base,K = [0],1
for p in (29,956353):
    q = p*p
    assert gcd(S*d,p)==1 and (pow(d,4,p)-S*S)%p
    r = (S//d)*pow(d,-1,q)%q
    base,K = crt(base,K,(1,q-1,r,(-r)%q),q)
assert len(set(base))==16 and K==769187901972169

rp = refine(ra+[577,769,1418632417,56227703611393])
assert len(rp)==20 and prod(q**val(S,q) for q in rp)==body
orders = [j for j in ds(139536) if 69768%j]
blocks = []
for b in rp:
    if b==17:
        assert val(S,17)==2 and pow(3,8,17)==16 and pow(3,16,17)==1
        blocks.append((17**2,16))
    else:
        m = next(j for j in orders if phi(1,j)%b==0)
        assert gcd(b,m)==1 and val(S,b)==1
        blocks.append((b,m))
assert prod(b for b,m in blocks)==body
supports = {g:prod(b for b,m in blocks if m%g==0) for g in orders}

def cf(r,n):
    a,b = r,n
    k,h,v,w = 0,1,1,0
    while b:
        q,s = divmod(a,b)
        a,b = b,s
        k,h = h,k+q*h
        v,w = w,v+q*w
        t = r*w-n*h
        if t>0 and 2*t*w<n and gcd(t,w)==1:
            yield t,w

phases = range(1,22610,2)

@cache
def D(k):
    return z0*3**k

def candidates(addresses,M,g):
    cap = 1+g*M//2
    l = bisect_left(phases,lo,key=lambda k:D(k)*cap)
    h = bisect_right(phases,hi*cap,key=D)
    ig = pow(g,-1,M)
    hit = set()
    for k in phases[l:h]:
        b = D(k)
        scale = 1<<64
        ll,hh = lo*scale//b,ceil(hi*scale,b)
        ik = pow(3,k0-k,M)
        for r in addresses:
            z = r*ik%M
            if z==1 and lo<=b<=hi:
                hit.add((1,1,k))
            for flip,q in ((False,z),(True,pow(z,-1,M))):
                for t,v in cf((q-1)*ig%M,M):
                    u = v+g*t
                    if flip:
                        u,v = v,u
                    if u%g!=1 or v%g!=1 or u%3==0 or v%3==0:
                        continue
                    if ll*v<=scale*u<=hh*v and lo*v<=b*u<=hi*v:
                        hit.add((u,v,k))
    return hit

def reduced_total(u,v,k,m):
    x = (D(k)%m)*u*pow(v,-1,m)%m
    y = S*pow(x,-1,m)%m
    return (ell+x*x+y*y)%m

def formal(u,v,k):
    mods = (128,)+tuple(p*p for p in F)+I
    if any(gcd(u*v,m)!=1 for m in mods):
        return None
    def U(m):
        return reduced_total(u,v,k,m)*pow(2,-1,m)%m
    if reduced_total(u,v,k,128)!=54:
        return None
    if any((U(p)**2-pow(3,e,p))%p==0 for p in I for e in E):
        return ()
    return tuple(p for j,p in enumerate(F,1) if row(U(p*p),j,p))

total = Counter()
for g,src in supports.items():
    s1,s2 = gcd(src,other),gcd(src,z0)
    for u,v,k in candidates(base,K,g):
        total["height"]+=1
        shape = formal(u,v,k)
        total["head"]+=shape is not None
        total["inert"]+=bool(shape)
        if (u,v,k)==(1,1,k0):
            total["identity"]+=1
        else:
            assert gcd(s1,u)==gcd(s2,v)==1
assert total=={"height":157,"head":131,"inert":32,"identity":16}
assert formal(150441071552754625,1,4385)==(29,53,956353)
print("paired fibre",dict(total))

@cache
def ts(p):
    n,s = p-1,0
    while n%2==0:
        n //= 2
        s += 1
    z = next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    return n,s,pow(z,n,p)

def root(x,p):
    x %= p
    if not x:
        return (0,)
    if pow(x,(p-1)//2,p)!=1:
        return ()
    n,m,c = ts(p)
    t,r = pow(x,n,p),pow(x,(n+1)//2,p)
    while t!=1:
        i,y = 1,t*t%p
        while y!=1:
            i += 1
            y = y*y%p
        b = pow(c,1<<(m-i-1),p)
        c = b*b%p
        t,r,m = t*c%p,r*b%p,i
    assert r*r%p==x
    return r,p-r

counts = {}
factor = False
for p in (73,1181,5501,53,5301533):
    menu = {(x+y)*pow(2,-1,p)%p for s in (-1,1)
            for x in root(2*s-ell+2*S,p)
            for y in root(2*s-ell-2*S,p)}
    assert all(menu)
    rs,M0 = crt(base,K,sorted({x*pow(d,-1,p)%p for x in menu}),p)
    counts[p] = 0
    for g,src in supports.items():
        hit = candidates(rs,M0,g)
        counts[p]+=len(hit)
        s1,s2 = gcd(src,other),gcd(src,z0)
        for u,v,k in hit:
            x,y = gcd(u,s1),gcd(v,s2)
            assert (x,y)!=(u,v)
            if (p,g,u,v,k)==(53,48,310085718907210273,1,4385):
                assert x==6529 and y==1
                factor=True

assert factor and counts=={73:579,1181:1164,5501:1248,53:606,5301533:625}
q = 6529
assert all(q%i for i in range(2,isqrt(q)+1))
assert val(other,q)==1 and z0%q and phi(1,816)%q==0
assert next(j for j in ds(q-1) if pow(3,j,q)==1)==816
print("third ports",counts,"factor",q)

# Exact enumeration of the newly refined literal plus shelf.
def log_series(x):
    t = (x-1)/(x+1)
    y,s = t,Fraction(0)
    for _ in range(34):
        i=_
        s+=2*y/(2*i+1)
        y*=t*t
    return s,s+2*y/(69*(1-t*t))

L2,L3 = log_series(Fraction(2)),log_series(Fraction(3))

@cache
def logs(x):
    e = x.bit_length()-1
    k = max(0,e-34)
    n = x>>k
    l = log_series(Fraction(n,1<<(e-k)))[0]
    h = log_series(Fraction(n+int(k>0),1<<(e-k)))[1]
    l = Q*(e*L2[0]+l)/L3[1]
    h = Q*(e*L2[1]+h)/L3[0]
    return l.numerator//l.denominator,ceil(h.numerator,h.denominator)

st = stock(body,d0,refine(rp+[6529]))
assert len(st[0])==21
M = 128*K
three = [1]
for _ in range(N):
    three.append(3*three[-1]%M)

def terms(st):
    atoms,x,y = st
    l,h = logs(x)
    low = logs(ceil(S,isqrt(2*V)))[0]
    high = logs(isqrt(2*V))[1]
    items = [(e,logs(q),[pow(q,j,M) for j in range(e+1)])
             for q,e in reversed(atoms)]
    tail = [0]*(len(items)+1)
    for i in range(len(items)-1,-1,-1):
        e,(_,u),_ = items[i]
        tail[i]=tail[i+1]+e*u

    def visit(i,x,y,l,h,code):
        if l>high or h+tail[i]+N*Q<low:
            return
        if i==len(items):
            for k in range(max(0,ceil(low-h,Q)),min(N,(high-l)//Q)+1):
                a = x*three[k]%M
                b = y*three[N-k]%M
                yield (a*a+b*b)%M,code*(N+1)+k
            return
        e,(l0,h0),pw = items[i]
        for j in range(e+1):
            yield from visit(i+1,x*pw[j]%M,y*pw[e-j]%M,
                             l+j*l0,h+j*h0,code*(e+1)+j)

    return visit(0,x%M,y%M,l,h,0)

T = (d*d+(S//d)**2)%M
matches = set()
num = 0
for r,i in terms(st):
    num+=1
    if r!=T:
        continue
    w = decode(st,i)
    if lo<=w<=hi:
        assert witness(1,1,0,a,w)==dU
        matches.add(w)
assert num==606168 and matches=={d,S//d}

u0 = witness(13,3,-2,a0,d0*3**951)
assert u0%2**32==174009051
assert tuple(p for j,p in enumerate(F,1) if row(u0,j,p))==F[:5]
assert all((u0*u0-pow(3,e,p))%p for e in E for p in I)
print("refined 21-block fibre has only the reciprocal pair")