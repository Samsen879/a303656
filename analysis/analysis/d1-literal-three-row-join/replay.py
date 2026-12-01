from functools import cache
from math import gcd, isqrt, prod

B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)

def divisors(n):
    return sorted({q for d in range(1,isqrt(n)+1) if n%d == 0
                   for q in (d,n//d)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in divisors(n)[:-1]:
        z, r = divmod(z,phi(g,d))
        assert r == 0
    return z

def odd(n):
    return n//(n & -n)

def val(n,q):
    e = 0
    while n%q == 0:
        n //= q
        e += 1
    return e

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

a0 = 2*prod(odd(phi(19,d)) for d in
    (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))//7
d0 = 97*prod(odd(phi(1,d)) for d in (432,816,912,2448,5168,139536))
base = [phi(1,d) for d in divisors(69768)]
signed = [gcd(phi(1,d),3**(d//6)+1+sign*3**((d//6+1)//2))
          for d in divisors(69768) if d%12 == 6 for sign in (-1,1)]
minus = base + signed + [a0,A//C//a0]
la = [q for q in refine(minus) if any(z%q == 0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in divisors(139536) if 69768%d]
            + [d0,S//C//d0])

def stock(P,z,atoms):
    assert P%z == 0
    menu = [(q,val(P,q)) for q in atoms]
    D = prod(q**e for q,e in menu)
    fixed = z//gcd(z,D)
    other = (P//z)//gcd(P//z,D)
    assert fixed*other*D == P and gcd(fixed*other,D) == 1
    return menu,fixed

def dilate(menu,i):
    n = 1
    for q,e in menu:
        i,k = divmod(i,e+1)
        n *= q**k
    assert i == 0
    return n

def seed(st,code):
    i,k = divmod(code,22611)
    menu,fixed = st
    return fixed*3**k*dilate(menu,i)

left = stock(A//C,a0,refine(la+[13]))
right = stock(S//C,d0,refine(ra+[577,769,1418632417,56227703611393,6529]))
atoms = refine(refine(minus+[2,13])+[a0,A//C//a0,*F[5:]])
active = [(q,val(A,q)) for q in atoms if gcd(q,6*prod(F[5:])) == 1][:44]
G = prod(q**e for q,e in active)
half = [sorted(active[j::2]) for j in range(2)]
assert [prod(e+1 for q,e in h) for h in half] == [4194304,6291456]

for p in (*F,*I):
    assert all(p%d for d in range(2,isqrt(p)+1))
for j,p in enumerate(F,1):
    assert all((pow(3,e,p) == 1) == bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def reads(u,j,p):
    rr = [(u*u-pow(3,e,p*p))%(p*p) for e in E]
    return all(r and (r%p == 0) == bool((i&j).bit_count()%2)
               for i,r in enumerate(rr,1))

def twice_mul(a,b,c,d):
    return 2*(a*c-b*d),2*(a*d+b*c)

def replay(ac,dc,c0,c1,tag,want):
    old_a,d = seed(left,ac),seed(right,dc)
    a = old_a//gcd(old_a,G)*dilate(half[0],c0)*dilate(half[1],c1)
    s,ar = divmod(A,a)
    t,dr = divmod(S,d)
    assert ar == dr == 0
    x,xr = divmod(s-a,2)
    y,yr = divmod(t-d,2)
    assert xr == yr == 0
    u = B+2*(x*x+y*y)
    assert 2*u == a*a+d*d+s*s+t*t
    n = 25+u*u
    H = 25+B*B
    assert H < n <= 2*H and (u%64,u%3) == (27,2)
    for i,z in ((4,twice_mul(x,y,x+a,y+d)),
                (2,twice_mul(x+a,y,x,y+d))):
        assert sum(c*c for c in z) == n-(25+3**E[i-1])
    actual = tuple(p for j,p in enumerate(F,1) if reads(u,j,p))
    assert actual == want and u%2**32 == tag
    assert all((u*u-pow(3,e,p))%p for p in I for e in E)
    print(tag,actual,tuple(u%(p*p) for p in F[5:]))

a0id,d0id = 333444417,32770686208
a1id,d1id = 326389785,35424943221
for entry in (
    (a0id,d0id,1017058,19349,3882827227,(53,5301533)),
    (a1id,d1id,1016194,19565,2839633499,(29,956353)),
    (a0id,d0id,85034,4746065,480404379,(73,53,5301533)),
    (a0id,d0id,203080,1995748,1038762907,(29,53,5301533)),
    (a1id,d1id,5815,2181077,4291840475,(29,53,956353)),
    (a1id,d1id,32279,1072181,4155156891,(29,53,956353)),
):
    replay(*entry)
print("all exact")
