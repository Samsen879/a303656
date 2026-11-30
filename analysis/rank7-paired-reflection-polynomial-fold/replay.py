from math import comb, gcd, isqrt

ZERO, ONE = (0,0), (1,0)

def add(a,b,n):
    return (a[0]+b[0])%n,(a[1]+b[1])%n

def sub(a,b,n):
    return (a[0]-b[0])%n,(a[1]-b[1])%n

def mul(a,b,n):
    return (a[0]*b[0]-a[1]*b[1])%n,(a[0]*b[1]+a[1]*b[0])%n

def norm(z):
    return sum(x*x for x in z)

def inv(z,n):
    a=pow(norm(z),-1,n)
    return z[0]*a%n,-z[1]*a%n

def powers(z,k,n):
    a=[ONE]
    for _ in range(k):
        a.append(mul(a[-1],z,n))
    return a

def ev(a,t,n):
    z=ZERO
    for c in reversed(a):
        z=add(mul(z,t,n),c,n)
    return z

def cell(a,j,n):
    A,B=powers((-1,1),2*a,n),powers((1,1),2*a,n)
    f=[ZERO]*(2*a+4*j+1)
    for i in range(2*a+1):
        c=comb(2*a,i)
        f[i]=add(f[i],tuple(c*x for x in A[2*a-i]),n)
        f[i+4*j]=add(f[i+4*j],tuple(c*x for x in B[i]),n)
    return f

def pmul(a,b,n):
    length=len(a)+len(b)-1
    k=(2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def pack(s,i):
        return int.from_bytes(b''.join(v[i].to_bytes(k,'little')
                                      for v in s),'little')
    x,y=pack(a,0),pack(a,1)
    u,v=pack(b,0),pack(b,1)
    A,B,C,D=[w.to_bytes(k*length,'little') for w in (x*u,y*v,x*v,y*u)]
    def get(buf,i):
        return int.from_bytes(buf[i:i+k],'little')
    return [((get(A,i)-get(B,i))%n,(get(C,i)+get(D,i))%n)
            for i in range(0,k*length,k)]

def product(polys,n):
    while len(polys)>1:
        polys=[pmul(polys[j],polys[j+1],n) if j+1<len(polys) else polys[j]
               for j in range(0,len(polys),2)]
    return polys[0]

def clean(a):
    while a and a[-1]==ZERO:
        a.pop()
    return a

def unit_euclid(A,B,n):
    A,B=clean(A[:]),clean(B[:])
    steps=0
    while B:
        assert gcd(norm(B[-1]),n)==1
        u=inv(B[-1],n)
        while len(A)>=len(B):
            c=mul(A[-1],u,n)
            k=len(A)-len(B)
            for j,x in enumerate(B):
                A[k+j]=sub(A[k+j],mul(c,x,n),n)
            clean(A)
        A,B=B,A
        steps+=1
    assert len(A)==1 and gcd(norm(A[0]),n)==1
    return steps

def parameter(v):
    n=norm(v)
    x,y,z=v
    t=mul((x,y),(pow(z,-1,n),0),n)
    assert norm(t)%n==n-1
    for s in (1,-1):
        q,rem=divmod(x-y+s*z,3)
        assert rem==0
        X,Y,Z=x-2*q,y+2*q,z-2*s*q
        assert norm((X,Y,Z))==n
        u=mul((X,Y),(pow(Z,-1,n),0),n)
        num=add(t,(-s,s),n)
        den=add(ONE,mul((s,s),t,n),n)
        assert u==mul(sub(ZERO,num,n),inv(den,n),n)
    return t

def support(G,v):
    n=norm(v)
    t=parameter(v)
    s=mul(t,t,n)
    E,O=ev(G[::2],s,n),ev(G[1::2],s,n)
    H=sub(mul(E,E,n),mul(s,mul(O,O,n),n),n)
    Fp,Fm=ev(G,t,n),ev(G,sub(ZERO,t,n),n)
    assert H==mul(Fp,Fm,n)
    return gcd(n,*Fp),gcd(n,*Fm),gcd(n,*H)

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832 and C%6==5
G=product([cell(2*i+1,j,C) for i in range(8) for j in range(8)],C)
assert len(G)==1921
assert unit_euclid(G[::2],G[1::2],C)==960

D=C-2370**2
a,b=D,pow(2,(D-1)//4,D)
assert (b*b+1)%D==0
while b*b>D:
    a,b=b,a%b
v=(b,isqrt(D-b*b),2370)
assert norm(v)==C
assert support(G,v)==(1,1,1)
print("literal",len(G)-1,960,(1,1,1))

v=(1,4,24)
n=norm(v)
assert n==593==8**2+23**2
assert support(cell(7,2,n),v)==(593,1,593)

v=(40,82,75)
n=norm(v)
assert n==37*13*29 and 37==1**2+6**2
assert support(cell(3,1,n),v)==(37,37,37)
print("controls",(593,1,593),(37,37,37))
