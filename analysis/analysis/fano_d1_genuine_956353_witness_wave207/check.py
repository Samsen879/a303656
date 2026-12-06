from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
H = 384
M = H*prod(F[5:])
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

# Outward rational logarithmic bounds for the projected axis intervals.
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
    l = log_series(Fraction(n,1<<(e-k)))[0]
    h = log_series(Fraction(n+int(k>0),1<<(e-k)))[1]
    l = Q*(e*L2[0]+l)/L3[1]
    h = Q*(e*L2[1]+h)/L3[0]
    return l.numerator//l.denominator,ceil(h.numerator,h.denominator)

three = [1]
for _ in range(N):
    three.append(3*three[-1]%M)

def terms(P,st):
    atoms,x,y = st
    lo,hi = logs(x)
    low = logs(ceil(P,isqrt(2*V)))[0]
    high = logs(isqrt(2*V))[1]
    items = [(e,logs(q),[pow(q,j,M) for j in range(e+1)])
             for q,e in reversed(atoms)]
    tail = [0]*(len(items)+1)
    for i in range(len(items)-1,-1,-1):
        e,(_,u),_ = items[i]
        tail[i] = tail[i+1]+e*u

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

    return list(visit(0,x%M,y%M,lo,hi,0))

def row(u,j,p):
    return all(r and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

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

xs,ys = terms(A,left),terms(S,right)
assert (len(xs),len(ys))==(10341,76360)
marked = {}
for p in F[5:]:
    mod = H*p
    addresses = [310+H*((r-310)*pow(H,-1,p)%p) for r in (2,-2)]
    tab = defaultdict(list)
    for t,j in ys:
        tab[t%mod].append(j)
    hits = [(i,j) for t,i in xs for r in addresses
            for j in tab.get((r-t)%mod,())]
    assert len(hits)==(40 if p==F[5] else 0)
    for i,j in hits:
        a,d = decode(left,i),decode(right,j)
        assert A%a==S%d==0
        s,t = A//a,S//d
        q,r = divmod(a*a+d*d+s*s+t*t,2)
        assert not r and (q%64,q%3)==(27,2)
        if not B<q<=V:
            continue
        u = witness(1,1,0,a,d)
        assert u==q and i==163183587 and row(u,F.index(p)+1,p)
        marked.setdefault(u,[]).append((i,j))

assert len(marked)==14 and {len(v) for v in marked.values()}=={2}
out = {}
for u,keys in marked.items():
    a = decode(left,keys[0][0])
    d,e = (decode(right,j) for i,j in keys)
    assert d*e==S
    if not all((u*u-pow(3,e,p))%p for e in E for p in I):
        continue
    rows = tuple(p for j,p in enumerate(F,1) if row(u,j,p))
    out[u%2**32] = rows
    c,r = a*a+d*d,(A//a)**2+(S//d)**2
    J = isqrt(V*V-c*r)
    assert (ceil(V-J,c),(V+J)//c)==(1,1)
    print("D=1 native",keys,u%2**32,rows)
assert out=={2841152091:(956353,),3613405787:(956353,),
             2839633499:(29,956353)}

a,d = decode(left,163183587),decode(right,4463031434)
u = witness(1,1,0,a,d)
assert (u%F[5],u%F[5]**2)==(956352,409744661084)
ell = a*a+(A//a)**2
assert a%2==(A//a)%2==0 and ell%3==1
menus = [tuple(sig for sig in (-1,1) if all(
    pow((2*sig-ell+h*2*S)%p,(p-1)//2,p) in (0,1)
    for h in (-1,1))) for p in F]
assert menus==[(1,),(-1,1),(-1,1),(-1,1),(1,),(-1,1),(1,)]

k = 4421
K = 3*128*prod(I)*prod(p*p for p in F)
z = 364928503208219691622832898977249159654726909121297135254190353
assert K==554772186942770464510783279174065645137809958402403390918390144
assert gcd(z,K)==1 and z%16==1 and (S//C)%z!=0
assert 0<k<N

def residue_total(mod):
    d1 = pow(3,k,mod)*z%mod
    t1 = S*pow(d1,-1,mod)%mod
    return (ell+d1*d1+t1*t1)%mod

assert residue_total(128)==54
assert all(row(residue_total(p*p)*pow(2,-1,p*p)%(p*p),j,p)
           for j,p in enumerate(F,1))
assert all(((residue_total(p)*pow(2,-1,p))**2-pow(3,e,p))%p
           for e in E for p in I)
assert all((pow(d,4,p)-S*S)%p and
           (pow(3,k,p*p)*z-d)%(p*p)==0 for p in (29,F[5]))

u0 = witness(13,3,-2,a0,d0*3**951)
assert u0%2**32==174009051
assert tuple(p for j,p in enumerate(F,1) if row(u0,j,p))==F[:5]
assert all((u0*u0-pow(3,e,p))%p for e in E for p in I)
print("Formal seven-row lift and accepted D=13 control verified")