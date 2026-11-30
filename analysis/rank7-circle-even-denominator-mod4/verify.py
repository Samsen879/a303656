from fractions import Fraction as Q
from math import comb

r, T = 3**20, 5**5
A = 3**540 - 3**113 + 7986363
C, rem = divmod(T**54-T**40+A, 441*39929)
assert rem == 0 and C.bit_length() == 832

def trim(c):
    while c and c[-1] == 0:
        c.pop()
    return c

def rempol(c, d, p):
    c = trim([x % p for x in c])
    while len(c) >= len(d):
        k = len(c)-len(d)
        a = c[-1]*pow(d[-1],-1,p) % p
        for j,x in enumerate(d):
            c[k+j] = (c[k+j]-a*x) % p
        trim(c)
    return c

def gcdpol(c, d, p):
    while d:
        c,d = d,rempol(c,d,p)
    return c

def mul(c, d, p):
    a = [0]*(len(c)+len(d)-1)
    for i,x in enumerate(c):
        for j,y in enumerate(d):
            a[i+j] += x*y
    for i in range(len(a)-1,26,-1):
        z = a[i] % p
        a[i-7] += z
        a[i-27] -= A*z
    return [x%p for x in a[:27]]+[0]*max(0,27-len(a))

def power(c, n, p):
    v = [1]+[0]*26
    while n:
        if n & 1:
            v = mul(v,c,p)
        c = mul(c,c,p)
        n //= 2
    return v

x = [0,1]+[0]*25

def degrees(p):
    g = [A%p]+[0]*19+[p-1]+[0]*6+[1]
    derivative = trim([i*g[i]%p for i in range(1,28)])
    assert len(gcdpol(g,derivative,p)) == 1
    t, ds = x[:], []
    for i in range(1,28):
        t = power(t,p,p)
        diff = trim([(a-b)%p for a,b in zip(t,x)])
        d = len(gcdpol(g,diff,p))-1
        left = d-sum(j for j in ds if i%j == 0)
        assert left >= 0 and left%i == 0
        ds += [i]*(left//i)
    return ds

assert degrees(2) == [8,19] and degrees(5) == [10,17]

# Even denominators.
q = [int(j in (7,14,17,24)) for j in range(27)]
assert mul(q,q,2) == x
v = mul(q,q,4)
v[1] = (v[1]+1)%4
assert [j for j,a in enumerate(v) if a] == [4,11,14,21]
assert set(v) == {0,2}
assert 2*(-Q(1,2)) == -1 and 2**2+Q(7,4) == 7+1-Q(9,4)

# Odd denominator audit.
assert abs(A-r**27)*100 < r**13
eps = Q(1,r**7)
assert Q(1,27)+eps < Q(1,20)
assert (sum(comb(27,k)*(eps/20)**k for k in range(2,28))
        +eps*sum(comb(20,k)*(eps/20)**k for k in range(1,21))
        +eps**2/100 < 27*eps**2)

def poly(x):
    y = x**3-3*x
    return y**3-3*y+1

lo,hi = Q(19,10),Q(2)
assert poly(lo) < 0 < poly(hi)
for _ in range(100):
    x0 = (lo+hi)/2
    if poly(x0) < 0:
        lo = x0
    else:
        hi = x0
x0 = (lo+hi)/2
cos2 = [Q(2),x0]
for _ in range(2,14):
    cos2.append(x0*cos2[-1]-cos2[-2])

sums = [Q(0)]
for value in cos2[1:]:
    sums += [t-r*value for t in sums]
masks = [0]
for a in range(1,5):
    mask = sum(1 << (j-1) for j in range(1,14)
               if j%9 in (a,9-a))
    masks += [t|mask for t in masks]
rational = set(masks+[t|256 for t in masks])
assert len(rational) == 32
err = 27*r*13**2*(hi-lo)
for mask,value in enumerate(sums):
    if mask in rational:
        assert abs(value-(r if mask&256 else 0)) < err
    else:
        for b in range(1,32,2):
            t = b*b*value
            assert abs(t-round(t)) > Q(1,2**17)+b*b*err

U,Lam = 2**111,T*T*r
assert 2**112-T*T > U > 2*Lam**2
assert (54*r)**2 < U and T*T < r
assert 27*(Q(4*Lam,U)+Q(31**2,r**6)) < Q(1,2**17)
B,L = Q(10001,10000)*r,Q(101,100)
assert r+Q(1,r**6) < B
assert (B/r)*U/(U-B)/(1-4*T*T*B/(U-B)**2) < L
assert 1+B/U+L*Lam/U**2 < L and L**27 < 2
assert B+L*Lam/U < 2*r and 4*r < U
p,q0 = Q(2*r,U),Q(4*r,U)
raw = Q(1,27**3*r**6)
errors = (Q(27,r**13)+27*T*T*p**3/(1-p)
          +Q(27*T*T,r**7)*q0/(1-q0)**2)
assert errors < raw/4

assert comb(27,13) == 20_058_300 and 4*27*r+1 < 128*r
print("odd b <= 31 replayed; even b excluded mod 4; uniform degree bound",
      comb(27,13))
