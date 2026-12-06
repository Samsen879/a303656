from math import gcd, isqrt, lcm
from collections import Counter
from fractions import Fraction as Q

w = 145136801226917022041956472894336429954
gamma, beta = (7969,504), (39480499,2496966)
N0 = 35_100_037
p_big = 9_438_893_953

def mul(x,y,m,D=250):
    a,b = x
    c,d = y
    return (a*c+D*b*d)%m, (a*d+b*c)%m

def power(x,n,m,D=250):
    y = (1,0)
    while n:
        if n&1:
            y = mul(y,x,m,D)
        x = mul(x,x,m,D)
        n //= 2
    return y

def orbit(n,m):
    return mul(power(gamma,100,m),power(beta,n,m),m)

def F(a,b):
    d = a*a-250*b*b
    u = a*b+w*d
    return 11*u*u+(200*b*b+36*d)*u-16*d*d

def value(n,m):
    return F(*orbit(n,m))%m

def jac(a,q):
    a %= q
    sign = 1
    while a:
        while a%2==0:
            a //= 2
            if q%8 in (3,5):
                sign = -sign
        a,q = q,a
        if a%4==q%4==3:
            sign = -sign
        a %= q
    return sign if q==1 else 0

assert all(p_big%d for d in range(2,isqrt(p_big)+1))
L = lcm(600000*41**2,43-jac(250,43),p_big-jac(250,p_big))
assert L == 4_760_034_221_002_200_000
for m in (128,3,3125,7,13,59,103,41**3,43,p_big):
    assert power(beta,L,m)==(1,0)
assert power(beta,L,19)[1] == 0
# At 31 the norm of gamma is zero and its reduction is on a fixed directed line.
assert power(beta,L,31)==(1,0)
assert orbit(N0,4)[1]==2
assert value(N0,128)==16
assert value(N0,3125)==3100
assert value(N0,41**3)==41**2*31 and jac(31,41)==1
assert all(jac(value(N0,p),p)==1 for p in (3,7,13,19,31,43,59,103,p_big))

C1 = (11*w*w+36*w-16)//4
C2 = F(5,1)
assert (11*w*w+36*w-16)==4*C1
assert (C1%4,C2%4,gcd(C1,C2),gcd(C1,5)) == (1,3,1,1)
assert F(0,1) != 0
mod = C1*C2
assert mod.bit_length()<=529
assert power((3,1),10,10*mod,10)==(beta[0],5*beta[1])
assert gamma[0]**2-250*gamma[1]**2 == 31**2
assert beta[0]**2-250*beta[1]**2 == 1


A,B = C1,C2

def primitive_word(t):
    n = N0+L*t
    x,y = mul(power((gamma[0],5*gamma[1]),10,mod,10),
              power((3,1),n,mod,10),mod,10)
    S4 = x**4+100*x*x*y*y+500*y**4
    T4 = x**4+20*x*x*y*y+20*y**4
    a,b5 = power((x,y),10,mod,10)
    return tuple(jac(z,A) for z in (x,S4,y,T4))+(jac(a-b5,B),)
K = F(0,1)//(16*5**5*41)

def index(t):
    return N0+L*t

def half_coords(t,m):
    return mul(power((gamma[0],5*gamma[1]),10,m,10),
               power((3,1),index(t),m,10),m,10)

def decic(t,m):
    x,y = half_coords(t,m)
    P,Q0 = x*x+10*y*y,2*x*y
    return P**4+100*P*P*Q0*Q0+500*Q0**4



def scalar(z):
    return 16*z**4-20*z*z+5

def torus(t,m):
    x,y=half_coords(t,m)
    inv=pow(31,-20,m)
    return (x*x+10*y*y)*inv%m, 2*x*y*inv%m

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

