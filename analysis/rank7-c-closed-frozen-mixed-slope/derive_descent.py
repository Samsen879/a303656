from math import gcd, isqrt, lcm
from itertools import count

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
T = 39929*C
root = isqrt(T)
assert root*root < T
O = [(1,0)]
for p,r in zip(
    (3,37,41,1627,67362697,114399845016951322909879911366867541743002035181),
    (1,22,14,554,57403127,62116241460059386400502626236697586857177715760)
):
    assert (r*r-T) % p == 0
    O += [(a*p,b+a*((c-b)*pow(a,-1,p)%p))
          for a,b in O for c in (r,-r)]

def anchor(j,i):
    D,R = O[j]
    a,b,x0,x1,y0,y1 = -R,D,0,1,1,0
    for _ in range(i+1):
        q = (root+a)//b
        x0,x1,y0,y1 = x1,q*x1+x0,y1,q*y1+y0
        a = q*b-a
        b,e = divmod(T-a*a,b)
        assert e == 0 and b > 0
    x,y = D*x1+R*y1,y1
    g = gcd(x,y)
    x,y = x//g,y//g
    return x,y,x*x-T*y*y

rows = (anchor(644,20267), anchor(695,564))
m,n = rows[0][2],-rows[1][2]
assert m > 0 and n > 0 and isqrt(m*n)**2 != m*n
r0,r1 = (-a*pow(b,-1,abs(c))%abs(c) for a,b,c in rows)
g = gcd(3*m,2*n)
w = g//gcd(g,6*(r0+r1))
assert w == 41428058655
c0,c1 = 2*w*r0,3*w*r1
delta = 3*c0+2*c1
v0 = m*((delta//g)*pow(3*m//g,-1,2*n//g)%(2*n//g))
v1,e = divmod(delta-3*v0,2)
assert delta%g == e == v1%n == 0
h = lcm(m//gcd(m,2),n//gcd(n,3))

def norm_poly(base,step,width,den):
    coeff = (step**2,2*step*base,base**2-T*width**2)
    assert all(v%den == 0 for v in coeff)
    result = tuple(v//den for v in coeff)
    assert gcd(*result) == 1
    return result

P0 = norm_poly(v0-c0-m,2*h,2*w,12*w*m)
P1 = norm_poly(v1-c1-n,-3*h,3*w,3*w*n)

def strip(n,a):
    return n//gcd(n,pow(a,n.bit_length(),n))

def supports(f,g):
    a,b,c = f
    A,B,C = g
    cross = b*C-B*c
    res = abs((a*C-A*c)**2-(a*B-A*b)*cross)
    assert res
    lead = gcd(a,A)
    return res,strip(res,lead),strip(gcd(lead,cross),gcd(b,B))

res,Kf,Kl = supports(P0,P1)
K = Kf*Kl
d,D = m//2+n//3,4*T*w*w
U0 = v0-c0-m//2+n//3
assert m%2 == n%3 == 0 and Kl == 3
assert 2*(min(U0%(2*h),-U0%(2*h))-d) > D+1
A = strip(gcd(K,d),3*5*79)
B = strip(gcd(K,d*d-D),3*5*79)
assert K == 3*5*79*A*A*B
assert gcd(A,B) == gcd(A*B,3*5*79) == 1
assert gcd(K,C) == gcd(A*B,2*T*w) == 1
assert all(pow(2,q-1,q) != 1 for q in (A,B))  # compositeness

def jacobi(a,n):
    assert n > 0 and n%2
    a,j = a%n,1
    while a:
        while not a%2:
            a //= 2
            if n%8 in (3,5):
                j = -j
        a,n = n,a
        if a%4 == n%4 == 3:
            j = -j
        a %= n
    return j if n == 1 else 0

N = gcd(*P1[:2])
assert N%32 == 16 and P1[2]%8 == 3
N //= 16
assert all(a%61 == 0 for a in P0[:2]) and P0[2]%61 == 23
assert gcd(K,61*N) == 1
assert (jacobi(P0[2],61),jacobi(P1[2],N)) == (-1,1)
assert [tuple(jacobi(a,n) for n in (61,N)) for a in (3,5,79,A,B)] == [
    (1,1),(1,1),(-1,-1),(1,1),(1,1)]
assert (jacobi(T,A),jacobi(T,B)) == (-1,1)

bound = 3*5*79*A*B
assert tuple(k.bit_length() for k in (res,K,A,B,bound,N)) == (
    3889,1949,402,1135,1547,396)
primes, primorial = [], 1
for p in count(2):
    if all(p%q for q in primes if q*q <= p):
        primes.append(p)
        primorial *= p
        if primorial > bound:
            break
assert len(primes) == 185

# Infinity-only collision and a genuine linear-reduction collision.
assert supports((2,0,1),(2,1,1))[1:] == (1,1)
assert supports((2,1,3),(2,3,19))[2]%2 == 0
assert (2+1+3)*(2+3+19) == 12**2
print("PASS: literal support, character requirements, and 2^180 bound")
