from fractions import Fraction as Q
from math import gcd, isqrt

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

def power(d,base,m,q):
    def mul(a,b):
        y,w = a
        u,v = b
        return (y*u+d*w*v)%q,(y*v+w*u)%q
    a = (1,0)
    while m:
        if m&1:
            a = mul(a,base)
        base = mul(base,base)
        m //= 2
    return a

def param(d,s,q):
    j = pow(1-d*s*s,-1,q)
    return (1+d*s*s)*j%q,2*s*j%q

def t(z):
    return 500*z**4+180*z*z

def norm(a,b):
    return a*a+b*b

base6 = {0,5,17,18,26,29}
for z in range(5):  # polynomial differences have degree <= 4
    x,y = 20*z*z,10*z*z
    C = [(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
         (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert all(norm(*a)==t(z)+o for o,a in zip(sorted(base6),C))

# d, l, h, power already included, extra shifts, odd-order panel
cases = [
    (5,1,5,1,{4,16},[
        (3,0),(7,0),(11,0),(11,2),(11,4),(19,0),(19,4),(19,8),(23,0),
        (31,0),(31,6),(31,10),(59,5),(131,42),(139,13),(179,8),(179,36)]),
    (3,3,10,1,{9},[
        (7,0),(11,0),(11,1),(11,5),(11,12),(11,16),(19,0),(19,9),
        (23,0),(23,2),(23,5),(23,6),(31,0),(43,14),(43,21),(47,6),
        (47,65),(59,8),(59,12),(71,26),(103,48),(107,3),(139,20),
        (179,31),(179,82)]),
    (5,4,5,1,{16},[
        (3,0),(7,0),(11,0),(11,2),(11,4),(19,0),(19,4),(19,5),(19,6),
        (23,2),(31,3),(31,6),(31,10),(31,12),(43,0),(67,25),(83,16),
        (179,18),(179,79)]),
    (250,1,1,2,{1,13,16},[
        (3,0),(7,0),(11,0),(11,1),(19,0),(19,9),(23,1),(31,8),(31,9),
        (31,10),(31,11),(31,13),(31,15),(43,0),(59,23),(179,2),
        (179,40),(179,42)]),
]
for d,l,h,n0,extras,panel in cases:
    bad = set()
    for p,s in panel:
        assert prime(p) and p%4==3 and gcd(d*l*h,p)==1
        q = p*p
        P = param(d,s,q)
        chi = 1 if pow(d,(p-1)//2,p)==1 else -1
        k = p-chi
        k //= k&-k
        assert power(d,P,k,p)==(1,0)
        assert power(d,P,p*k,q)==(1,0)
        _,w = power(d,P,n0,q)
        T = t(l*w*pow(h,-1,q)%q)%q
        bad.update(o for o in range(45) if (T+o)%p==0 and (T+o)%q)
        for n in (2,4,8):
            y,w = power(d,P,pow(n,-1,p*k),q)
            S = w*pow(y+1,-1,q)%q
            assert power(d,param(d,S,q),n,q)==P
    assert set(range(45))-bad==base6|extras
    print((d,l,h,n0),"surviving shifts",sorted(base6|extras))

# Direct offset-4 obstruction at 16. The test point mod 3 has order four.
P = param(5,1,9)
assert power(5,P,2,3)==(2,0) and power(5,P,4,3)==(1,0)
assert (t(P[1]*pow(5,-1,9)%9)+16)%9==3

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

# Three original direct-conic positive identities.
for d,l,h,o,a,b in [
    (5,1,5,4,(4,8),(-4,2)),(3,3,10,9,(-3,-6),(-12,6)),
    (5,4,5,16,(4,8),(16,-8)),
]:
    u = (10,20)
    w = tuple(Q(x,5) for x in a)
    v = tuple(Q(x,5) for x in b)
    assert dot(u,v)==dot(w,v)==0
    assert dot(u,u)==500 and 2*dot(u,w)+Q(d*h*h,l*l)*dot(v,v)==180
    assert dot(w,w)+dot(v,v)==o and all((x+y)%5==0 for x,y in zip(a,b))

def projected(y):
    return (-6*y*y+16*y+15)/25,(-8*y*y-12*y+20)/25

# The numerator differences have degree <= 16 after clearing denominators.
for s in range(17):
    H = 1-250*s*s
    y,w = Q(1+250*s*s,H),Q(2*s,H)
    z = 2*y*w
    assert norm(20000*w**4+280*w*w,10000*w**4-360*w*w-1)==t(z)+1
    assert norm(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w)==t(z)+16
    A,B = projected(y)
    assert norm(A,B)==1+10*z*z
    assert norm(200*w*w+2,-100*w*w+3)==13+50*z*z
    assert (10*z*z+1)*(50*z*z+13)==t(z)+13
    H = 1-5*s*s
    y,w = Q(1+5*s*s,H),Q(2*s,H)
    z = 2*y*w/5
    A,B = projected(-y)
    assert norm(2*(5*z*A-2*B),2*(5*z*B+2*A))==t(z)+16

# Literal original offset-4 progression and its full negative certificate.
R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
primes = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
          163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = [24,27,28,30,31,38,39,43,44]
odd = [(2,73),(1,1),(1,8)]+[(1,x) for x in (32,34,36,37,40,41,42)]
odd += [(2,x) for x in range(-31,90,4) if x!=73]
assert len(odd)==len(set(odd))==len(primes)==40
assert {h for c,h in odd if c==1 and h not in (1,8)}|set(dyadic)=={
    24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44}
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)

beta = (9,4)
assert 9**2-5*4**2==1 and 0<R<M
for e in (R,M):
    assert power(5,beta,e,100)==(1,0)
assert R%4==2 and M%4==0
assert power(5,beta,R//2,25)==(24,0)
assert power(5,beta,M//2,25)==(1,0)
assert (-6+16+15)%25==(-8-12+20)%25==0
for (c,o),p in zip(odd,primes):
    assert prime(p) and p%4==3 and p!=5
    q = p*p
    assert power(5,beta,M,q)==(1,0)
    _,w = power(5,beta,R,q)
    v = (c*t(w*pow(5,-1,q)%q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

q = 4259**2
_,w = power(5,beta,2*R,q)
assert (2*t(w*pow(5,-1,q)%q)+73)%q==9657864

# Small integer coordinate control, separate from the large CRT class.
y,w = 930249,416020
assert y*y-5*w*w==1 and y%25==24
z = 2*y*w//5
assert 5*z==2*y*w
A,B = projected(Q(-y))
xy = 2*(5*z*A-2*B),2*(5*z*B+2*A)
assert xy==(-321502476919109490064400,-428668049182990707525756)
assert norm(*xy)==t(z)+16

print("literal offset-4 orbit: eight positives, 47 negatives, e73 = 17108403")
