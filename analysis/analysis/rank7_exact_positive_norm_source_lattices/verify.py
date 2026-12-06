from math import gcd, isqrt, prod

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def mul(k,a):
    return tuple(k*x for x in a)

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def reduced(u,v,det):
    while True:
        if dot(u,u)>dot(v,v):
            u,v=v,u
        A,B,D=dot(u,u),dot(u,v),dot(v,v)
        t=(2*B+A)//(2*A)
        if t==0:
            break
        v=sub(v,mul(t,u))
    assert 2*abs(B)<=A<=D and A*D-B*B==det
    return u,v,(A,B,D)

def square_directions(u,v,det,H):
    u,v,(A,B,D)=reduced(u,v,det)
    count=0
    hits=[]
    for j in range(isqrt(A*H*H//det)+1):
        r=isqrt(A*H*H-det*j*j)
        low=(-r-B*j+A-1)//A
        high=(r-B*j)//A
        if j==0:
            low=max(low,1)
        for i in range(low,high+1):
            count+=1
            t=A*i*i+2*B*i*j+D*j*j
            n=isqrt(t)
            if n*n==t:
                hits.append((n,sub(mul(i,u),mul(-j,v))))
    return count,hits

def full_plane(a,b,c,H):
    C=a*a+b*b+c*c
    r=pow(a,-1,b) if b>1 else 0
    s=(1-a*r)//b
    assert a*r+b*s==1
    return square_directions((b,-a,0),(-c*r,-c*s,1),C,H)

def chart(a,b,c,H):
    C=a*a+b*b+c*c
    return square_directions((c,0,-a),(0,c,-b),c*c*C,H)

def cornacchia(N):
    o,r=N,pow(2,(N-1)//4,N)
    assert (r*r+1)%N==0
    while r*r>N:
        o,r=r,o%r
    t=isqrt(N-r*r)
    assert r*r+t*t==N and gcd(r,t)==1
    return r,t

def lift(a,b,c,x,y,z):
    C=a*a+b*b+c*c
    assert x*x+y*y==C*z*z and z>0
    d=C*z-a*x-b*y
    w=(c*(x-a*z),c*(y-b*z),d-c*c*z)
    assert d>0 and dot(w,(a,b,c))==0 and dot(w,w)==d*d
    return d,w

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
assert rem==0 and C.bit_length()==832
a,b=cornacchia(C-c*c)
assert chart(a,b,c,2**223)==(760111,[])
assert full_plane(a,b,c,2**218)==(1759211,[])

d,w=lift(2,1,6,5,4,1)
assert (d,w)==(27,(18,18,-9))
assert any(n==d and v in (w,mul(-1,w))
           for n,v in chart(2,1,6,d)[1])
assert any(n==3 for n,v in full_plane(2,1,6,3)[1])
assert not full_plane(11,6,2,128)[1] and 161%49==14

p=1048583
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
s=p**13
a0,b0=64584252276808840355712564329235526747142158231,83560
core=a0*a0+b0*b0
M=s*s*core
P=M-c*c
assert M.bit_length()==P.bit_length()==832 and isqrt(M)**2!=M
assert M%1920==C%1920==449 and P%8==5
assert gcd(M,c*441*39929)==1 and gcd(a0,b0)==1 and core%p!=0
assert M==(s*a0)**2+(s*b0)**2 and s>2**212
x,y=cornacchia(P)
assert x*x+y*y+c*c==M

bound=100000
sv=bytearray(b"\1")*(bound+1)
sv[:2]=b"\0\0"
for t in range(2,isqrt(bound)+1):
    if sv[t]:
        sv[t*t::t]=b"\0"*((bound-t*t)//t+1)
rad=prod(t for t in range(2,bound+1) if sv[t])
assert gcd(C,rad)==gcd(M,rad)==1
print("literal lattice exclusions and matched-size control passed")
