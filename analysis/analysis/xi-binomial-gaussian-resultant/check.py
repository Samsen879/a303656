from math import gcd

ONE = (1, 0)
z = (13, 4)
H = 31824

def mul(z, w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def cj(z):
    return z[0],-z[1]

def neg(z):
    return -z[0],-z[1]

def add(z,w):
    return z[0]+w[0],z[1]+w[1]

def sub(z,w):
    return add(z,neg(w))

def norm(z):
    return z[0]**2+z[1]**2

def gp(z,n):
    r = ONE
    while n:
        if n&1:
            r = mul(r,z)
        z = mul(z,z)
        n //= 2
    return r

def div(z,w):
    a,b = mul(z,cj(w))
    n = norm(w)
    assert a%n == b%n == 0
    return a//n,b//n

def gg(z,w):
    while w != (0,0):
        a,b = mul(z,cj(w))
        n = norm(w)
        quot = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w = w,sub(z,mul(w,quot))
    return z

def associates(z,w):
    return norm(z)==norm(w) and norm(gg(z,w))==norm(z)

assert -37*143+49*108 == 1 and 143%108
assert mul((2,1),(6,-1)) == z
assert norm(z)==185 and norm(gg(z,cj(z)))==1

def phasecheck(q,x,a,c,sign):
    assert norm(gg(a,c))==1
    assert norm(gg(q,mul(z,cj(z))))==1
    gamma_num = mul((-sign,0),cj(z))
    r = sub(mul(gp(z,143),gp(neg(c),108)),
            mul(gp(a,108),gp(gamma_num,143)))
    support = gg(q,r)
    alpha = mul(gp(neg(c),37),gp(z,49))
    beta = mul(gp(a,37),gp(gamma_num,49))
    good = gg(support,sub(mul((x,0),alpha),beta))
    direct = gg(q,add(mul(a,(x**143,0)),c))
    assert associates(good,direct)
    return norm(support),norm(good)

def native(n):
    x = 3**n
    t = x**108
    b,c = x**143,x**35
    A,B = (b*b-c*c)//2,(b*b+c*c)//2
    assert A%104 == B%153 == 0
    Xi = (B//153,-(A//104))
    plus = add(mul(z,(t,0)),cj(z))
    minus = sub(mul(z,(t,0)),cj(z))
    assert mul((H,0),Xi)==mul((0,-x**70),mul(plus,minus))
    L1 = div(plus,(104,-26))
    L2 = div(minus,(32,8))
    assert Xi==mul((0,-3**(70*n-2)),mul(L1,L2))
    assert gcd(*Xi)==3**(70*n-2)
    return x,b,c,Xi,L1,L2

x,b,_,Xi,L1,L2 = native(323)
for s,bits in ((0,330),(22608,167)):
    assert 832*3**s*4*14**286*(2**bits)**216 < b
    assert 832*3**s*2*14**143*(2**(2*bits))**108 < b
    print("exclusion bounds",s,bits,2*bits)

K = ((8,-17),(2,33),(34,-49),(10522,-53347))
assert tuple(map(norm,K))==(353,1093,3557,2956614893)
Q1 = div(L1,K[-1])
Q2 = div(L2,mul(K[0],mul(K[1],K[2])))
for sign,Q in ((1,Q1),(-1,Q2)):
    result = phasecheck(Q,x,ONE,(-5,0),sign)
    assert result==(1,1)
    print("literal 5-query",sign,result)

pi = K[0]
c0 = (-pow(x,143,353),0)
assert c0==(-252,0)
assert pow(3,2288,353)==352

def verify_coordinates(n,expected):
    x,b,c,Xi,L1,L2 = native(n)
    assert norm(gg(L2,pi))==353
    assert phasecheck(pi,x,ONE,c0,-1)==(353,expected)

    gbar = mul((3**(35*n-1),0),div(L2,pi))
    f = mul((0,-3**(35*n-1)),mul(L1,pi))
    g = cj(gbar)
    assert mul(gbar,f)==Xi
    D = norm(g)
    U,r = divmod(185**2*D+norm(f),2)
    assert r==0 and b**4<U*U<=2*b**4+25
    assert U%64==27 and U%3==0
    for t,direction in ((b,(-153,104)),(c,(153,104))):
        y = mul(direction,g)
        coordinate = div(sub(mul(y,y),mul(f,f)),(2,0))
        assert norm(coordinate)==U*U-t**4
    print("genuine height phase control",n,(353,expected),U%3,U%64)

verify_coordinates(323,353)
verify_coordinates(2611,1)
