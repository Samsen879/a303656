from math import gcd, isqrt

def v(n,p):
    count = 0
    while n%p == 0:
        n //= p
        count += 1
    return count

def control(n,k,x,z,delta,u,w):
    assert gcd(n,2*k) == 1 and z%n == 0
    assert x*x+k == delta*u*u and x*x-k == delta*w*w
    assert z == delta*u*w
    r = delta*(u+w)*pow(x,-1,n) % n
    assert r*r % n == 2*delta % n
    d = gcd(x*x-k,n)
    assert gcd(d,n//d) == 1 and d%4 == (n//d)%4 == 3
    return r,d,n//d

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert rem == 0 and C.bit_length() == 832
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N == 0
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == gcd(b*c,C) == 1
k = b*c
assert c == 2*3*5*79 and k%128 == 28
assert [v(k,p) for p in (2,3,5,79)] == [2,1,2,1]
assert pow(2,1,3) == 2
assert control(161,240,17,161,1,23,7) == (87,7,23)
assert control(1785,239,169,28560,2,120,119) == (457,119,15)
print("literal square-class restrictions and both controls passed")
