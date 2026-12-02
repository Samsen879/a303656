from math import gcd
from hashlib import sha256

A, T = 3**540-3**113+7986363, 5**10
G = lambda x: x**27-x**20+A
C, rem = divmod(G(T),441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
assert gcd(G(T),27*T**26-20*T**19) == 1

q, m = 17, 17**3
assert gcd(q,G(T)*A*(27**27*A**7-7**7*20**20)) == 1

def lift(f,a):
    for p in (q,q*q):
        (a,) = (a+p*k for k in range(q) if f(a+p*k)%(q*p) == 0)
    return a

r,j = lift(G,5),lift(lambda z:z*z+1,4)
assert (r%(q*q),j%(q*q)) == (39,38)

def mul(a,b,mod):
    c = [0]*53
    for i,x in enumerate(a):
        for k,y in enumerate(b):
            c[i+k] += x*y
    for i in range(52,26,-1):
        z = c[i]%mod
        c[i-7] += z
        c[i-27] -= A*z
    return [x%mod for x in c[:27]]

def scale(k,a,mod):
    return [k*v%mod for v in a]

def add(a,b,mod):
    return [(x+y)%mod for x,y in zip(a,b)]

def ev(f,z,mod):
    u = 0
    for v in reversed(f):
        u = (u*z+v)%mod
    return u

h = [(pow(r,26-i,m)-(pow(r,19-i,m) if i<=19 else 0))%m
     for i in range(27)]
e = scale(pow(ev(h,r,m),-1,m),h,m)
assert mul(e,e,m) == e
one = [1]+[0]*26
f = add(one,scale(-1,e,m),m)
u = [T%m,m-1]+[0]*25

plus = add(scale(q,f,m),scale(q*q,e,m),m)
minus = mul(u,add(scale(q,f,m),e,m),m)
X = scale(pow(2,-1,m),add(plus,minus,m),m)
Y = scale(pow(2*j,-1,m),add(plus,scale(-1,minus,m),m),m)
assert add(mul(X,X,m),mul(Y,Y,m),m) == scale(q*q,u,m)
a = (T-r)*pow(2,-1,q)%q
assert [v%q for v in X] == scale(a,e,q)
assert [v%q for v in Y] == scale(j*a,e,q)
assert (ev(X,r,q*q)+j*ev(Y,r,q*q))%(q*q) == 0
assert all(G(k)%5 for k in range(5))
print("literal q=17 residue control:",r,j,a)

# theta^3=2: an exact global point with denominator 5.
# It comes from z=(1+i)(theta+i)/(theta-i).
def cubic(a,b):
    c = [0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    for i in (4,3):
        c[i-3] += 2*c[i]
    return c[:3]

x,y = (7,-6,-2),(-1,-2,6)
assert [u+v for u,v in zip(cubic(x,x),cubic(y,y))] == [50,0,0]
assert (ev(x,3,5),ev(y,3,5)) == (1,2)
print("cubic global control:",x,y,"denominator 5")
