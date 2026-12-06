from math import gcd, isqrt

Z,I=(0,0),(1,0)
def add(a,b,n): return (a[0]+b[0])%n,(a[1]+b[1])%n
def sub(a,b,n): return (a[0]-b[0])%n,(a[1]-b[1])%n
def mul(a,b,n): return (a[0]*b[0]-a[1]*b[1])%n,(a[0]*b[1]+a[1]*b[0])%n
def norm(z): return sum(x*x for x in z)
def inv(z,n):
    k=pow(norm(z),-1,n)
    return z[0]*k%n,-z[1]*k%n
def ev(f,t,n):
    z=Z
    for c in reversed(f):
        z=add(mul(z,t,n),c,n)
    return z
def clean(f):
    while f and f[-1]==Z:
        f.pop()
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

def prodp(L,n):
    while len(L)>1:
        L=[pmul(L[i],L[i+1],n) if i+1<len(L) else L[i]
           for i in range(0,len(L),2)]
    return L[0]

def power(a,j,n):
    z=[I]
    for _ in range(j):
        z=pmul(z,a,n)
    return z

def exact_div(a,b):
    a=a[:]
    q=[0]*(len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]
        q[k]=c
        for j,x in enumerate(b):
            a[k+j]-=c*x
        assert a.pop()==0
    assert not any(a)
    return q

phi={}
for g in range(1,16,2):
    f=[1]+[0]*(g-1)+[1]
    for d,P in phi.items():
        if g%d==0:
            f=exact_div(f,P)
    phi[g]=f

def factors(M,n):
    a,b,c,d=M
    out=[]
    for r in range(1,16,2):
        for j in range(8):
            g=gcd(r,j)
            u,k=r//g,j//g
            U=power([b,a],2*u,n)
            V=[Z]*(4*k)+power([d,c],2*u,n)
            J=phi[g]
            w=len(J)-1
            P=[]
            for i,t in enumerate(J):
                if t:
                    B=pmul(power(U,i,n),power(V,w-i,n),n)
                    P.extend([Z]*max(0,len(B)-len(P)))
                    for l,x in enumerate(B):
                        P[l]=add(P[l],(t*x[0],t*x[1]),n)
            out.append(clean(P))
    return out

def unit_gcd(A,B,n):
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

normals=[(1,a,b) for a in (1,-1) for b in (1,-1)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def legal(v): return [h for h in normals if dot(v,h)%3==0]

def reflect(v,h):
    a,r=divmod(dot(v,h),3)
    assert r==0
    w=tuple(x-2*a*y for x,y in zip(v,h))
    assert norm(w)==norm(v)
    return w

def mat(h):
    _,a,b=h
    return ((-1,0),(b,b*a),(b,-b*a),I)

def mm(A,B,n):
    return tuple(add(mul(A[2*i],B[j],n),mul(A[2*i+1],B[2+j],n),n)
                 for i in range(2) for j in range(2))

def at(M,t,n):
    a,b,c,d=M
    return mul(add(mul(a,t,n),b,n),inv(add(mul(c,t,n),d,n),n),n)

def chart(v,n):
    return mul(v[:2],(pow(v[2],-1,n),0),n)

def paths(v):
    n=norm(v)
    t=chart(v,n)
    out=[]
    hs=legal(v)
    assert len(hs)==2
    for h in hs:
        w=reflect(v,h)
        k,=[j for j in legal(w) if j!=h]
        u=reflect(w,k)
        assert at(mat(h),t,n)==chart(w,n)
        M=mm(mat(k),mat(h),n)
        assert at(M,t,n)==chart(u,n)
        G=prodp(factors(M,n),n)
        out.append((h,k,G,gcd(n,*ev(G,t,n))))
    return out

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832 and C%6==5
D=C-2370**2
a,b=D,pow(2,(D-1)//4,D)
assert (b*b+1)%D==0
while b*b>D:
    a,b=b,a%b
v=(b,isqrt(D-b*b),2370)
assert norm(v)==C and v[2]%3==0 and v[2]%9!=0
h=(1,-1,1)
vm=(v[0],v[1],-v[2])
assert set(legal(reflect(v,h))).intersection(legal(reflect(vm,h)))=={h}

a,b=paths(v)
assert (a[:2],b[:2])==(((1,-1,1),(1,1,1)),((1,-1,-1),(1,-1,1)))
for h,k,G,d in (a,b):
    assert len(G)==1797 and d==1 and gcd(norm(G[-1]),C)==1
    derivative=[(i*x%C,i*y%C) for i,(x,y) in enumerate(G)][1:]
    assert unit_gcd(G,derivative,C)==1796
assert unit_gcd(a[2],b[2],C)==1797
print("literal",1796,1796,1797,a[3],b[3])

w=(40,82,75)
assert norm(w)==13949==50**2+107**2
assert [a[3] for a in paths(w)]==[1073,13949]
assert 1073==28**2+17**2
assert norm((1,4,12))==161==7*23
assert [a[3] for a in paths((1,4,12))]==[1,1]
print("controls",[1073,13949],[1,1])
