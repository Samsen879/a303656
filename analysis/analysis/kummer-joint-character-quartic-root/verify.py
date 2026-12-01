from math import gcd, isqrt
from hashlib import sha256

def jac(a,n):
    a %= n
    s = 1
    while a:
        while not a % 2:
            a //= 2
            if n % 8 in (3,5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a,n = n%a,a
    return s if n == 1 else 0

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

t = 5**10
C,r = divmod(t**27-t**20+3**540-3**113+7986363,441*39929)
assert not r and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
h = 27*t**7-20
A = 13*17*39929*h
J0 = 501228532251972**2+1005558538971546**2
assert J0*(27*t**26-20*t**19)==A*(2*21**8*5**96)**2
assert C%384==65 and gcd(C,A*(A+1))==1

def sig(n):
    return tuple(jac(a,n) for a in (-1,13,17,39929,h))

assert sig(C)==(1,1,1,-1,1) and jac(A,C)==-1

def gaussian_gcd(N,x):
    a,b = N,0
    c,d = x,1
    while c or d:
        D = c*c+d*d
        e = (2*(a*c+b*d)+D)//(2*D)
        f = (2*(b*c-a*d)+D)//(2*D)
        a,b,c,d = c,d,a-e*c+f*d,b-e*d-f*c
    return a,b

def split(N,x):
    assert gcd(N,A*(A+1))==1
    G,H = gcd(N,x*x+1),gcd(N,x*x-A)
    assert G*H==N and gcd(G,H)==1
    a,b = gaussian_gcd(G,x)
    assert a*a+b*b==G
    return G,H,(a,b)

for p in (7,11,23,151,359,42689,526913,17681):
    assert prime(p)
for N in (42689,151*359,526913,7**2*17681):
    assert N%384==C%384 and sig(N)==sig(C)
    assert gcd(N,A*(A+1))==1

assert 185**2+92**2==42689
assert 673**2+272**2==526913
assert 812**2+455**2==7**2*17681
for p,w in ((151,49),(7,2)):
    assert p%4==3 and jac(A,p)==-1 and (w*w+A)%p==0
assert jac(A,359)==1 and 359%4==3
assert (19**2+A)%49==0

assert split(42689,462)[:2]==(42689,1)
assert split(526913,187904)[:2]==(526913,1)
assert split(11*23*42689,6062300)==(42689,253,(185,-92))

u = pow(A,(C-1)//2,C)
assert gcd(C,u-1)==gcd(C,u+1)==1
print("Matched controls and mixed-root extraction verified.")
