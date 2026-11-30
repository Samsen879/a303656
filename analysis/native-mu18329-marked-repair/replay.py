from math import gcd, isqrt

Q = 103*131*151
P = 127*Q
G = 72*P**2
C, U = 20186395111860173428050, 696150
K = C-U*(P+1)//2
p = 19427
p2 = p*p
L0 = 4*Q*13716
L = L0*p2

def delta(m):
    q = G*m
    r = (pow(3,C,q)+pow(5,C,q)-pow(3,K+U,q)-pow(5,U,q)) % q
    assert r % G == 0
    return r//G

def norm(a,b):
    return a*a+b*b

x0,y0 = 4*Q*52,4*Q*125
x,y = 7359532787444057600,1018721500
d0,e = 120695445400458539714,76489859205554753064
B = 4*L*e

assert p % 4 == 3 and all(p % j for j in range(2,isqrt(p)+1))
assert (norm(x0,y0)+delta(p2)) % p2 == 13773*p
assert (x-x0) % L0 == (y-y0) % L0 == 0
assert (x-x0) % p == (y-y0) % p == 0
assert gcd(d0,e) == 2
assert (x+d0) % p2 == p and (y+e) % p2 == 0
assert (norm(x+d0,y+e)-norm(x,y)-delta(4*L)) % (4*L) == 0
assert max(L,B,e) < 2**150
assert C > 1100 and K+U <= C-8 and U <= C-8 and G < 2**64
# The last line implies h1 < H/100 and delta > 2**1000.

def lift(D):
    d = d0+B*((isqrt(2*D//L)-d0)//B)
    h,r = divmod(D-norm(d,e)-2*(d*x+e*y),4*L)
    assert r == 0
    a = h*pow(d0//2,-1,e//2) % (e//2)
    b,r = divmod(h-(d//2)*a,e//2)
    assert r == 0
    X,Y = x+L*a,y+L*b
    J,T = L*(e//2),-L*(d//2)
    jj = (norm(J,T)-2*(X*J+Y*T))//(2*norm(J,T))
    return X+jj*J,Y+jj*T,d

D = delta(4*L)+4*L*2**320
X,Y,d = lift(D)
assert norm(X+d,Y+e)-norm(X,Y) == D
assert norm(X+d,Y+e) % p**3 == p2
assert tuple(norm(X,Y) % m for m in (64,27,103,127,131,151)) == (
    16,2,0,73,0,0)
assert D <= L*norm(d,e) <= 3*D
assert 0 < 2*norm(X,Y) < L*D
print("PASS", 1, 2, norm(X,Y).bit_length())
