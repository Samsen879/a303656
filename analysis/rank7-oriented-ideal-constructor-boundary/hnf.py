from math import gcd

def gaussian_gcd(c, r):
    x, y, z, w = c, 0, r, 1
    while z or w:
        n = z*z + w*w
        a = (2*(x*z+y*w)+n)//(2*n)
        b = (2*(y*z-x*w)+n)//(2*n)
        x, y, z, w = z, w, x-a*z+b*w, y-a*w-b*z
    assert x*x+y*y == c and gcd(x,y) == 1
    return x, y

def from_hnf(N, u, a, d, b):
    M = N-u*u
    assert N%2 and gcd(N,u) == 1 and M%4 == 1
    assert a > 0 and b > 0 and 0 <= d < a and a*b == N
    assert a%b == d%b == 0
    c, h = a//b, d//b
    assert ((M-1)//4-h*(h+1)) % c == 0
    if c == 1:
        return b, c, 0, b, 0
    r = (-2*h-1)*pow(u,-1,c) % c
    assert (r*r+1) % c == 0
    x, y = gaussian_gcd(c,r)
    assert (b*x)**2+(b*y)**2 == N
    return b, c, r, b*x, b*y

assert from_hnf(17,2,17,4,1) == (1,17,4,4,1)
assert from_hnf(45,2,15,0,3) == (3,5,2,6,3)
assert 45%3 == 0 and all((r*r+1)%3 for r in range(3))

# N=21, M=17. Only b=1 is possible and the ideal
# condition h(h+1)=4 mod 3 has no solution.
assert 21%4 == 1 and 21%9 == 3
assert all((h*(h+1)-4)%3 for h in range(3))

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
assert gcd(C,2*2370) == 1 and C%24 == 17
print("controls passed; literal C is 832 bits and 17 mod 24")
