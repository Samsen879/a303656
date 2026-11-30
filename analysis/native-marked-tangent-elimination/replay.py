from math import gcd, isqrt

Q = 103*131*151
P, p = 127*Q, 19427
G = 72*P*P
C, U = 20186395111860173428050, 696150
K = C-U*(P+1)//2
L = 4*Q*13716*p*p
M, W = L//(6*p), 4*L

def norm(x,y):
    return x*x+y*y

def delta(m):
    q = G*m
    r = (pow(3,C,q)+pow(5,C,q)-pow(3,K+U,q)-pow(5,U,q)) % q
    assert r % G == 0
    return r//G

x,y = 7359532787444057600,1018721500
d0,e = 34067174218295160770,70239850202420745448
B, p2 = W*e,p*p
marks = (64,27,103,127,131,151)
target = (16,2,0,73,0,0)
D0 = delta(W)
x0,y0 = 4*Q*52,4*Q*125

assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
assert (x-x0)%p == (y-y0)%p == 0
assert (norm(x0,y0)+D0)%p2 == 13773*p
assert tuple(norm(x,y)%m for m in marks) == target
assert gcd(d0,e) == 2 and norm(x,y)%p
assert (x+d0)%p2 == (y+e)%p2 == (norm(x,y)+D0)%p2 == 0
assert (d0//2+x)%3 == (e//2+y)%3 == 0
assert (norm(x+d0,y+e)-norm(x,y)-D0)%(12*M) == 0
assert M == 361932368792184 and L == 6*p*M
assert max(M,B,e)<2**150 and C>1100 and G<2**64
assert max(K+U,U)<=C-8

def lift(D):
    d = d0+B*((isqrt(D//M)-d0)//B)
    a,b = d//2,e//2
    h,r = divmod(D-norm(d,e)-2*(d*x+e*y),4*M)
    assert r == 0 and h%3 == 0
    s = h*pow(d0//2,-1,b)%b
    t = (h-a*s)//b
    X,Y = x+M*s,y+M*t
    j,k = M*b,-M*a
    J = norm(j,k)
    t = (J-2*(X*j+Y*k))//(2*J)
    X,Y = X+t*j,Y+t*k
    if (X+d)%p2 == (Y+e)%p2 == 0:
        side = 1 if X*j+Y*k <= 0 else -1
        X,Y = X+side*j,Y+side*k
    return X,Y,d,j,k

D = D0+W*2**320
X,Y,d,j,k = lift(D)
assert norm(X+d,Y+e)-norm(X,Y) == D
assert tuple(norm(X,Y)%m for m in marks) == target
assert norm(X+d,Y+e)%p2 == 0 < norm(X+d,Y+e)%p**4
assert 0 < 100*norm(X,Y) < 51*M*D

# 独立枚举一个完整切向周期，核对唯一的禁止数字。
bad = [i for i in range(p)
       if (X+d+i*j)%p2 == (Y+e+i*k)%p2 == 0]
assert bad == [35]
i = bad[0]
assert norm(X+d+i*j,Y+e+i*k)%p**4 == 0
assert norm(X+j//2,Y+k//2)%64 == 0
assert norm(X+j//3,Y+k//3)%27 == 20
assert (X+d+j//p)%p or (Y+e+k//p)%p
print("PASS", M, bad, norm(X,Y).bit_length())
