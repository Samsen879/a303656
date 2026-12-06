from math import gcd, isqrt

ZERO, ONE = (0,0), (1,0)

def sub(a,b,n):
    return (a[0]-b[0])%n,(a[1]-b[1])%n

def mul(a,b,n):
    x,y=a
    u,v=b
    return (x*u-y*v)%n,(x*v+y*u)%n

def pw(a,e,n):
    z=ONE
    while e:
        if e&1:
            z=mul(z,a,n)
        a=mul(a,a,n)
        e//=2
    return z

def norm(a): return sum(x*x for x in a)
def sat(n,g): return gcd(n,pow(g,n.bit_length(),n))

def pmul(a,b,n):
    if not a or not b:
        return []
    L=len(a)+len(b)-1
    k=(2*n.bit_length()+min(len(a),len(b)).bit_length()+7)//8
    def pack(s,i):
        return int.from_bytes(b''.join((v[i]%n).to_bytes(k,'little')
                                      for v in s),'little')
    x,y=pack(a,0),pack(a,1)
    u,v=pack(b,0),pack(b,1)
    A=(x*u).to_bytes(k*L,'little')
    B=(y*v).to_bytes(k*L,'little')
    C=(x*v).to_bytes(k*L,'little')
    D=(y*u).to_bytes(k*L,'little')
    def lane(a,i):
        return int.from_bytes(a[i:i+k],'little')
    return [((lane(A,i)-lane(B,i))%n,(lane(C,i)+lane(D,i))%n)
            for i in range(0,k*L,k)]

def remainder(f,g,n):
    assert g[-1]==ONE
    k=len(f)-len(g)+1
    if k<=0:
        return f
    inv=[ONE]
    while len(inv)<k:
        d=min(2*len(inv),k)
        u=pmul(g[::-1][:d],inv,n)[:d]
        u=[sub((2,0) if i==0 else ZERO,x,n) for i,x in enumerate(u)]
        inv=(pmul(inv,u,n)+[ZERO]*d)[:d]
    q=pmul(f[::-1][:k],inv,n)[:k][::-1]
    return [sub(x,y,n) for x,y in zip(f,pmul(q,g,n))][:len(g)-1]

def tree(points,n):
    if len(points)==1:
        return [sub(ZERO,points[0],n),ONE],None,None
    k=len(points)//2
    L,R=tree(points[:k],n),tree(points[k:],n)
    return pmul(L[0],R[0],n),L,R

def evaluations(f,T,n):
    g,L,R=T
    r=remainder(f,g,n)
    if L is None:
        yield r[0] if r else ZERO
    else:
        yield from evaluations(r,L,n)
        yield from evaluations(r,R,n)

def captured(n,A,B):
    f=tree(A,n)[0]
    g=ONE
    for v in evaluations(f,tree(B,n),n):
        g=mul(g,v,n)
    return sat(n,gcd(n,*g))

def seq(n,z,w,k):
    assert (norm(z)+1)%n==(norm(w)+1)%n==0
    a,b=(sub(ZERO,mul(s,s,n),n) for s in (z,w))
    def terms(v,step):
        out=[]
        for _ in range(k):
            out.append(v)
            v=mul(v,step,n)
        return out
    return terms(a,mul(a,a,n)),terms(ONE,mul(b,b,n))

def extract(n,A,B,z,w):
    D=captured(n,A,B)
    if D==1:
        return None
    i=j=0
    while len(A)>1 or len(B)>1:
        axis=len(A)>=len(B)
        V=A if axis else B
        k=len(V)//2
        d=captured(D,V[:k],B) if axis else captured(D,A,V[:k])
        if d>1:
            D=d
        if axis:
            if d>1:
                A=A[:k]
            else:
                A=A[k:]
                i+=k
        else:
            if d>1:
                B=B[:k]
            else:
                B=B[k:]
                j+=k
    x,y=mul(pw(z,2*i+1,D),pw((w[0],-w[1]),2*j,D),D)
    g=gcd(D,y)
    assert sat(D,g)==D and (x*x+1)%g==0
    while (x*x+1)%D:
        x=(x-(x*x+1)*pow(2*x,-1,D))%D
    return i,j,D,x,g

def projections(v):
    C=norm(v)
    vec,out=[v],[]
    for h in ((1,-1,1),(1,-1,-1)):
        q,r=divmod(sum(a*b for a,b in zip(v,h)),3)
        assert r==0
        vec.append(tuple(x-2*q*b for x,b in zip(v,h)))
    for w in vec:
        assert norm(w)==C
        for i,d in enumerate(w):
            if gcd(C,d)==1:
                out.append(tuple(x*pow(d,-1,C)%C
                                 for j,x in enumerate(w) if i!=j))
    assert all((norm(z)+1)%C==0 for z in out)
    return out

def crt(a,m,b,q):
    return a+m*((b-a)*pow(m,-1,q)%q)

def pairlift(z,p):
    x,y=z
    assert (norm(z)+1)%p==0 and x%p
    return (x-p*((norm(z)+1)//p)*pow(2*x,-1,p))%(p*p),y

P,U=projections((1,4,24)),projections((1,4,12))
p=593
D=p*p*161
z,w=(tuple(crt(x,p*p,y,161) for x,y in zip(pairlift(a,p),b))
     for a,b in ((P[3],U[0]),(P[4],U[1])))
A,B=seq(D,z,w,8)
for x in (A[0],B[1]):
    assert pw(x,8,p)!=ONE and pw(x,8*37,p)==ONE
assert [(i,j) for i,u in enumerate(A) for j,v in enumerate(B)
        if gcd(D,*sub(u,v,D))>1]==[(5,6)]
hit=extract(D,A,B,z,w)
assert hit==(5,6,351649,123267,593)
assert p*p==465**2+368**2 and (hit[3]**2+1)%(p*p)==0
assert any((hit[3]*465+s*368)%(p*p)==0 for s in (1,-1))
assert D//hit[2]==161==7*23 and 161%49!=0
print("mixed control",hit)

N=3**540+5**270+7986363-3**113-5**200
C,rem=divmod(N,441*39929)
assert rem==0 and C.bit_length()==832
D=C-2370**2
a,b=D,pow(2,(D-1)//4,D)
assert (b*b+1)%D==0
while b*b>D:
    a,b=b,a%b
v=(b,isqrt(D-b*b),2370)
assert norm(v)==C
seeds=projections(v)
assert len(seeds)==9
A,B=seq(C,seeds[0],seeds[3],8)
assert captured(C,A,B)==1
print("literal reflected pair, 8x8, saturated gcd = 1")
