S = 157081129293072600000
D = 199**2 * 6367**2 * S
H = D * 761 * 1523**2
j = 136817663614266234600099 + 13*199*S*3976
n = 10995679050515117110960 + 150*199*S*3976 + D*336788
B = (39480499, 12484830)

def pell_power(a, k, m):
    def mul(u, v):
        x, y = u
        z, w = v
        return (x*z+10*y*w) % m, (x*w+y*z) % m
    b = (1, 0)
    while k:
        if k & 1:
            b = mul(b, a)
        a, k = mul(a, a), k//2
    return b

def P(x):
    return (((x+356)*x+49286)*x+356)*x+1

r = 1523
m, N = r**4, (r-1)//2

def depth(x):
    return max(k for k in range(5) if x % r**k == 0)

def lift(x, F, derivative):
    step = r
    while step < m:
        assert F(x) % step == 0
        x += step * (-(F(x)//step)*pow(derivative(x), -1, r) % r)
        step *= r
    return x

root10 = lift(1034, lambda x: x*x-10, lambda x: 2*x)
rho = lift(1245, P, lambda x: ((4*x+1068)*x+98572)*x+356)

def ev(pair):
    return (pair[0]+root10*pair[1]) % m

a = ev(pell_power((7969,2520), 2*j, m))*pow(31,-2*j,m) % m
b = ev(pell_power(B, 2, m))
c = n % r**2
w = a*pow(b,n,m) % m
assert c == 1799228 and w % r == 1245 and depth(H) == 2
assert P(w)*pow(10000*w*w,-1,r**3) % r**3 == 1487*r*r
assert depth(2*pell_power((19,6),N,m)[0]-2) == 2
assert depth(pow(b,H,m)-1) == 3

plus, minus = pow(rho,N,m), pow(rho,-N,m)
assert depth(plus-minus) == 1

def reads(k):
    u = pow(a*pow(b,k,m) % m,N,m)
    return depth(u-plus), depth(u-minus), depth(u+pow(u,-1,m)-plus-minus)

assert reads(n) == reads(c) == (2,1,3)
assert reads(0) == (1,1,2)
print('PASS: exact 1523 orientation, two depths, and truncated-anchor negative control')
