from math import gcd, isqrt

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def gg(z,w):
    while w != (0,0):
        m = w[0]**2+w[1]**2
        a,b = mul(z,(w[0],-w[1]))
        r,s = mul(((2*a+m)//(2*m),(2*b+m)//(2*m)),w)
        z,w = w,(z[0]-r,z[1]-s)
    return z

def reduce_track(a,b,c):
    x,y = 1,0
    while True:
        k = (a-b)//(2*a)
        x -= k*y
        b,c = b+2*a*k,c+b*k+a*k*k
        if a<c or (a==c and b>=0):
            return (a,b,c),(x,y)
        a,b,c = c,-b,a
        x,y = y,-x

def recover(n,N,s,c,H):
    m,j,k = H
    assert j%2==0 and gcd(m,2*n*N)==1
    assert j*j-4*m*k == -4*n*N
    r = j//2
    a = (r*r+n*N)//m
    r = (r-m*(a*pow(2*r,-1,m)%m))%(m*m)
    assert (r*r+n*N)%(m*m)==0
    Q,(x,y) = reduce_track(m*m,2*r,(r*r+n*N)//(m*m))
    assert Q==(min(n,N),0,max(n,N))
    if n>N:
        x,y = y,x
    assert n*x*x+N*y*y==m*m and gcd(x,y)==1
    z = m*pow(c*y,-1,n)%n
    assert z*z%n==n-1
    u,v = gg((n,0),(z,1))
    assert u*u+v*v==n and gcd(u,v)==1
    return s*u,s*v

assert recover(41,5,1,6,(17,8,13))==(-4,-5)
assert recover(89,5,7,66,(293,116,13))==(-56,-35)
assert 4361==49*89 and pow(5,3,7)==6
assert 34601==186**2+5 and 34601%49==7

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r and C.bit_length()==832
N = C-2370**2
assert gcd(C,N)==1 and (C%8,N%8)==(1,5)
assert 1<N<C and isqrt(C)**2!=C and isqrt(N)**2!=N
bound = isqrt(min(4*C+N,C+16*N)-1)+1
assert bound.bit_length()==418

q = 39929
assert all(q%d for d in range(2,isqrt(q)+1))
assert q==100**2+173**2 and gcd(C*N,q)==1
assert (-C*N)%q==26585 and pow(-C*N,(q-1)//2,q)==q-1
print("Literal coprime half-ideal lower bound:", bound)
