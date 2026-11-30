from math import isqrt
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a): return a[0]**2+a[1]**2
def divrem(a,b):
    x,y=mul(a,(b[0],-b[1]))
    n=norm(b)
    q=((2*x+n)//(2*n),(2*y+n)//(2*n))
    z=mul(q,b)
    return q,(a[0]-z[0],a[1]-z[1])
def gcd(a,b):
    while b!=(0,0):
        _,r=divrem(a,b)
        a,b=b,r
    return a
def exact_div(a,b):
    q,r=divrem(a,b)
    assert r==(0,0)
    return q
def reconstruct(Z,D,C):
    N=200*Z*Z+36+11*D
    assert Z%2==0 and D%8==2 and C*C+16==D*N
    X=(4,-C)
    g=exact_div(gcd((D,0),X),(1,1))
    assert norm(g)==D
    b,d=g[0],-g[1]
    P,Q=exact_div(X,g)
    assert (P-b)%2==(Q-d)%2==0
    assert P*b+Q*d==4 and P*P+Q*Q-11*D==200*Z*Z+36
    return decode(Z,(P-b)//2,b,(Q-d)//2,d)
def decode(Z,a,b,c,d):
    v,w=(a,c),(b,d)
    x,y,z=mul(v,v),mul(v,w),mul(w,w)
    h=tuple(x[i]+y[i]+3*z[i] for i in range(2))
    target=500*Z**4+180*Z*Z+25
    assert norm(h)==5*target
    for div in [(2,1),(2,-1)]:
        q,r=divrem(h,div)
        if r==(0,0):
            assert norm(q)==target
            return tuple(sorted(abs(x) for x in q))
    raise AssertionError
assert reconstruct(4,58,474)==(99,348)
assert reconstruct(12,10,538)==(624,3163)
Z=2
A=50*Z*Z+9
v=500*Z**4+180*Z*Z+25
assert v==8745 and v%9==6
B=(isqrt(400*(A*A+44))-2*A)//11
for D in range(2,B+1,8):
    u=D*(200*Z*Z+36+11*D)-16
    assert isqrt(u)**2!=u
print("Z=4 and Z=12 reconstruct; complete bounded Z=2 negative passes")
