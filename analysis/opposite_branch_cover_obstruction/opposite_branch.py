from math import isqrt
from fractions import Fraction as Q

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w = a
    u,v = b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def power(a,n,q):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,q)
        a = mul(a,a,q)
        n //= 2
    return b

def t(z):
    return 500*z**4+180*z*z

def F(s,p):
    q = p*p
    v = pow(1-5*s*s,-1,q)
    y,w = (1+5*s*s)*v,2*s*v
    return t(2*y*w*pow(5,-1,q)%q)%q

def hitmod(p):
    assert power(beta,M//2,p)==(1,0)
    y,w = power(beta,R//2,p)
    return w*pow(y+1,-1,p)%p

def literal(q):
    return t(power(beta,R,q)[1]*pow(5,-1,q)%q)%q

# Unchanged CRT. 38 odd-prime rows, nine dyadic rows, two controls.
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = {24,27,28,30,31,38,39,43,44}
odd = [(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
assert power(beta,R,100)==power(beta,M,100)==(1,0)
assert power(beta,R//2,25)==(24,0) and power(beta,M//2,25)==(1,0)
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dyadic)
bad = dyadic|{o for c,o in odd if c==1}
for (c,o),p in zip(odd,ps):
    q = p*p
    assert prime(p) and p%4==3 and power(beta,M,q)==(1,0)
    res = (c*literal(q)+o)%q
    assert res and res%p==0
    if (c,o)==(2,73):
        assert p==4259 and res==p*4017
for p,extras in [(3,[3,6,12,15,21,33]),(7,[13,20]),(11,[11,22])]:
    q = p*p
    assert power(beta,M,q)==(1,0)
    for o in extras:
        r = (literal(q)+o)%q
        assert r and r%p==0
        bad.add(o)
assert len(bad)==28

# p, witness parameter, shift, F(s) mod p^2
square = [
    (11,4,2,20),(11,12,10,1),(11,4,35,20),(31,4,9,673),
    (79,15,7,3469),(79,2,14,2751),(79,6,23,1952),(859,5,25,289458),
]
for p,s,o,r in square:
    assert prime(p) and p%4==3 and s%p and hitmod(p)==0
    assert F(s,p)==r and (r+o)%p==0 and (r+o)%(p*p)
    bad.add(o)

# Unit-character exclusions for arbitrary rational kappa.
for o,p,H,rows,counts in [
    (9,31,0,[(4,673),(9,549),(42,704),(14,642)],[15,8,5,1,0]),
    (19,83,64,[(91,6206),(14,3467),(16,2222),(27,147),
               (28,1475),(32,2803),(35,3882),(37,3135)],
              [41,22,12,5,3,1,1,0,0]),
]:
    assert prime(p) and p%4==3 and hitmod(p)==H
    qr = {j*j%p for j in range(1,p)}
    good = {a for a in range(1,p) if (H*H-a)%p in qr|{0}}
    got = [len(good)]
    for s,r in rows:
        assert s%p and F(s,p)==r and (r+o)%p==0 and (r+o)%(p*p)
        good = {a for a in good if (s*s-a)%p not in qr}
        got.append(len(good))
    assert got==counts and not good
    bad.add(o)
    print("arbitrary kappa, shift",o,"survivors by row",got)
want = {0,4,5,16,17,18,26,29}
assert set(range(45))-bad==want

# Eight positive identities on the half-power conic.
def norm(a,b):
    return a*a+b*b

for z in range(5):  # polynomial differences have degree <= 4
    x,y = 20*z*z,10*z*z
    cs = [(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
          (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*c)-t(z) for c in cs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v = (10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4

def projected(y):
    return (-6*y*y+16*y+15)/25,(-8*y*y-12*y+20)/25

for y in range(5):
    assert norm(*projected(Q(y)))==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0

# Small independent coordinate control for the unramified rational hit.
y,w = 930249,416020
assert y*y-5*w*w==1 and y%25==24
H = Q(w,y+1)
a,x = 3*H/5,9*H/10
assert a and x+a*a/(4*x)==H and 1-a*a/(4*x*x)!=0 and a*a!=Q(1,5)
Y,W = (1+5*H*H)/(1-5*H*H),2*H/(1-5*H*H)
assert (Y,W)==(y,w)
z = Q(2*y*w,5)
A,B = projected(Q(-y))
xy = 2*(5*z*A-2*B),2*(5*z*B+2*A)
assert all(v.denominator==1 for v in xy) and norm(*xy)==t(z)+16
print("square-branch exclusions",len(bad),"surviving",sorted(want))
print("literal negatives 47, e73",4259*4017)
print("small control",H,a,x,tuple(map(int,xy)))
