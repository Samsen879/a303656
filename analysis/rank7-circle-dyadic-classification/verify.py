from math import isqrt

A = 3**540 - 3**113 + 7986363
T, D = 5**5, 441*39929
F = lambda z: z**54-z**40+A
C, rem = divmod(F(T),D)
assert rem == 0 and C.bit_length() == 832 and C % 8 == 1

def pack(a):
    return sum((z%2)<<j for j,z in enumerate(a))

def vec(n):
    return [(n>>j)&1 for j in range(27)]

def add(a,b,m):
    return [(x+y)%m for x,y in zip(a,b)]

def scale(k,a,m):
    return [k*x%m for x in a]

def mul(a,b,m):
    c = [0]*53
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            c[j+k] += x*y
    for j in range(52,26,-1):
        z = c[j]%m
        c[j-7] += z
        c[j-27] -= A*z
    return [x%m for x in c[:27]]

# Binary polynomials encoded as integers.
def pm(a,b):
    c = 0
    while b:
        if b&1:
            c ^= a
        a <<= 1
        b >>= 1
    return c

def mod(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a

def gcd(a,b):
    while b:
        a,b = b,mod(a,b)
    return a

def power(a,n,f):
    b = 1
    while n:
        if n&1:
            b = mod(pm(a,b),f)
        a = mod(pm(a,a),f)
        n >>= 1
    return b

f8 = sum(1<<j for j in (8,7,6,5,4,3,0))
f19 = sum(1<<j for j in (19,18,13,9,7,5,4,3,0))
assert A%2 == 1 and pm(f8,f19) == (1<<27)^(1<<20)^1
traces = []
for f,d,p in [(f8,8,2),(f19,19,19)]:
    assert power(2,2**d,f) == 2
    assert gcd(power(2,2**(d//p),f)^2,f) == 1
    z = power(3,2**d-2,f)  # (beta+1)^(-1)
    trace = 0
    for _ in range(d):
        trace ^= z
        z = mod(pm(z,z),f)
    traces.append(trace)
assert traces == [1,0]

# Solve a binary linear map on the degree-27 quotient.
def solve(f,right):
    piv, ker = {}, []
    for j in range(27):
        a,b = pack(f(vec(1<<j))),1<<j
        while a and a.bit_length() in piv:
            v,w = piv[a.bit_length()]
            a,b = a^v,b^w
        if a:
            piv[a.bit_length()] = a,b
        else:
            ker.append(b)
    a,b = pack(right),0
    while a:
        if a.bit_length() not in piv:
            return []
        v,w = piv[a.bit_length()]
        a,b = a^v,b^w
    out = [b]
    for z in ker:
        out += [u^z for u in out]
    return out

y,e = vec(2),vec(1)
root, = solve(lambda z:mul(z,z,2),y)
for sign in (-1,1):
    defect = add(mul(vec(root),vec(root),4),scale(-sign,y,4),4)
    assert all(a%2 == 0 for a in defect)
    assert all(gcd(pack([a//2 for a in defect]),f) == 1
               for f in (f8,f19))

def counts(s2):
    c = add(scale(s2-T*T,e,8),scale(-1,y,8),8)
    d = scale(T*T,y,8)
    roots = solve(lambda z:add(mul(z,z,2),mul(c,z,2),2),d)
    inv, = solve(lambda z:mul(c,z,2),e)
    n4 = n8 = 0
    for bits in roots:
        w = vec(bits)
        for m in (2,4):
            err = add(add(mul(w,w,2*m),mul(c,w,2*m),2*m),d,2*m)
            assert all(a%m == 0 for a in err)
            k = mul(vec(inv),[a//m for a in err],2)
            w = add(w,scale(m,k,2*m),2*m)
        assert add(add(mul(w,w,8),mul(c,w,8),8),d,8) == [0]*27
        root, = solve(lambda z:mul(z,z,2),w)
        x0 = vec(root)
        delta = add(w,scale(-1,mul(x0,x0,8),8),8)
        if any(a%4 for a in delta):
            continue
        n4 += 1
        lifts = solve(lambda z:add(mul(z,z,2),mul(x0,z,2),2),
                      [a//4 for a in delta])
        if lifts:
            x1 = add(x0,scale(2,vec(lifts[0]),8),8)
            assert mul(x1,x1,8) == w
            n8 += 1
    return len(roots),n4,n8

rows = [counts(t) for t in (0,1,4)]
assert rows == [(4,1,1),(4,0,0),(4,1,0)]

s = 4*21**3*11
for p,e0 in ((3,3),(7,3),(11,1)):
    assert C%p != 0 and s % p**e0 == 0 and F(T) % p**e0 != 0
R = F(T+s)*F(T-s)
u = isqrt(R)
assert R.bit_length() == 2013 and u*u < R < (u+1)**2
print("s^2 mod 8 = 0,1,4:", rows, "Artin–Schreier traces:", traces)
print(s, "passes 2,3,7,11; global resultant nonsquare")
