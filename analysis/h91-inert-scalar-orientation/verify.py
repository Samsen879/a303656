S = 157081129293072600000
D = 199**2 * 6367**2 * S
H = D * 761 * 1523**2
j = 136817663614266234600099 + 13*199*S*3976
n = 10995679050515117110960 + 150*199*S*3976 + D*336788
r, B = 6367, (39480499, 12484830)
m, N = r**3, (r+1)//2

def mul(a, b, trace=None):
    x, y = a
    z, w = b
    if trace is None:
        return (x*z+10*y*w) % m, (x*w+y*z) % m
    return (x*z-y*w) % m, (x*w+y*z+trace*y*w) % m

def power(a, k, trace=None):
    b = (1, 0)
    while k:
        if k & 1:
            b = mul(b, a, trace)
        a, k = mul(a, a, trace), k//2
    return b

def F(t):
    return t*t + 356*t + 49284

assert all(r % d for d in range(2,80))
assert pow(10,(r-1)//2,r) == r-1
A = tuple(x*pow(31,-1,m) % m for x in (7969,2520))
J = power(A,2*j)
w = mul(J,power(B,2*n))
tau, eta = 2*w[0] % r, w[1] % r
assert (tau,eta) == (5103,4991)
for step in (r,r*r):
    assert F(tau) % step == 0
    tau += step * (-(F(tau)//step)*pow(2*tau+356,-1,r) % r)
assert F(tau) % m == 0
assert F(2*w[0])*pow(10000,-1,m) % m == 4648*r*r
assert (2*power((19,6),N)[0]+2) % m == 5541*r*r
assert power(B,H) == (1,0) and H % r**3 != 0

c = n % r**2
assert c == 31471189
b = power((0,1),N,tau)[1]
assert b % r == 0 and eta*(b//r) % r == 3741
ds = (tau*tau-4)*pow(40,-1,m) % m

def reads(k):
    a = mul(power(J,N),power(B,2*k*N))[1]
    assert a % r == 0
    return a//r % r, ((a//r)**2-ds*(b//r)**2) % r**2

assert reads(n) == reads(c) == (3741,30224149)
assert reads(0) == (4424,3577457)
assert 30224149 == 4747*r and 3577457 % r != 0
print('PASS: actual inert 6367 scalar orientation depths (2,1); dropping retained digit gives (1,1)')
