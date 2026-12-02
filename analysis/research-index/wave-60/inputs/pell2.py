from math import isqrt, lcm

D,d = 2396217167350200,2662463519278
b,v = 6406803,2026009
assert b*b-10*v*v == -1
assert D == 100*v*(9*v-b) == 30**2*d

K,H = 23598564032,80834627480
pA,pB,pC = 4259,163,563
qA,qB = pA*pA,pB*pB
N = 30*lcm(84,qA,qB,pC)

def mul(x,y,d,q):
    a,b = x
    c,e = y
    return (a*c+d*b*e)%q,(a*e+b*c)%q

def power(g,k,d,q):
    r = (1,0)
    while k:
        if k&1:
            r = mul(r,g,d,q)
        g = mul(g,g,d,q)
        k //= 2
    return r

# Exact continued-fraction states, convergent coordinates modulo N.
a0 = isqrt(d)
assert a0*a0 < d
m,q,a = 0,1,a0
x0,x,y0,y = 0,1,1,0
for j in range(150878):
    x0,x = x,(a*x+x0)%N
    y0,y = y,(a*y+y0)%N
    m = q*a-m
    q,rem = divmod(d-m*m,q)
    assert not rem and q>0
    a = (a0+m)//q
    assert ((m,q)==(a0,1)) == (j==150877)

# The even period certifies norm +1. Convert its cube to sqrt(D).
xx,yy = power((x,y),3,d,N)
assert yy%30 == 0
gamma = xx,yy//30

assert (K%8,K%1511945,K%6683) == (0,126472,2193)
assert H == 8*1511945*6683
assert power(gamma,K,D,84)[1] == 0
assert power(gamma,H,D,84) == (1,0)

def raw(k,p,e,depth=2):
    q = p**depth
    y,w = power(gamma,k,D,q)
    Z = 2*y*w%q
    return (2*(500*Z**4+180*Z*Z)+e)%q

for p,e,r in ((pA,73,4017),(pB,9,133)):
    assert p%4==3 and all(p%s for s in range(2,isqrt(p)+1))
    assert power(gamma,H,D,p*p)==(1,0)
    assert raw(K,p,e)==p*r

out = [0]*5
for f in ((1,748022920,151550056689912000),
          (1,-748022560,151550103999024000)):
    for i,x in enumerate(f):
        for j,y in enumerate(f):
            out[i+j] += x*y
assert out == [2,720,8000+720*D,16000*D,8000*D*D]

# The original assigned t+34 gate at 563 fails on this unit orbit.
pair = (1,0)
for _ in range(47):
    y,w = pair
    Z = 2*y*w%563
    assert (500*Z**4+180*Z*Z+34)%563 != 0
    pair = mul(pair,gamma,D,563)
assert pair == (1,0)

print(K,H,raw(K,4259,73),raw(K,163,9))
