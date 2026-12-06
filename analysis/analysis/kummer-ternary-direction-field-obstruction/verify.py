from math import gcd, isqrt

b = 3**540 - 3**113 + 7986363
D = 441*39929
K = 13*17*39929
t = 5**10

def gm(x,m):
    return (pow(x,27,m)-pow(x,20,m)+b)%m

C,r = divmod(t**27-t**20+b,D)
assert not r and C.bit_length()==832 and C%384==65 and C%7==1

# Recover and verify the literal three-square witness.
z = 2370
N = C-z*z
w = pow(2,(N-1)//4,N)
assert w*w%N == N-1
s,u = N,w
while u*u > N:
    s,u = u,s%u
v = isqrt(N-u*u)
assert u*u+v*v+z*z==C and gcd(C,z)==1
assert (u.bit_length(),v.bit_length(),z.bit_length())==(416,416,12)

G = [b]+[0]*26+[1]
G[20] = -1

def trim(f,p):
    f = [x%p for x in f]
    while f and f[-1]==0:
        f.pop()
    return f

def rem(f,g,p):
    f = trim(f,p)
    inv = pow(g[-1],-1,p)
    while len(f)>=len(g):
        k = len(f)-len(g)
        c = f[-1]*inv%p
        for i,x in enumerate(g):
            f[k+i] -= c*x
        f = trim(f,p)
    return f

def mul(f,g):
    h = [0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j] += x*y
    return h

def power(x,k,g,p):
    u = [1]
    while k:
        if k&1:
            u = rem(mul(u,x),g,p)
        x = rem(mul(x,x),g,p)
        k //= 2
    return u

def fact_degrees(p):
    x,ds = [0,1],[]
    for j in range(1,28):
        x = power(x,p,G,p)
        f = x+[0]*max(0,2-len(x))
        f[1] -= 1
        a,c = trim(G,p),trim(f,p)
        while c:
            a,c = c,rem(a,c,p)
        n = len(a)-1-sum(d for d in ds if j%d==0)
        assert n>=0 and n%j==0
        ds += [j]*(n//j)
    assert sum(ds)==27
    return ds

assert fact_degrees(2)==[8,19] and fact_degrees(5)==[10,17]
assert gm(5,17)==0
assert (27*5**26-20*5**19)%17==4
assert (27*5**7-20)%17==12
assert K%17==0 and K%17**2

L = 718704
assert pow(25,L,384*D)==1
assert (pow(25,L,343)-1)%343 in range(49,343,49)

assert pow(25,L*7,343)==1 and pow(25,L*49,2401)==1

def value(j,m):
    return gm(pow(25,5+L*j,m),m)

assert [value(j,343) for j in range(7)]==[98,294,147,0,196,49,245]
assert [value(3+7*k,2401) for k in range(7)]==[
    2058,1029,0,1372,343,1715,686
]
assert K*(27*pow(t,7,7)-20)%7==3
assert sum(x*x for x in (1,2,3))%7==0
assert all(((x*x+1)*(x*x-3))%7 for x in range(7))
print("Literal ternary witness, field obstruction, and exponent-family veto verified.")
