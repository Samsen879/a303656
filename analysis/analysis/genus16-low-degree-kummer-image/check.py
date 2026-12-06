from hashlib import sha256
from itertools import product
from math import comb

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def rem(a,f,m):
    n=len(f)-1
    a=[x%m for x in a]+[0]*max(0,n-len(a))
    inv=pow(f[-1],-1,m)
    for i in range(len(a)-1,n-1,-1):
        q=a[i]*inv%m
        for j,x in enumerate(f[:-1]):
            a[i-n+j]=(a[i-n+j]-q*x)%m
    return a[:n]

def val(f,x):
    y=0
    for a in reversed(f):
        y=y*x+a
    return y

def pack(a):
    return sum((v&1)<<i for i,v in enumerate(a))

def linear(cols,rhs):
    basis={}
    tag=0
    for i,v in enumerate(cols):
        u=1<<i
        while v and v.bit_length() in basis:
            w,z=basis[v.bit_length()]
            v^=w
            u^=z
        if v:
            basis[v.bit_length()]=v,u
    while rhs:
        if rhs.bit_length() not in basis:
            return None
        v,z=basis[rhs.bit_length()]
        rhs^=v
        tag^=z
    return tag,len(basis)

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
g=[sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
   for i in range(28)]
C,remainder=divmod(g[0],441*39929)
assert remainder==0 and C.bit_length()==832

# Same fixed J in powers of d=X-t.
J=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
F0=g[0]*J[0]
assert F0%32==20
assert [x%8 for x in J]==[4,1,0,6,6,1,0]
assert J[-1]%128==16 and g[-2]==27*t
assert val(J,12)%32==0
assert val([i*J[i] for i in range(1,7)],12)%2
ji=[2**(20-4*i)*c for i,c in enumerate(J[:6])]+[J[6]//16]
assert [x%8 for x in ji]==[0,0,0,0,0,1,1]

base=[[0]*i+[1] for i in range(27)]
sq=[pack(rem(mul(f,f),g,2)) for f in base]
assert linear(sq,0)==(0,27)

def square_unit(f):
    f=rem(f,g,8)
    q,rank=linear(sq,pack(f))
    assert rank==27
    w=[q>>i&1 for i in range(27)]
    diff=[x-y for x,y in zip(rem(mul(w,w),g,8),f)]
    if any(c%4 for c in diff):
        return False
    cols=[a^pack(rem(mul(w,e),g,2)) for a,e in zip(sq,base)]
    return linear(cols,pack([c//4 for c in diff])) is not None

assert not square_unit([0,-F0//4])
for r in (1,2,3):
    for e in (0,2,4):  # e=4 represents every even valuation >=4.
        actual,expected=set(),set()
        for z in (1,3,5,7):
            c=2**e*z%8
            factor=(-F0//4 if r==2 else -1)*pow(z,-1,8)
            for u in product(range(8),repeat=r):
                if not any(x&1 for x in (c,)+u):
                    continue
                f=[factor*x for x in (c,)+u]
                if square_unit(([0] if r==2 else [])+f):
                    actual.add((z,u))
            if r==2 and e:
                expected.add((z,(3*z%8,4 if e==2 else 0)))
            if r==3 and e:
                for a in (0,4):
                    expected.add((z,((4-a if e==2 else a),-z%8,a)))
        assert actual==expected
        print("degree",r,"constant valuation class",e,"survivors",len(actual))