p, o, k = 15552907, 2592151, 333444
c,p_rem=divmod(K,3*p)
assert p_rem==0 and gcd(c,3*p)==1
assert prime(p) and prime(19) and prime(136429) and o==19*136429
assert jac(10,p)==1 and p-1==6*o
assert power((3,1),2*L,3,10)==torus(0,3)==(1,0)
H,W=power((3,1),2*L,p,10),torus(0,p)
assert power(H,o,p,10)==(1,0)
assert all(power(H,o//q,p,10)!=(1,0) for q in (19,136429))
R=power(W,o,p,10)
assert R!=(1,0) and power(R,3,p,10)==(1,0)
V=power(W,6,p,10)
assert power(H,k,p,10)==(V[0],-V[1]%p)
assert 6*55574==k and gcd(6,o)==gcd(5,o)==1
for q, d, factors in ((19,18,(2,3)),(136429,34107,(3,11369))):
    assert pow(-5,d,q)==1
    assert all(prime(f) and d%f==0 and pow(-5,d//f,q)!=1 for f in factors)
assert lcm(18,34107)==204642
assert 1+18+4*34107+12*204642==o

# Stream the known prime clock. The factor c has no role here.
C=Counter()
groups={d:[[0]*d for _ in range(4)] for d in (19,136429)}
chi,psi=bytearray(o),bytearray(o)
V,ab,step=W,orbit(N0,p),power(beta,L,p)
def leg(x):
    return pow(x%p,(p-1)//2,p)
for i in range(o):
    z=V[0]
    a,b,g=leg(z),leg(scalar(z)),leg(F(*ab))
    assert a and b and g
    chi[i]=(a==p-1)
    psi[i]=(b==p-1)
    key=2*chi[i]+psi[i]
    C[key,g==1]+=1
    if g==1:
        for d,rows in groups.items():
            rows[key][i%d]+=1
    V,ab=mul(V,H,p,10),mul(ab,step,p)
assert all(chi[(k-5*i)%o]==chi[i]^psi[i] for i in range(o))
assert [(C[m,False]+C[m,True],C[m,True]) for m in range(4)] == [
    (649021,324636),(647630,324173),(647870,323892),(647630,324100)]
assert [max(row) for row in groups[19]]==[17296,17336,17226,17256]
assert [max(row) for row in groups[136429]]==[11,11,10,10]
ratios={}
for d,rows in groups.items():
    den=[sum(row[i] for row in rows) for i in range(d)]
    ratios[d]=max(Q(x,n) for row in rows for x,n in zip(row,den) if n)
assert ratios=={19:Q(17226,67981),136429:Q(1)}

# Actual all-pass control for the previous Jacobi and direct prime tests.
t=4491
n=index(t)
z=torus(t,K)[0]
assert n==21377313686520915300037
assert z==4545265365107823447619969263317579251923323154420460951492381348883405184808
assert [(jac(z,q),jac(scalar(z),q)) for q in (3,p,c,K)]==[(1,1),(1,1),(-1,-1),(-1,-1)]
assert primitive_word(t)==(1,)*5
assert value(n,41**3)==31*41**2 and jac(31,41)==1
primes=(79,677,5303,6301,p)
assert all(prime(q) for q in primes)
assert [value(n,q) for q in primes]==[52,640,4104,2151,12522779]
assert all(jac(value(n,q),q)==1 for q in primes)

# Two actual obstructions independent of the archived pass conditions.
q=3803
positive=F(-5,1)//25
assert F(-5,1)==25*positive and prime(q) and positive%q==0
a,b=orbit(n,positive)
assert jac(a+5*b,positive)==1
assert value(n,q)==2419 and jac(2419,q)==-1
step=power(beta,L,q)
assert prime(1901) and power(step,1901,q)[1]==0 and step[1]!=0
positive=F(1,1)
a,b=orbit(n,4*positive)
d=a-b
assert (d%4,positive%4,gcd(d,positive),jac(d,positive))==(1,3,1,-1)
print('F-positive conditional maxima:',ratios)
print('PASS exact Chebyshev clock, five old gates, t=4491, and original quartic vetoes')
