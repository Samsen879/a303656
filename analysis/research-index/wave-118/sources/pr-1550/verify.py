from math import gcd
A=3**540-3**113+7986363
t=5**10
D=441*39929
n=t**27-t**20+A
C,rem=divmod(n,D)
assert rem==0 and C.bit_length()==832
assert gcd(n,27*t**26-20*t**19)==1
assert gcd(C,2*D)==1 and D==21**2*(100**2+173**2)
assert A>1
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


X=[(513794427461381121160503//8**j)%8 for j in range(27)]
Y=[(2254133759375617868422420//8**j)%8 for j in range(27)]
XX,YY=mul(X,X,8),mul(Y,Y,8)
assert all((a+b+(1 if j==1 else -t if j==0 else 0))%8==0
           for j,(a,b) in enumerate(zip(XX,YY)))
def nm(z): return sum(t*t for t in z)
def gm(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def gq(z,w):
 a,b=z; c,d=w; m=nm(w)
 return (a*c+b*d,b*c-a*d),m
def gg(z,w):
 while w!=(0,0):
  v,m=gq(z,w); q=tuple((2*a+m)//(2*m) for a in v)
  u=gm(q,w)
  z,w=w,tuple(a-b for a,b in zip(z,u))
 return z
def div(z,w):
 v,m=gq(z,w); assert all(a%m==0 for a in v); return tuple(a//m for a in v)
p=(2,-1) # Norm(theta+i)=2+i^3 for theta^3=2.
assert nm(p)==5 and 1**3+2==3
Z=gm(gm(p,p),p); d=gm((2,1),(2,1)); h=gg(Z,d)
a,b=div(d,h)
w=div(Z,gm(h,(a,-b)))
assert nm(w)==5 and nm(w)*nm(d)==nm(Z)
print("degree 27, derivative gcd 1, dyadic norm witness, opposite orientations all verified")
