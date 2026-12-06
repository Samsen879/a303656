from functools import cache
from itertools import combinations, product
from math import gcd, isqrt, prod
import subprocess
import sys

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
P0 = (5,13,41,8017,92737)
P = prod(P0)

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

def block(g,indices):
    return prod(odd(phi(g,i)) for i in indices)

a0 = 2*block(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d00 = 97*block(1,(432,816,912,2448,5168,139536))
d0 = d00*3**951

def row(u,j,p):
    return all(r!=0 and (r%p==0)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1)
               for r in [(u*u-pow(3,e,p*p))%(p*p)])

for j,p in enumerate(F,1):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def target(a,d,j):
    s,r = divmod(A,a)
    t,u = divmod(S,d)
    assert r==u==0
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
        r,t = v
        z,k = w
        assert 4*((r*z-t*k)**2+(r*k+t*z)**2)==u*u-3**E[i-1]
    return u,tuple(p for i,p in enumerate(F,1) if row(u,i,p))

U,marks = target(a0,d0,-2)
assert (U%2**32,marks)==(174009051,F[:5])
assert gcd(a0,d0)==1 and gcd(A,S)==C
M = (d0*d0+a0*a0)*((S//d0)**2+(A//a0)**2)
z = isqrt(U*U-M)
X,Y = U-z,U+z
assert X*Y==M and (X%3,Y%3)==(1,0) and M>B*B
assert X%2==Y%2==1
e = 43318
assert Y%3**e==0 and Y%3**(e+1)!=0
N0 = Y//3**e
h = isqrt(V*V-M)
lo,hi = V-h,V+h

def ceil(a,b):
    return -(-a//b)

assert 5*lo>X and hi<5*X
a_cap = P*hi//X
R = isqrt(a_cap)
assert (a_cap,R)==(9640257718011,3104876)

def saturated(n,g):
    while True:
        d = gcd(n,g*g)
        if g==d:
            return g
        g=d

if len(sys.argv)>1:
    run = subprocess.run([sys.argv[1]],input=f"{R} {X:x} {N0:x}\n",
                         text=True,capture_output=True,check=True)
    assert tuple(map(int,run.stdout.split()))==(P,1)
else:
    from math import factorial
    f = factorial(R)
    assert saturated(X,gcd(X,f))==P and gcd(N0,f)==1

assert (ceil((R+1)*X,hi),ceil((R+1)**2*X,hi))==(638143,1981355002379)

roots = {
    73:[1,6,67,72],
    1181:[1,503,678,1180],
    29:[1,14,15,28],
    5501:[1,2027,3474,5500],
    53:[1,16,37,52],
    956353:[228788,449901,506452,727565],
    5301533:[553871,661532,4640001,4747662],
}
for p,v in roots.items():
    assert len(set(v))==4 and gcd(M,p)==1
    assert all((X*r+Y*pow(r,-1,p))%p in (2,p-2) for r in v)

def menu(panel):
    rs = [r for r in range(1,384,6)
          if (X*r+Y*pow(r,-1,128)-54)%128==0]
    N = 384
    for p in panel:
        inv = pow(N,-1,p)
        rs = [r+N*((s-r)*inv%p) for r in rs for s in roots[p]]
        N *= p
    return rs,N

for extra,count in (((),(228,172)),((F[5],),(0,0)),((F[6],),(0,0))):
    panel = F[:5]+extra
    rs,N = menu(panel)
    assert a_cap<N
    points = []
    for factors in product(*((1,p) for p in P0)):
        b = prod(factors)
        if b==1:
            continue
        assert X%b==0 and gcd(b,N)==1
        low,high = ceil(lo*b,X),hi*b//X
        for r in rs:
            a = b*r%N
            if low<=a<=high and gcd(a,b)==1:
                points.append((a,b))
    assert all(gcd(Y,a)==1 for a,b in points)
    physical = sum(
        all(row((X*a*pow(b,-1,p*p)+Y*b*pow(a,-1,p*p))
                *pow(2,-1,p*p)%(p*p),F.index(p)+1,p) for p in panel)
        for a,b in points
    )
    assert (len(points),physical)==count
    print("known support",extra,N,count)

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

indices = ds(69768)
left = [phi(1,d) for d in indices]
signed = []
for d in indices:
    if d%12==6:
        j = d//6
        signed.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                      for e in (-1,1))
minus = [q for q in refine(left+signed+[a0,A//C//a0])
         if any(v%q==0 for v in signed)]
plus = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]
              +[d00,S//C//d00])
assert (len(minus),len(plus))==(23,18)

def content(q,n):
    e = 0
    while n%q==0:
        n //= q
        e += 1
    return e

def decode(P,a,atoms,code):
    i,k = divmod(code,22611)
    powers = [(q,content(q,P)) for q in sorted(atoms)]
    frozen = a//gcd(a,prod(q**e for q,e in powers))
    result = frozen*3**k
    for q,e in powers:
        i,j = divmod(i,e+1)
        result *= q**j
    assert i==0 and P%result==0
    return result

slopes = [(a0,d0)]
for lc,rc,j,fingerprint,expected in (
    (117848532,4447814377,2,1411479835,(73,29,53)),
    (100302396,4634215948,2,2492174555,(73,1181,29)),
    (218444871,4701347145,2,518975259,(1181,29,53)),
):
    a = decode(A,a0,minus,lc)
    d = decode(S,d00,plus,rc)
    u,rows = target(a,d,j)
    assert (u%2**32,rows)==(fingerprint,expected)
    slopes.append((a,d))
    print("companion",lc,rc,u%2**32,rows)
assert all(a*f!=b*d for (a,d),(b,f) in combinations(slopes,2))