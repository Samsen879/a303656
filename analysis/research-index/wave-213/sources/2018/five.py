from functools import cache
from math import gcd, isqrt, prod

B, C = 3**92378, 3**22610
A, S = (B-C)//2, (B+C)//2
H = 25+B*B
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
WANT = (73,1181,29,53,956353)

def divisors(n):
    return sorted({q for j in range(1,isqrt(n)+1) if n%j == 0
                   for q in (j,n//j)})

@cache
def phi(g,n):
    z = 3**(g*n)-1
    for d in divisors(n)[:-1]:
        z,r = divmod(z,phi(g,d))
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
signed = [gcd(phi(1,d),3**(d//6)+1+sgn*3**((d//6+1)//2))
          for d in divisors(69768) if d%12 == 6 for sgn in (-1,1)]
minus = base + signed + [a0,A//C//a0]
la = [q for q in refine(minus) if any(z%q == 0 for z in signed)]
ra = refine([odd(phi(1,d)) for d in divisors(139536) if 69768%d]
            + [d0,S//C//d0])

def stock(P,z,atoms):
    assert P%z == 0
    menu = [(q,val(P,q)) for q in atoms]
    G = prod(q**e for q,e in menu)
    fixed = z//gcd(z,G)
    other = (P//z)//gcd(P//z,G)
    assert fixed*other*G == P and gcd(fixed*other,G) == 1
    return menu,fixed

def product_at(menu,code):
    x = 1
    for q,e in menu:
        code,k = divmod(code,e+1)
        x *= q**k
    assert code == 0
    return x

def seed(st,code):
    i,k = divmod(code,22611)
    menu,fixed = st
    return fixed*3**k*product_at(menu,i)

left = stock(A//C,a0,refine(la+[13]))
right = stock(S//C,d0,refine(ra+[577,769,1418632417,56227703611393,6529]))
atoms = refine(refine(minus+[2,13])+[a0,A//C//a0,*F[5:]])
active = [(q,val(A,q)) for q in atoms if gcd(q,6*prod(F[5:])) == 1][:48]
half = [sorted(active[i::2]) for i in range(2)]
assert [prod(e+1 for q,e in h) for h in half] == [16777216,25165824]
G = prod(q**e for q,e in active)
a_seed = seed(left,326389785)
K = a_seed//gcd(a_seed,G)
assert A%(K*G) == 0

d_seed = seed(right,35424943221)
z,r = divmod(d_seed,3**18189)
assert r == 0 and z%3 and (S//C)%z == 0
plus = [None]+[q for q,e in right[0]]
assert plus[3] == 193

for p in (*F,*I):
    assert all(p%d for d in range(2,isqrt(p)+1))
for j,p in enumerate(F,1):
    assert all((pow(3,e,p) == 1) == bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))

def row(U,j,p):
    for i,e in enumerate(E,1):
        r = (U*U-pow(3,e,p*p))%(p*p)
        if r == 0 or (r%p == 0) != bool((i&j).bit_count()%2):
            return False
    return True

def twice_mul(a,b,c,d):
    return 2*(a*c-b*d),2*(a*d+b*c)

def replay(shelf,fixture):
    i,j,k = shelf
    ci,cj,tag,height,fail = fixture
    u,v = plus[i],plus[j]
    assert z%v == 0 and ((S//C)//z)%u == 0 and gcd(u,v) == 1
    d = z//v*u*3**k
    a = K*product_at(half[0],ci)*product_at(half[1],cj)
    s,ar = divmod(A,a)
    t,dr = divmod(S,d)
    assert ar == dr == 0 and (s-a)%2 == (t-d)%2 == 0
    x,y = (s-a)//2,(t-d)//2
    U = B+2*(x*x+y*y)
    n = 25+U*U
    assert 2*U == a*a+s*s+d*d+t*t
    assert H<n<=2*H and 10000*n//H == height
    assert (U%64,U%3,U%2**32) == (27,2,tag)

    z4 = twice_mul(x,y,x+a,y+d)
    z2 = twice_mul(x+a,y,x,y+d)
    assert sum(c*c for c in z4) == n-(25+3**E[3])
    assert sum(c*c for c in z2) == n-(25+3**E[1])
    assert tuple(p for j,p in enumerate(F,1) if row(U,j,p)) == WANT

    failures = tuple((p,i) for p in I for i,e in enumerate(E,1)
                     if (U*U-pow(3,e,p))%p == 0)
    assert failures == fail
    print(tag, height, tuple(U%(p*p) for p in WANT), failures)
    return n,z4,z2

for fixture in (
    (3294714,17702807,2097339163,19670,()),
    (4219339,11593434,974257243,13630,((7,1),(7,3),(7,5),(7,7))),
    (11919506,1018105,593037339,12850,((23,1),)),
    (14977977,1388887,1156825179,14214,((7,1),(7,3),(7,5),(7,7))),
):
    replay((13,16,20205),fixture)

for fixture in (
    (2383320,19545621,4139063835,11018,()),
    (3734748,2972934,3103411675,10272,()),
    (6650278,9522086,3545903195,13220,()),
    (12708502,1464991,3230776795,10364,((11,1),(11,5))),
):
    replay((3,17,20488),fixture)
