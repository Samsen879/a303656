from math import gcd, prod

w = 145136801226917022041956472894336429954
c = [812631197371,-3224504217296,1221894193504,3974918284800,
     1342345691025,6000380000,1590050000,19580000000,3025000000]
R, rem = divmod(64000000*sum(v*w**i for i,v in enumerate(c)),
               2**12*3**2*5**6*43*9438893953)
assert rem == 0
r = int("32064537358829753702005019700132167776583342482907942682802945532467830259910396415190303656162869987898749330554941015061061980422979703226821033694126863460018472300877065062059243591677738177222508557427309753680283891899602618508774084288492679169911413871347183106221955362842816997479851373961723")
f = [687500*w*w+2200000*w-1000000,-5500*w-8800,
     8011-17800*w-5500*w*w,22*w+36,11*w*w+36*w-16]
assert sum(v*r**i for i,v in enumerate(f)) % R == 0
assert sum(i*f[i]*r**(i-1) for i in range(1,5)) % R == 0
A = f[4]
B = (f[3]+2*r*A)%R
C = (f[2]+2*r*f[3]+3*r*r*A)%R
L, ell, D, N = ((250*A+C)%R,B), 2*(250*A-C)%R, 250, 50000

def mul(a,b):
    x,y = a
    u,v = b
    return (x*u+D*y*v)%R,(x*v+y*u)%R

def power(a,n):
    z = (1,0)
    while n:
        if n&1: z = mul(z,a)
        a = mul(a,a)
        n //= 2
    return z

def jac(a):
    a,m,t = a%R,R,1
    while a:
        while not a%2:
            a //= 2
            if m%8 in (3,5): t = -t
        a,m = m,a
        if a%4 == m%4 == 3: t = -t
        a %= m
    return t if m == 1 else 0

G, beta = power((7969,504),7), (39480499,2496966)
H = power(beta,N)
z = 2*H[0]%R
nu = (L[0]**2-D*L[1]**2)%R
K = (z*z-4)*(ell*ell-4*nu)%R
assert gcd(z,R) == 1

def W(i):
    a = mul(G,power(beta,44+i*N+N//2))
    return (4*mul(L,mul(a,a))[0]*pow(31,-14,R)+ell*z)%R

s = [W(1),W(2)]
for _ in range(16):
    s.append(((z*z-2)*s[-1]-s[-2]+(4-z*z)*ell*z)%R)
E = [(v*v-K)%R for v in s[1:-1]]
old = (W(0)**2-K)%R
assert jac(prod(E)) == jac(old) == -1
assert gcd(R,prod(e-old for e in E)) == 1

a,b = mul(G,power(beta,100044))
nodes = 1
for _ in range(17):
    nodes = nodes*(a-r*b)%R
    a,b = mul((a,b),H)
assert gcd(R,nodes) == 1

lo,hi = 0,16
while hi-lo > 1:
    mid = (lo+hi)//2
    if jac(prod(E[lo:mid])) == -1: hi = mid
    else: lo = mid
assert lo+2 == 16

print('16-step native negative product and edge index 16 verified')
