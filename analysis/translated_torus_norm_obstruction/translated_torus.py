from math import isqrt
from fractions import Fraction as Q

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def mul(a,b,q):
    y,w = a
    u,v = b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def inv(a):
    return a[0],-a[1]

def power(a,n,q):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,q)
        a = mul(a,a,q)
        n //= 2
    return b

def param(s,q):
    a = pow(1-5*s*s,-1,q)
    return (1+5*s*s)*a%q,2*s*a%q

def t(z):
    return 500*z**4+180*z*z

def residue(P,q):
    return t(P[1]*pow(5,-1,q)%q)%q

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

# p, conic parameter, sign, target residue mod p^2
panel = [
    (3,0,-1,0),(7,2,1,8),(11,0,1,0),(11,1,-1,20),
    (11,4,1,34),(19,0,1,0),(19,1,-1,56),(19,8,1,168),
    (23,3,1,79),(31,0,1,0),(31,1,-1,146),(43,2,1,1319),
    (59,1,-1,524),(67,18,-1,2657),(131,17,-1,15843),
    (131,42,1,14242),(139,15,1,1084),(179,1,-1,4808),
]
bad = set()
for p,s,sign,T in panel:
    assert prime(p) and p%4==3
    q = p*p
    chi = 1 if pow(5,(p-1)//2,p)==1 else -1
    j = p-chi
    j //= j&-j
    P = mul((sign,0),param(s,q),q)
    assert residue(P,q)==T
    assert power(power(beta,M,p),j,p)==(1,0)
    B = mul(P,inv(power(beta,R,p)),p)
    assert power(B,j,p)==(1,0)
    bad.update(o for o in range(45) if (T+o)%p==0 and (T+o)%q)
    for m in (R,R+M):
        A = power(beta,m,q)
        B = mul(P,inv(A),q)
        assert power(B,p*j,q)==(1,0)
        for n in (2,4,8):  # sample the general inverse-power construction
            y,w = power(B,pow(n,-1,p*j),q)
            s1 = w*pow(y+1,-1,q)%q
            assert mul(A,power(param(s1,q),n,q),q)==P
assert set(range(45))-bad=={0,4,5,16,17,18,26,29}
assert len(bad)==37

# Direct +16 fails. The beta-translated quadratic fails at Q=1.
assert (residue(param(1,9),9)+16)%9==3
assert (residue(beta,9)+16)%9==3

# A quartic translate outside +/- fourth powers.
A7 = power(beta,R,7)
assert pow(5,3,7)==6 and power(A7,2,7)==(6,0)
assert power(beta,4,7)==(6,0) and power(beta,8,7)==(1,0)
assert R%4==2 and M%4==0
assert inv(A7) not in ((1,0),(6,0))
assert 524+7==59*9

def norm(a,b):
    return a*a+b*b

# Polynomial differences here have degree at most four.
for z in range(5):
    x,y = 20*z*z,10*z*z
    C = [(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
         (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*v)-t(z) for v in C]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v = (10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot(u,v)==dot(w,v)==0 and dot(u,u)==500
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4
for y1 in range(5):
    A = Q(-6*y1*y1+16*y1+15,25)
    B = Q(-8*y1*y1-12*y1+20,25)
    assert norm(A,B)==Q((2*y1*y1-1)**2+24,25)
assert Q(1)-Q(24,16)==Q(-1,2)
assert (-6+16+15)%25==(-8-12+20)%25==0

# Literal CRT. 38 odd-prime gates, 9 dyadic gates, two extra controls.
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = [24,27,28,30,31,38,39,43,44]
odd = [(2,73),(1,1),(1,8)]+[(1,x) for x in (32,34,36,37,40,41,42)]
odd += [(2,x) for x in range(-31,90,4) if x!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert {h for c,h in odd if c==1 and h not in (1,8)}|set(dyadic)=={
    24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44}
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)
assert 9**2-5*4**2==1 and 0<R<M
assert power(beta,R,100)==power(beta,M,100)==(1,0)
assert power(beta,R//2,25)==(24,0)
assert power(beta,M//2,25)==(1,0)
for (c,o),p in zip(odd,ps):
    assert prime(p) and p%4==3
    q = p*p
    assert power(beta,M,q)==(1,0)
    v = (c*residue(power(beta,R,q),q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017
print("translated exclusions:",len(bad))
print("quartic translate mod 7:",A7)
print("literal positives: [0, 4, 5, 16, 17, 18, 26, 29]")
print("47 negatives, e=73:",4259*4017)
