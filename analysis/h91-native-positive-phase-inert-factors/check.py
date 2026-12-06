from math import gcd, isqrt, lcm

w = 145136801226917022041956472894336429954
gamma, beta = (7969,504), (39480499,2496966)
N0 = 35_100_037
p_big = 9_438_893_953

def mul(x,y,m,D=250):
    a,b = x
    c,d = y
    return (a*c+D*b*d)%m, (a*d+b*c)%m

def power(x,n,m,D=250):
    y = (1,0)
    while n:
        if n&1:
            y = mul(y,x,m,D)
        x = mul(x,x,m,D)
        n //= 2
    return y

def orbit(n,m):
    return mul(power(gamma,100,m),power(beta,n,m),m)

def F(a,b):
    d = a*a-250*b*b
    u = a*b+w*d
    return 11*u*u+(200*b*b+36*d)*u-16*d*d

def value(n,m):
    return F(*orbit(n,m))%m

def jac(a,q):
    a %= q
    sign = 1
    while a:
        while a%2==0:
            a //= 2
            if q%8 in (3,5):
                sign = -sign
        a,q = q,a
        if a%4==q%4==3:
            sign = -sign
        a %= q
    return sign if q==1 else 0

assert all(p_big%d for d in range(2,isqrt(p_big)+1))
L = lcm(600000*41**2,43-jac(250,43),p_big-jac(250,p_big))
assert L == 4_760_034_221_002_200_000
for m in (128,3,3125,7,13,59,103,41**3,43,p_big):
    assert power(beta,L,m)==(1,0)
assert power(beta,L,19)[1] == 0
# At 31 the norm of gamma is zero and its reduction is on a fixed directed line.
assert power(beta,L,31)==(1,0)
assert orbit(N0,4)[1]==2
assert value(N0,128)==16
assert value(N0,3125)==3100
assert value(N0,41**3)==41**2*31 and jac(31,41)==1
assert all(jac(value(N0,p),p)==1 for p in (3,7,13,19,31,43,59,103,p_big))

C1 = (11*w*w+36*w-16)//4
C2 = F(5,1)
assert (11*w*w+36*w-16)==4*C1
assert (C1%4,C2%4,gcd(C1,C2),gcd(C1,5)) == (1,3,1,1)
assert F(0,1) != 0
mod = C1*C2
assert mod.bit_length()<=529
assert power((3,1),10,10*mod,10)==(beta[0],5*beta[1])
assert gamma[0]**2-250*gamma[1]**2 == 31**2
assert beta[0]**2-250*beta[1]**2 == 1

def signs(t):
    n = N0+L*t
    u,v = mul(power((gamma[0],5*gamma[1]),50,mod,10),
              power((3,1),5*n,mod,10),mod,10)
    assert (u*u-10*v*v+31**100)%mod == 0
    a,b = orbit(n,mod)
    assert ((u*u+10*v*v-a)%mod,(2*u*v-5*b)%mod) == (0,0)
    v_over_5 = v*pow(5,-1,C1)%C1
    left,right = jac(u,C1),jac(v_over_5,C1)
    line = jac((u-v)**2+9*v*v,C2)
    whole = jac(b*pow(2,-1,C1),C1)
    assert whole == left*right
    return left,right,line,whole

assert signs(0) == (-1,1,-1,-1)
assert signs(5) == (-1,-1,1,1)
assert signs(6) == (-1,-1,1,1)
assert signs(9) == (1,1,1,1)
assert value(N0+2*L,79**2) == 3*79
assert all(jac(value(N0+t*L,79),79)==1 for t in (5,6,9))
print('PASS full retained phase, native split supports, cancellation and positive comparison')


def primitive_word(t):
    n = N0+L*t
    x,y = mul(power((gamma[0],5*gamma[1]),10,mod,10),
              power((3,1),n,mod,10),mod,10)
    X4 = x**4+100*x*x*y*y+500*y**4
    Y4 = x**4+20*x*x*y*y+20*y**4
    u,v = power((x,y),5,mod,10)
    assert (x*X4%mod,5*y*Y4%mod) == (u,v)
    assert mod.bit_length() == 528
    return tuple(jac(a,C1) for a in (x,X4,y,Y4))+(signs(t)[2],)

assert primitive_word(0) == (1,-1,1,1,-1)
assert primitive_word(5) == primitive_word(6) == (1,-1,1,-1,1)
assert primitive_word(9) == (1,1,-1,-1,1)
assert all(-1 in primitive_word(t) for t in range(18))
assert primitive_word(18) == (1,)*5
assert jac(value(N0+18*L,79),79) == 1
# Finite-field support controls, using primitive tuples of the proper norm.
for p in (11,41,59,71,89,109):
    Q = 31**20%p
    for x in range(p):
        for y in range(p):
            if (x*x-10*y*y+Q)%p:
                continue
            X4 = (x**4+100*x*x*y*y+500*y**4)%p
            Y4 = (x**4+20*x*x*y*y+20*y**4)%p
            if X4==0:
                assert p%40 in (1,31)
            if Y4==0:
                assert p%40 in (1,29)
print('PASS fifth-power splitting, split prime types, and final comparison t=18')
