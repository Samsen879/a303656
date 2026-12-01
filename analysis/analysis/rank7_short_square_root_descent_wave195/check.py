from math import gcd, isqrt

def lift_zero(d, depth):
    r = 0
    for j in range(1, depth+1):
        if (r*r-r+d) % (1 << j):
            r += 1 << (j-1)
    return r

def form(P, a, r):
    b = (1-2*r+a) % (2*a)-a
    c, rem = divmod(b*b+P, 4*a)
    assert rem == 0
    return a, b, c

def reduced(f):
    a, b, c = f
    return abs(b) <= a <= c

z = 3**540+5**270+7986363-3**113-5**200
C, rem = divmod(z, 441*39929)
assert rem == 0 and C.bit_length() == 832
s = isqrt(C)+452
P = s*s-C  # Uses the prior ECPP certificate for this exact P.
assert P % 24 == 7 and P > 4*s
d, limit = (P+1)//4, isqrt(P//3)
rs = (lift_zero(d,214), lift_zero(d,216)-(1 << 216))
blocks = []
for j, r in zip((107,108), rs):
    B, rem = divmod(r*r-r+d, 1 << (2*j))
    assert rem == 0 and (1 << j) < B <= limit
    assert B % 2 and gcd(B,P) == gcd(B,C) == 1
    assert pow(2,B-1,B) != 1  # B is composite.
    assert reduced(form(P,B,r))
    blocks.append(B)
B1, B2 = blocks
assert (B1.bit_length(), B2.bit_length()) == (210,212)
assert (isqrt(limit//B1), isqrt(limit//B2)) == (2,1)

forms = [form(P,4*B1,r) for r in range(rs[0]%B1,4*B1,B1)
         if (r*r-r+d) % (4*B1) == 0]
assert len(forms) == 2 and sum(map(reduced,forms)) == 1
a, b, c = next(f for f in forms if not reduced(f))
assert (c,-b,a) == form(P,B2,rs[1])
assert b*b+P == 16*B1*B2

# Sharp odd-support control. Work in Z[omega] for P=199.
p, a, x, y = 199, 7, 24, 2
assert x*x+p*y*y == 4*a**3
r3 = (-(x-y)//2)*pow(y,-1,a**3) % a**3
assert (r3*r3-r3+50) % a**3 == 0
assert form(p,a,r3%a) == (7,5,8)
assert 7*11**2+5*11*(-10)+8*(-10)**2 == 1097
assert 36**2-199 == 1097 == 16**2+29**2

def mul(U, V):
    u, v = U
    w, z = V
    return u*w-50*v*z, u*z+v*w+v*z

beta, alpha = (57,-10), (11,2)
cube = mul(mul(beta,beta),beta)
assert any(cube == mul(alpha,(i*31333-j*1304,j*2608))
           for i in (-1,1) for j in (-1,1))
assert 31333**2+199*1304**2 == 1097**3 and gcd(1304,1097)==1
assert 869 == 11*79 and 869 % 121 != 0
print("Three literal reduced rows excluded up to conjugation.")
print("Sharp control 1097 verified. True negative 869 verified.")