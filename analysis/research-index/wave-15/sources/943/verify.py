from fractions import Fraction as F
from math import comb

def inv5(a,n):
    b = pow(a,-1,5)
    g = 5**n
    return b*sum(pow(1-a*b,i,g) for i in range(n))%g

def root(A,B,u,n,m):
    assert u%625==0 and u%3125!=0
    assert A%5**m==0 and A%5**(m+1)!=0
    g = 5**n
    v = inv5(B,n)
    x = A*u*v*v%g
    J = (n-4+m+3)//(m+4)
    z = u*v*sum((-1)**i*(comb(2*i,i)//(i+1))*pow(x,i,g)
                for i in range(J))%g
    assert (B*z+A*z*z-u)%g==0
    return z,J

def target(T,A,s,r,n,m):
    return (2*r*(T-A)*s*inv5(A//5**m,m)%5**m)*5**(n-m)

def lift(A,B,u,n):
    z,g = 0,1
    for _ in range(n):
        roots = [z+j*g for j in range(5)
                 if (B*(z+j*g)+A*(z+j*g)**2-u)%(5*g)==0]
        assert len(roots)==1
        z, = roots
        g *= 5
    return z

# Native coefficients at a reduced modulus. This is a lift test.
C,U,W = 20186395111860173428050,696150,156026934144900
P = 103*127*131*151
G = 72*P*P
K = C-U*((P+1)//2)
n = 13
M = G*5**n
h = [(pow(3,a,M)+pow(5,b,M))%M
     for a,b in ((C,C),(K+U,U),(K,U+W))]
d,T = (h[0]-h[1])%M//G,(h[1]-h[2])%M//G
s,A = 82,1+82**2
u = target(T,A,s,104,n,2)-d
z,J = root(A,T-A,u,n,2)
assert J==2 and z==lift(A,T-A,u,n)==430023750

# Actual smaller ordinary-height comparison at G=2.
H,h1,h2 = 3**12+5**16,3**12+5**4,3**9+25
d,T = (H-h1)//2,(h1-h2)//2
n,g = 8,5**8
p = 12*g
for s in (-32,32):
    A = 1+s*s
    u = target(T,A,s,12,n,2)-d
    z,_ = root(A,T-A,u,n,2)
    assert z==lift(A,T-A,u,n)
    k = z if 2*z<g else z-g
    f = d+T*k+A*k*(k-1)
    w = p*(T-A)+2*p*A*k-s*(f+p*p)
    v = f-p*p
    Q = w*w+v*v
    passed = abs(k)<=180000 and 0<Q<=2*p*p*H
    assert passed==(s<0)

    if passed:
        E,rem = divmod(f,24*5**6)
        assert rem==0 and E%5 and (A//25*E-(T-A)*s)%25==0
        N,rem = divmod(Q,4*p*p)
        assert rem==0 and H+2*N==302288487620
        assert tuple(N%m for m in (64,27,103,127,131,151))==(
            9,5,36,105,1,46)
        V = F(v,2*p)
        Y = p+V-k*s
        X = (T-A)//2-s*Y
        for h,(x,y) in zip((H,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
            a,b = (-7*x+24*y)/25,(-24*x-7*y)/25
            assert a.denominator==b.denominator==1
            assert 2*(a*a+b*b)==H+2*N-h
    print(s,k,passed)
