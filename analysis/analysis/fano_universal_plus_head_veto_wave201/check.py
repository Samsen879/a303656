from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2
V = isqrt(2*B*B+25)
lo,hi = -(-A//isqrt(26*V)),isqrt(2*V//13)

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

def refine(words):
    words = set(words)-{1}
    while True:
        s = sorted(words)
        item = next(((x,y,gcd(x,y)) for i,x in enumerate(s) for y in s[:i]
                     if gcd(x,y)>1),None)
        if item is None:
            return s
        x,y,g = item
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
assert A%a0==S%d0==0

indices = ds(69768)
words = [phi(1,d) for d in indices]
for d in indices:
    if d%12==6:
        j = d//6
        words.extend(gcd(phi(1,d),3**j+1+e*3**((j+1)//2))
                     for e in (-1,1))
drop = {2,13,73,*F[5:]}
free = [q for q in refine(words+[a0,A//C//a0,*drop]) if q not in drop]
assert len(free)==71
move = prod(free[i] for i in (9,42,43,66))
z,r = divmod(a0,move)
assert not r and A%z==0 and z%3
a = z*3**3876
b = 3*a
assert a//3<lo<=a<b<=hi<3*b and A%b==0
s = A//a
ell = 169*a*a+s*s
ell2 = 169*b*b+(A//b)**2
assert ell2+26*S>26*V

def tplus(d,m):
    return (169*d*d+(S*pow(d,-1,m))**2)%m

assert S*S%128==113 and ell%128==100
assert {tplus(d,128) for d in range(1,128,2)}=={26}
assert (tplus(1,256),tplus(C,256))==(26,154)
assert (ell+26)%128==126==26*59%128

# Actual plus divisor reaching the real interval, with no integer trace.
rp = refine([odd(phi(1,d)) for d in ds(139536) if 69768%d]
            +[d0,S//C//d0])
assert prod(q**val(S,q) for q in rp)==S//C
i,k = divmod(3763126118,22611)
assert k in (0,22610)
d = 3**k
for q in rp:
    i,j = divmod(i,val(S,q)+1)
    d *= q**j
assert i==0 and S%d==0
T = ell+169*d*d+(S//d)**2
assert 26*B<T<=26*V and T%13==5

def row(u,j,p):
    return all(r!=0 and (r%p==0)==bool((i&j).bit_count()%2)
        for i,e in enumerate(E,1) for r in [(u*u-pow(3,e,p*p))%(p*p)])

def local_u(d,m):
    return (ell+tplus(d,m))*pow(26,-1,m)%m

D = 2703728892719623553011613081704054160740103370817
K = 16*3*13*prod(I)*prod(p*p for p in F[:6])
assert K==32074884939048956054798913186615653772797039011056
assert gcd(D,K)==1 and D%16==1 and D%3==1
assert (ell+tplus(D,3))%3==26*2%3
assert (s*s+(S*pow(D,-1,13))**2)%13==0
assert all(row(local_u(D,p*p),j,p) for j,p in enumerate(F[:6],1))
p = F[5]
assert local_u(D,p*p)==300060535514 and local_u(D,p)==p-1
assert all((local_u(D,p)**2-pow(3,e,p))%p for p in I for e in E)
assert S%D!=0

def witness(a,d,j):
    assert A%a==S%d==0
    s,t = A//a,S//d
    x,y = 3*s-j*t-13*(3*a-j*d),j*s+3*t-13*(j*a+3*d)
    assert x%26==y%26==0
    x,y = x//26,y//26
    u = B+2*(x*x+y*y)
    assert 26*u==169*(a*a+d*d)+s*s+t*t
    assert B<u<=V and (u%64,u%3)==(27,2)
    assert all((u*u-pow(3,e,p))%p for e in E for p in I)
    for i,v,w in ((4,(x,y),(x+3*a-j*d,y+j*a+3*d)),
                  (2,(x+3*a,y+j*a),(x-j*d,y+3*d))):
        r,t0 = v
        z,f = w
        assert 4*((r*z-t0*f)**2+(r*f+t0*z)**2)==u*u-3**E[i-1]
    return u%2**32,tuple(p for i,p in enumerate(F,1) if row(u,i,p))

assert witness(a0,d0*3**951,-2)==(174009051,F[:5])
print("3876 forces 59 mod 64; 3877 exceeds the height ceiling")
print("Formal six-row CRT and accepted exact coordinates verified")