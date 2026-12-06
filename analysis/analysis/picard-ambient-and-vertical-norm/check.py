from hashlib import sha256
from math import comb, gcd

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def add(a,b):
    out=[0]*max(len(a),len(b))
    for f in (a,b):
        for i,x in enumerate(f):
            out[i]+=x
    return out

def der(f):
    return [i*f[i] for i in range(1,len(f))]

def unit_gcd_degree(a,b,m):
    def trim(f):
        f=[x%m for x in f]
        while f and not f[-1]:
            f.pop()
        return f
    a,b=trim(a),trim(b)
    while b:
        inv=pow(b[-1],-1,m)
        while len(a)>=len(b):
            q=a[-1]*inv%m
            off=len(a)-len(b)
            for i,x in enumerate(b):
                a[i+off]-=q*x
            a=trim(a)
        a,b=b,a
    return len(a)-1

def rem(a,f,m):
    n=len(f)-1
    a=a+[0]*max(0,n-len(a))
    for i in range(len(a)-1,n-1,-1):
        q=a[i]%m
        for j,x in enumerate(f[:-1]):
            a[i-n+j]-=q*x
    return [x%m for x in a[:n]]

def vp(n,p):
    assert n
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
g=[sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28))
   for i in range(28)]
C,r=divmod(g[0],441*39929)
assert r==0 and C.bit_length()==832 and gcd(g[0],g[1])==1

# J coefficients in d=X-t.
J=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a"
)
assert gcd(C,J[0]*J[-1]*441*39929)==1
assert all(unit_gcd_degree(f,der(f),C)==0 for f in (G,J))
F=mul(g,J)
H=[0]+[-x for x in F]
for p in (11,19):
    assert H[-1]%p and unit_gcd_degree(H,der(H),p)==0

# Actual bad-prime depth-one reductions.
for p,lead in ((3,2),(7,3)):
    assert vp(F[0],p)%2==0
    assert [p**i*x//p**6%p for i,x in enumerate(H)
            if p**i*x%p**7] == [lead]
    assert all(p**i*x%p**6==0 for i,x in enumerate(H))
    assert p**6*H[6]//p**6%p==lead
    assert pow(lead,(p-1)//2,p)==p-1

a,b=(513794427461381121160503,2254133759375617868422420)
a,b=([x//8**i%8 for i in range(27)] for x in (a,b))
assert rem(add(mul(a,a),mul(b,b)),G,8)==[t%8,7]+[0]*25
assert unit_gcd_degree(G,der(G),2)==0 and g[0]%4==1

# Odd-valuation control: -7/d = 1+d^2 in the cubic field.
assert mul([0,1],[1,0,1])==[0,1,0,1]
assert pow(6,3,7)==6  # d^2+1 is irreducible mod 7.
assert vp(7,7)==1

# Even-valuation control: first descent passes, depth one fails.
bad=[49,5,0,1]
a,b=[4,6,7],[6,7,4]
assert rem(add(mul(a,a),mul(b,b)),bad,8)==[0,7,0]
assert 49+5*7+7**3==427 and vp(427,7)==1
assert pow(5,3,7)==6 and pow((-5)%7,3,7)==1

# Exact positive control.
assert add([49],mul([0,1],mul([1,1],[1,1])))==[49,1,2,1]
print("native checks pass; both ambient-pass negative controls separate")
