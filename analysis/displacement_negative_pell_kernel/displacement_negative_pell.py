from math import isqrt
from fractions import Fraction as Q

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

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

def tm(q):
    z = power(R,q)[1]*pow(5,-1,q)%q
    return t(z)%q

ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = {24,27,28,30,31,38,39,43,44}
odd = [(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
assert power(R,100)==power(M,100)==(1,0)
assert power(R,3)[1]==0 and power(M,3)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dyadic)
for (c,o),p in zip(odd,ps):
    q = p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v = (c*tm(q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

# Complementary kernel constraints.
for p,r in [(5,2),(17,14),(29,18),(41,17),(197,50)]:
    v = 17%p if p==5 else (tm(p)+17)%p
    assert prime(p) and power(M,p)==(1,0)
    assert v==r and pow(r,(p-1)//2,p)==p-1

# d=178, e=1. Unit squares at these odd primes lift to every depth.
D = 178
panel = [(5,2,2),(13,12,0),(89,64,0),(197,50,2),(2129,1967,0),
         (4259,2110,2),(1907,930,1),(1439,714,2),(907,452,1),
         (887,470,7),(787,368,2),(719,621,4),(463,262,3)]
for p,r,x in panel:
    assert prime(p) and power(M,p)==(1,0)
    assert (17 if p==5 else tm(p)+17)%p==r
    q = D*x*x%p
    C = (r-4*q)%p
    j2 = (q*C-4)%p
    assert pow(C,(p-1)//2,p)==pow(j2,(p-1)//2,p)==1
    if p%4==3:
        assert q

# At 2 use q=4D. C and (J/2)^2=D*C-1 are 1 mod 8.
assert (4*D)%32==8 and (17-16*D)%8==1
assert (D*(17-16*D)-1)%8==1
# At 3 use q=1. The three square tests reduce to units 1 mod 3.
assert D%3==1 and 13%3==1
assert power(R,3)[1]==0 and tm(81)==0

# Global reduction certificate for D=178.
U,V = 1601,120
assert D==2*89 and prime(89)
assert U*U-D*V*V==1
assert 2*U+27*V<2*57**2 and 26*3>58 and 4*D<27**2 and 13**2<D
assert all(isqrt(D*y*y-1)**2!=D*y*y-1 for y in (1,2))

def positive(a,b,D):
    if a>=0 and b>=0:
        return a!=0 or b!=0
    if a<=0 and b<=0:
        return False
    return a*a>D*b*b if a>0 else D*b*b>a*a

def kernel_hits(T,D,U,V):
    # U+V sqrt(D) is the positive unit used for reduction.
    assert T>0 and D>1 and U>1 and V>0 and U*U-D*V*V==1
    a = isqrt(D)
    assert a*a<D
    high = (U+V*(a+1)+1)//a + 1
    out = set()
    for h in range(1,high+1):
        n = D*h*h-4
        if n<0:
            continue
        j = isqrt(n)
        if j*j!=n or not positive(2*U-j,2*V-h,D):
            continue
        # The seed lies in [2, 2*(U+V*sqrt(D))).
        while 16*D*h*h<=T*T:
            d = T*T-16*D*h*h
            r = isqrt(d)
            if r*r==d:
                for s in {T+r,T-r}:
                    if s>0 and s%8==0:
                        q = s//8
                        C = T-4*q
                        assert C>0 and q*C==j*j+4
                        out.add((q,C,j,h))
            j,h = U*j+D*V*h,V*j+U*h
    return out

assert kernel_hits(81,65,129,16)=={(4,65,16,2)}
assert kernel_hits(81,178,U,V)==set()
assert 3**2+8**2==64+9 and 5**2+8**2==64+25
print("D=178: 15 specified local places pass, no global norm -1 unit")
print("D=65 positive control:", sorted(kernel_hits(81,65,129,16)))

# Existing eight identities. Differences have degree at most four.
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
print("eight positives, 47 negatives, e73 =",4259*4017)
