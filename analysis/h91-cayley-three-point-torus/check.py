from math import gcd, isqrt, prod
from hashlib import sha256

w = 145136801226917022041956472894336429954
c = [812631197371, -3224504217296, 1221894193504, 3974918284800,
     1342345691025, 6000380000, 1590050000, 19580000000, 3025000000]
R, rem = divmod(64000000 * sum(v*w**i for i,v in enumerate(c)),
                2**12 * 3**2 * 5**6 * 43 * 9438893953)
assert rem == 0 and R.bit_length() == 1004
r = 32064537358829753702005019700132167776583342482907942682802945532467830259910396415190303656162869987898749330554941015061061980422979703226821033694126863460018472300877065062059243591677738177222508557427309753680283891899602618508774084288492679169911413871347183106221955362842816997479851373961723
f = [687500*w*w+2200000*w-1000000, -5500*w-8800,
     8011-17800*w-5500*w*w, 22*w+36, 11*w*w+36*w-16]
F = lambda a,b: sum(v*a**i*b**(4-i) for i,v in enumerate(f))
assert F(r,1)%R == sum(i*f[i]*r**(i-1) for i in range(1,5))%R == 0
assert gcd(R, (F(r,1)//R)*(r*r-250) *
           sum(i*(i-1)//2*f[i]*r**(i-2) for i in range(2,5))) == 1
A, B, C = f[4], (f[3]+2*r*f[4])%R, (f[2]+2*r*f[3]+3*r*r*f[4])%R
assert [r*r*C%R, (r*r*B-2*r*C)%R] == [v%R for v in f[:2]]
P, Q, S = ((250*A+C)%R,B), (2*(250*A-C)%R,0), ((250*A+C)%R,-B%R)
g, b = (7969,504), (39480499,2496966)

def mul(x,y,m=R,d=250):
    a,b = x
    c,e = y
    return (a*c+d*b*e)%m, (a*e+b*c)%m

def power(x,n,m=R,d=250):
    ans = (1,0)
    while n:
        if n&1:
            ans = mul(ans,x,m,d)
        x = mul(x,x,m,d)
        n //= 2
    return ans

def sub(x,y):
    return tuple((a-b)%R for a,b in zip(x,y))

def norm(x):
    return (x[0]**2-250*x[1]**2)%R

def jac(a,n=R):
    a %= n
    j = 1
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

assert gcd(R, 2*250*31*A*norm(P)*(B*B-4*A*C)) == 1
H = power(b,100000)
assert norm(H) == 1
for k in (1,2,3,6,9):
    h = power(H,k)
    U,V = mul(P,mul(h,h)), mul(Q,h)
    x = sub(mul(P,S),mul(S,U))
    y = sub(mul(P,V),mul(Q,U))
    z = sub(mul(Q,S),mul(S,V))
    assert gcd(R,norm(sub(mul(x,x),mul(y,z)))) == 1

a0,b0 = mul(power(g,7),power(b,44))
v0 = 4*(A*a0*a0+B*a0*b0+C*b0*b0)*pow(31,-14,R)%R
assert gcd(R,a0-r*b0) == jac(v0) == 1
assert (4*F(a0,b0)-(a0-r*b0)**2*31**14*v0)%R == 0
assert sha256(str(v0).encode()).hexdigest() == (
    '4d178fe42d5d3275c2e9698ead08f9225640a26f8d805c25bb33f67b6ca9eb5f')

cap = 2_000_000
prime = bytearray(b'\1')*(cap+1)
prime[:2] = b'\0\0'
for p in range(2,isqrt(cap)+1):
    if prime[p]:
        prime[p*p::p] = bytes((cap-p*p)//p+1)

def exponent(k):
    def prime_power(p):
        a = p
        while a <= k//p:
            a *= p
        return a
    return prod(prime_power(p) for p in range(2,k+1) if prime[p])

assert gcd(R,norm(sub(power(H,3*exponent(65536)),(1,0)))) == 1
d = (1-v0)%R
assert gcd(d,R) == 1
iv = pow(v0,-1,R)
t = ((1+d)*iv%R,2*iv%R)
assert mul(t,(t[0],-t[1]),R,d) == (1,0)
u = power(t,exponent(100000),R,d)
assert gcd(R,u[0]-1) == 1

prev, count, batch = 0, 0, 1
steps = [(1,0)]
for p in range(100001,cap+1):
    if not prime[p]:
        continue
    if prev == 0:
        v = power(u,p,R,d)
    else:
        gap = p-prev
        while len(steps) <= gap:
            steps.append(mul(steps[-1],u,R,d))
        v = mul(v,steps[gap],R,d)
    prev,count,batch = p,count+1,batch*(v[0]-1)%R
assert (count,prev,gcd(batch,R)) == (139341,1999993,1)
assert jac(2,65) == 1 and not any(x*x%65 == 2 for x in range(65))
print("PASS")
