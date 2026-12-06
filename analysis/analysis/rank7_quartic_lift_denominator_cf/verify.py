from math import gcd, isqrt

def check(C,k):
    lo,hi = 0,1
    while k**4*hi**12 < 2*C**3:
        lo,hi = hi,2*hi
    while lo+1 < hi:
        q = (lo+hi)//2
        if k**4*q**12 < 2*C**3:
            lo = q
        else:
            hi = q
    Q = lo
    R = k*k % C
    a,b = R,C
    h0,h1,u0,u1 = 1,0,0,1
    count = positive = 0
    possible = []
    while b:
        j,a,b = a//b,b,a%b
        u0,u1 = u1,j*u1+u0
        h0,h1 = h1,j*h1+h0
        if h1 > Q**4:
            break
        count += 1
        D = h1*R-u1*C
        if D > 0:
            positive += 1
            if isqrt(h1*D)**2 == h1*D:
                possible.append((u1,h1,D))
    return Q,count,positive,possible

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert rem == 0 and C.bit_length() == 832
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1) % N == 0
while a*a > N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == gcd(b*c,C) == 1
assert isqrt(b*c)**2 != b*c
assert check(C,b*c) == (70037931905165726810,179,90,[])

n,k,x,z = 1785,239,169,28560
assert z%n == 0 and x**4-z*z == k*k
assert (0,1,1) in check(n,k)[3]
d = gcd(x*x-k,n)
assert (d,n//d) == (119,15) and gcd(d,n//d) == 1
assert d%4 == (n//d)%4 == 3
print("literal bound and saturated-factor control passed")
