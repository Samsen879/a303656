from math import comb,gcd,isqrt
from hashlib import sha256

def mul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            z[i+j]+=u*v
    return z

def trim(a,m):
    a=[v%m for v in a]
    while a and not a[-1]:
        a.pop()
    return a

def remainder(a,b,m):
    a=trim(a,m)
    inv=pow(b[-1],-1,m)
    while len(a)>=len(b):
        k=len(a)-len(b)
        q=a[-1]*inv%m
        for i,v in enumerate(b):
            a[k+i]-=q*v
        a=trim(a,m)
    return a

def prime_gcd(a,b,p):
    a,b=trim(a,p),trim(b,p)
    while b:
        a,b=b,remainder(a,b,p)
    return len(a)-1

def power(a,n,b,p):
    x=[1]
    while n:
        if n&1:
            x=remainder(mul(x,a),b,p)
        a=remainder(mul(a,a),b,p)
        n//=2
    return x

def degrees(f,p):
    f=trim(f,p)
    assert prime_gcd(f,[i*v for i,v in enumerate(f) if i],p)==0
    x=[0,1]
    out=[]
    for k in range(1,len(f)):
        x=power(x,p,f,p)
        y=x+[0]*max(0,2-len(x))
        y[1]-=1
        n=prime_gcd(f,y,p)-sum(j for j in out if k%j==0)
        assert n>=0 and n%k==0
        out.extend([k]*(n//k))
    assert sum(out)==len(f)-1
    return out

def norm_mod4(a,f):
    n=len(f)-1
    assert f[-1]==1
    cols=[remainder([0]*j+a,f,4) for j in range(n)]
    # Transposing the multiplication matrix preserves its determinant.
    A=[c+[0]*(n-len(c)) for c in cols]
    value=1
    for j in range(n):
        i=next(i for i in range(j,n) if A[i][j]&1)
        if i!=j:
            A[i],A[j]=A[j],A[i]
            value=-value
        u=A[j][j]
        value=value*u%4
        for i in range(j+1,n):
            v=A[i][j]*pow(u,-1,4)%4
            for k in range(j,n):
                A[i][k]=(A[i][k]-v*A[j][k])%4
    return value

t=5**10
A=3**540-3**113+7986363
G=[A]+[0]*26+[1]
G[20]=-1
g=[sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28)) for i in range(28)]
C,r=divmod(g[0],441*39929)
assert r==0 and C.bit_length()==832 and g[0]%8==1
J=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
assert sha256(','.join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a")
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
assert [sum(f[i] if i<len(f) else 0 for f in
        (mul(U,U),mul(V,V),[0]+mul(W,W),[0]+mul(Z,Z)))
        for i in range(7)]==J
assert isqrt(J[-1])**2==J[-1]
assert degrees(G,2)==[8,19] and degrees(G,5)==[10,17]
assert J[-1]%73 and degrees(J,73)==[6]
assert J[0]%2==0 and J[1]%2==1
assert norm_mod4(J,g)==3
h=[0]+[-v for v in mul(g,J)]
assert h[-1]%11 and prime_gcd(h,[i*v for i,v in enumerate(h) if i],11)==0

# Two actual genus-one norm representations, with opposing torsion tests.
for Jc,Pc,Qc,want in (([2,0,1],[1,1],[1],3),([4,0,1],[2,1],[0],1)):
    F=mul([1,1],Jc)
    pc,qc=mul(Pc,Pc),mul(Qc,Qc)
    assert F==[(pc[i] if i<len(pc) else 0)+(qc[i] if i<len(qc) else 0)
               +(i==3) for i in range(4)]
    assert norm_mod4(Jc,[1,1])==want
    h=[0]+[-v for v in F]
    assert prime_gcd(h,[i*v for i,v in enumerate(h) if i],11)==0
print("Literal corestriction determinant = 3 mod 4; J has a simple Q2 root.")
print("Both genus-one positive norm controls pass; their torsion tests differ.")
