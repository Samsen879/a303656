from math import gcd, lcm, prod, isqrt

C = (20748,45220,13260,184756,15708,20020,12540)
F = (
    (73,4190,2), (1181,1156861,3), (29,448,8),
    (5501,11643773,2), (53,1482,2),
    (956353,152548240341,2), (5301533,20074867434039,2),
)
I = ((7,2,2),(11,2,2),(19,2,2),(23,2,3),(31,2,2))
M,N,L = 46189,11305,34884
assert C[3]==4*M and C[1]==4*N and L==M-N
J = (69768,34884,23256,17442,7752,2052,54,34,2,4)

d = 3273390612878528279907093506542976076703287160118224611681433253535652094606693325416251114460034075181547546813808036245595019174359272881809575489717
q = 2455042962170014834683017778261921117520769449277659353243775471593990592529655755555787215820663494048375923786326070841303414725020995079656818793027
r = 357983305358545731498115444802392127503729393862863620749263147745179034073088475548975928161705351509886414391983212234826867261807773809432080970247857
e = 320
E = lcm(*(4*p*j for (p,_,_),j in zip(F,(3,5,7,11,13,17,19))),
        *(p-1 for p,_,_ in I))

def odd(n):
    return n//(n & -n)

def smallprime(p):
    return p>1 and all(p%j for j in range(2,isqrt(p)+1))

assert all(smallprime(p) for p,_,_ in F+I) and smallprime(101)
B = 101**40
for p in (d,q,r):
    assert B*B>p and (p-1)%B==0 and p>4*L
    assert pow(2,p-1,p)==1
    assert gcd(pow(2,(p-1)//101,p)-1,p)==1
    assert gcd(odd(p-1),E)==1
assert 3*d<4*q and 5*q<4*d and 3*3**e<4*r and 5*r<4*3**e

T = lcm(*(odd(p-1) for p in (d,q,r)))
s = T*pow(T,-1,E)
assert s>100*M and s%4==1 and s%E==1 and 4717*s>e
assert pow(3,s,q)==1 and pow(3,2*s,d)==d-1
assert pow(3,8*s,r)==r-1

def primes(n):
    out = []
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
    return out+([n] if n>1 else [])

def phi(n):
    ps = primes(n)
    return (n//prod(ps))*prod(p-1 for p in ps)

def cyclo3(n):
    terms = [(1,1)]
    for p in primes(n):
        terms += [(p*x,-sign) for x,sign in terms]
    u = prod(3**(n//x)-1 for x,sign in terms if sign==1)
    v = prod(3**(n//x)-1 for x,sign in terms if sign==-1)
    assert u%v==0
    return u//v

assert len(set(J))==len(J) and {2,4}<=set(J) and 1 not in J
assert all((2*L)%j==0 for j in J)
assert sum(map(phi,J))==M and M-phi(4*L)==4717
assert (2*L)%16==8 and 4*L!=16

# Evaluate the multiplier-free factors at s=1. Their complements
# are cyclotomic products divided by 2, so reduction transports
# to the scaled target even at marked primes dividing a factor.
b,c = 3**M,3**(2*N)
A,B = (b*b-c)//2,(b*b+c)//2
u0 = prod(cyclo3(j) for j in J)
v0 = 3**4717*cyclo3(4*L)
assert A%u0==B%v0==0 and u0%16==8 and u0%3
U0,V0 = A//u0,B//v0

for p,t,w in F+I:
    marked = (p,t,w) in F
    mod = p*p if marked else p
    assert pow(3,E,mod)==1 and pow(3,s,mod)==3
    assert q*pow(d,-1,mod)%mod==t
    assert r*pow(3,-e,mod)%mod==w
    x = (U0*pow(t,-1,mod)-u0*t)*pow(2,-1,mod)%mod
    y = (V0*pow(w,-1,mod)-v0*w)*pow(2,-1,mod)%mod
    U = (b*b+2*(x*x+y*y))%mod
    if marked:
        assert U==1
        i = next(i for i,(p0,_,_) in enumerate(F,1) if p==p0)
        for j,cj in enumerate(C,1):
            z = (U*U-pow(3,cj,mod))%mod
            assert z and (z%p==0)==bool((i&j).bit_count()%2)
    else:
        assert all((U*U-pow(3,cj,p))%p for cj in C)
    if p==53:
        assert (U-c)*pow(2,-1,p)%p==8 and pow(8,26,53)==52
assert (s.bit_length(),s%2**32)==(1072,2758276697)
print("PASS: scaled true double norm, all 49 Fano reads")

# Literal exponents. This separate target retains only the
# asserted p=53 Fano row.
w = 3**4157*prod(odd(cyclo3(j)) for j in (48,304,432,816,139536))
assert B%w==0 and (B//w-w)%2==0 and (U0-u0)%2==0
x,y = (U0-u0)//2,(B//w-w)//2
U = b*b+2*(x*x+y*y)
H,n = 25+b**4,25+U*U
assert H<n<2*H and U%53**2==1 and U%3==2 and U%16==11
for j,cj in enumerate(C,1):
    z = (U*U-pow(3,cj,53**2))%(53**2)
    assert z and (z%53==0)==(j in (1,3,4,6))
for x1,y1,x2,y2,j in ((x,y,x+u0,y+w,4),(x+u0,y,x,y+w,2)):
    X,Y = 2*(x1*x2-y1*y2),2*(x1*y2+y1*x2)
    assert X*X+Y*Y==n-(25+3**C[j-1])
assert ((U-c)//2)%53==8 and U%2**32==660373851
print("PASS: literal true double norm, full p=53 row")
