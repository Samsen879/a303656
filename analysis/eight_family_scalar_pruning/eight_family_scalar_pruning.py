from math import isqrt, prod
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

def power(n,q):
    a,b = (1,0),beta
    while n:
        if n&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        n //= 2
    return a

def t(z):
    return 500*z**4+180*z*z

def tm(k,q):
    z = power(R+M*k,q)[1]*pow(5,-1,q)%q
    return t(z)%q

# Literal CRT. 38 odd-prime gates, nine dyadic gates, two extra controls.
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = {24,27,28,30,31,38,39,43,44}
odd = [(2,73),(1,1),(1,8)]+[(1,x) for x in (32,34,36,37,40,41,42)]
odd += [(2,x) for x in range(-31,90,4) if x!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert 0<R<M and R%4==2 and M%4==0 and 9**2-5*4**2==1
assert power(R,100)==power(M,100)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dyadic)
oldbad = dyadic|{o for c,o in odd if c==1}
for (c,o),p in zip(odd,ps):
    q = p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v = (c*tm(0,q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

for p,L in [(3,[3,6,12,15,21,33]),(7,[13,20]),(11,[11,22])]:
    q = p*p
    assert power(M,q)==(1,0)
    for o in L:
        v = (tm(0,q)+o)%q
        assert v and v%p==0
        oldbad.add(o)

want = {0,4,5,16,17,18,26,29}
nine = set(range(45))-oldbad-want
assert len(oldbad)==28 and nine=={2,7,9,10,14,19,23,25,35}
sq = {s*s%64 for s in range(64)}
left = nine & {(x+y)%64 for x in sq for y in sq}
assert left=={2,9,10,25}
print("whole-progression dyadic vetoes:",sorted(nine-left))

# p^2 seed, first-order slope, and exact valuation-two control.
for o,p,L,V,a,c,k0,u in [
    (2,823,824,74070,196,174,557,241),
    (10,2131,2130,2746859,2126,196,1707,1190),
]:
    assert prime(p) and p%4==3
    chi = 1 if pow(5,(p-1)//2,p)==1 else -1
    assert L==p-chi and M%L==0 and power(L,p)==(1,0)
    q = p*p
    y,w = power(R,q)
    z = w*pow(5,-1,q)%q
    assert power(M,q)==(1,V) and V%p==0 and V
    assert (tm(0,q)+o)%q==a*p
    assert (2000*z**3+360*z)*y*(V//p)*pow(5,-1,p)%p==c
    assert c and (-a*pow(c,-1,p))%p==k0
    assert (tm(k0,p*q)+o)%(p*q)==u*q and 0<u<p
    print("shift, prime, seed, slope, exceptional k:",o,p,a,c,k0)
assert (823+1)*(2131+1)==1756768

# Data for the single-prime barrier.
mf = [3,7,11,13,17,19,23,29,31,37,41,43,53,59,67,71,73,83,89,103,
      163,167,179,197,227,239,283,359,419,431,439,463,479,499,659,719,
      787,887,907,1319,1439,1907,2129,4259]
assert len(mf)==len(set(mf)) and all(prime(p) for p in mf)
assert 2**4*5**2*prod(mf)==M
for o in sorted(left):
    coll = [p for p in mf if p%4==3 and (tm(0,p)+o)%p==0]
    assert coll==([3] if o==9 else [])
    n = abs(o*(125*o-176)*(5*o-81))
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            for p in (d,n//d):
                if p%4==3 and M%p and prime(p):
                    assert (tm(0,p)+o)%p
assert power(R,3)[1]==0 and power(M,3)==(1,0)
assert (tm(0,81)+9)%81==9

# The eight existing positive identities.
def norm(x,y):
    return x*x+y*y

for z in range(5):
    x,y = 20*z*z,10*z*z
    pairs = [(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
             (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v = (10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4
for y in range(5):
    a,b = Q(-6*y*y+16*y+15,25),Q(-8*y*y-12*y+20,25)
    assert norm(a,b)==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0
print("eight positives, 47 original negatives, e73 =",4259*4017)
