from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
ps,ts = F[5:],(34,38)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
lo,hi = -(-A//isqrt(26*V)),isqrt(2*V//13)
assert hi<9*lo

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

def val(n,q):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

def refine(words):
    words = set(words)-{1}
    while True:
        s = sorted(words)
        hit = next(((x,y,gcd(x,y)) for i,x in enumerate(s) for y in s[:i]
                    if gcd(x,y)>1),None)
        if hit is None:
            return s
        x,y,g = hit
        words.difference_update((x,y))
        words.update({g,x//g,y//g}-{1})

a0 = 2*prod(odd(phi(19,d)) for d in
            (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))

indices = ds(69768)
signed = []
for d in indices:
    if d%12==6:
        k = d//6
        signed.extend(gcd(phi(1,d),3**k+1+e*3**((k+1)//2))
                      for e in (-1,1))
base = [phi(1,d) for d in indices]+signed+[a0,A//C//a0]

old = [q for q in refine(base) if any(w%q==0 for w in signed)]
D = prod(q**val(A,q) for q in old)
f = a0//gcd(D,a0)
g = (A//C//a0)//gcd(D,A//C//a0)
assert f*g*D==A//C and f%13==0 and g%13
previous = {f,13*g}

drop = {2,13,73,*ps}
free = [(q,val(A,q),val(a0,q)) for q in refine(base+list(drop))
        if q not in drop]
assert len(free)==71
assert A==C*16*13*73*prod(ps)*prod(q**e for q,e,b in free)

logs = []
for p,t in zip(ps,ts):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert p%4==1 and S%p==p-1 and val(A,p)==1 and a0%p
    tab = {pow(9,j,p):j for j in range(t)}
    assert len(tab)==t and pow(9,t,p)==1 and pow(9,t//2,p)==p-1
    logs.append(tab)

def chi(x,p):
    z = pow(x%p,(p-1)//2,p)
    return -1 if z==p-1 else z

def mask(x,p):
    return sum(1<<j for j,u in enumerate((52,-52)) if chi(u-x,p)>=0)

profiles = [
    [mask(169*pow(a0,2,p)*pow(9,j,p)%p,p) for j in range(t)]
    for p,t in zip(ps,ts)
]
assert [[j for j in range(t//2) if h[j]==0]
        for t,h in zip(ts,profiles)]==[
    [0,1,2,15],[0,3,9,12,13,14,16,17,18]
]
assert sum(all(h[k%t]==0 for h,t in zip(profiles,ts))
           for k in range(323))==36

def eta(q,j):
    return tuple(pow(q,2*j*t,p) for p,t in zip(ps,ts))

def mul(a,b):
    return tuple(x*y%p for x,y,p in zip(a,b,ps))

def inv(a):
    return tuple(pow(x,-1,p) for x,p in zip(a,ps))

steps = [((i,j),eta(q,j)) for i,(q,e,b) in enumerate(free)
         for j in range(-b,e-b+1) if j]
assert all(h!=(1,1) for a,h in steps)
two = defaultdict(list)
for (a,h),(b,k) in combinations(steps,2):
    if a[0]!=b[0]:
        two[mul(h,k)].append(tuple(sorted((a,b))))

four = set()
for h,xs in two.items():
    for x in xs:
        for y in two.get(inv(h),()):
            z = tuple(sorted(x+y))
            if len({i for i,j in z})==4:
                four.add(z)

moves = two[(1,1)]+sorted(four)
assert tuple(moves)==(
    ((32,-1),(58,-1)),
    ((4,1),(29,1),(31,1),(60,1)),
    ((6,1),(21,1),(45,-1),(47,-1)),
    ((7,1),(8,1),(16,1),(69,1)),
    ((9,-1),(42,-1),(43,-1),(66,-1)),
    ((10,1),(13,1),(22,1),(59,-1)),
    ((24,1),(52,1),(55,1),(69,1)),
    ((32,-1),(59,-1),(61,-1),(70,-1)),
    ((44,1),(48,1),(54,1),(70,-1)),
)

def depths(z):
    # T_A(a)<=26V requires lo<=a<=hi. Because hi<9*lo,
    # only the largest two powers below hi can qualify.
    a,b = -1,22611
    while a+1<b:
        k = (a+b)//2
        if z*3**k<=hi:
            a=k
        else:
            b=k
    return [k for k in (a-1,a) if k>=0 and lo<=z*3**k]

counts,seen,blocked = Counter(),set(),{}
for bits in product((0,1),repeat=len(moves)):
    sel = tuple(i for i,b in enumerate(bits) if b)
    move = tuple(sorted(sum((moves[i] for i in sel),())))
    if len({i for i,e in move})!=len(move):
        continue
    assert move not in seen
    seen.add(move)
    a = prod(free[i][0]**e for i,e in move if e>0)
    b = prod(free[i][0]**(-e) for i,e in move if e<0)
    zz,r = divmod(a0,b)
    assert r==0
    z = zz*a
    assert A%z==0

    dr = tuple(tab[pow(a*pow(b,-1,p),2,p)] for p,tab in zip(ps,logs))
    ks = depths(z)
    for k in ks:
        x = z*3**k
        direct = tuple(mask((169*pow(x,2,p)+pow(A//x,2,p))%p,p)
                       for p in ps)
        shifted = tuple(h[(k+d)%t] for h,d,t in zip(profiles,dr,ts))
        assert direct==shifted

    if not ks:
        counts["empty"] += 1
    elif all(all(h[(k+d)%t]==0 for h,d,t in zip(profiles,dr,ts))
             for k in ks):
        assert z//gcd(z,D) not in previous
        counts["double"] += 1
        blocked[sel] = (z,ks,dr)
    else:
        counts["rest"] += 1

assert len(seen)==216 and counts=={"empty":89,"double":30,"rest":97}
print("orbit shelves",dict(counts))

# Literal sign reversal after 323 on the same moved skeleton.
z = a0
for i,e in moves[2]:
    q = free[i][0]
    z = z*q**e if e>0 else z//q**(-e)
p = ps[1]
assert A%(z*3**867)==0 and depths(z)==[544]
assert [mask(169*pow(z*3**k,2,p)%p,p) for k in (544,867)]==[2,1]

for j,p in enumerate(F,1):
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def marks(u):
    return tuple(p for j,p in enumerate(F,1) if all(
        r!=0 and (r%p==0)==bool((i&j).bit_count()%2)
        for i,e in enumerate(E,1) for r in [(u*u-pow(3,e,p*p))%(p*p)]))

def witness(a,d,j):
    assert A%a==S%d==0
    s,t = A//a,S//d
    x = 3*s-j*t-13*(3*a-j*d)
    y = j*s+3*t-13*(j*a+3*d)
    assert x%26==y%26==0
    x,y = x//26,y//26
    u = B+2*(x*x+y*y)
    assert 26*u==169*(a*a+d*d)+s*s+t*t
    assert B<u<=V and (u%64,u%3)==(27,2)
    assert all((u*u-pow(3,e,p))%p for e in E for p in I)
    for i,v,w in ((4,(x,y),(x+3*a-j*d,y+j*a+3*d)),
                  (2,(x+3*a,y+j*a),(x-j*d,y+3*d))):
        r,t0 = v
        z,f0 = w
        assert 4*((r*z-t0*f0)**2+(r*f0+t0*z)**2)==u*u-3**E[i-1]
    return u%2**32,marks(u)

assert witness(a0,d0*3**951,-2)==(174009051,F[:5])
ra = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]+[d0,S//C//d0])
assert len(ra)==18 and prod(q**val(S,q) for q in ra)==S//C

def plus(code):
    i,k = divmod(code,22611)
    d = 3**k
    for q in ra:
        i,j = divmod(i,val(S,q)+1)
        d *= q**j
    assert i==0
    return d

for sel,k,code,j,offset,fingerprint in (
    ((0,2,5),2856,3765296774,-2,(0,16),3449986203),
    ((0,2,4,6,8),13600,5125732812,2,(0,2),2819364507),
):
    z,ks,dr = blocked[sel]
    assert ks==[k] and dr==offset
    assert witness(z*3**k,plus(code),j)==(fingerprint,(29,))
    print("native outside prior shelves",sel,k,code,fingerprint)