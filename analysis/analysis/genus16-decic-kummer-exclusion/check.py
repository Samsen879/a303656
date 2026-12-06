from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from math import comb, prod

def mul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z[i+j]+=x*y
    return z

def trim(a,p):
    a=[x%p for x in a]
    while a and a[-1]==0:
        a.pop()
    return a

def rem(a,b,p):
    a=trim(a,p)
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        i=len(a)-len(b)
        u=a[-1]*inv
        for j,x in enumerate(b):
            a[i+j]-=u*x
        a=trim(a,p)
    return a

def red(a,b,p):
    return (rem(a,b,p)+[0]*len(b))[:len(b)-1]

def power(a,n,b,p):
    v=[1]
    while n:
        if n&1:v=rem(mul(v,a),b,p)
        a=rem(mul(a,a),b,p)
        n//=2
    return v

def gcd(a,b,p):
    a,b=trim(a,p),trim(b,p)
    while b:a,b=b,rem(a,b,p)
    return a

def degrees(f,p):
    f=trim(f,p); x=[0,1]; d=[]
    for j in range(1,len(f)):
        x=power(x,p,f,p)
        w=x+[0]*max(0,2-len(x))
        w[1]-=1
        m=len(gcd(f,w,p))-1-sum(i for i in d if j%i==0)
        assert m>=0 and m%j==0
        d += [j]*(m//j)
    assert sum(d)==len(f)-1
    return d

def bits(a):
    return sum((x&1)<<i for i,x in enumerate(a))

def decoder(cols):
    b={}
    for i,x in enumerate(cols):
        v=1<<i
        while x and x.bit_length() in b:
            y,w=b[x.bit_length()]
            x^=y; v^=w
        if x:b[x.bit_length()]=x,v
    def solve(x):
        v=0
        while x:
            if x.bit_length() not in b:return None
            y,w=b[x.bit_length()]
            x^=y; v^=w
        return v
    return solve

def engine(f):
    n=len(f)-1
    sq=[bits(rem([0]*(2*i)+[1],f,2)) for i in range(n)]
    inv=decoder(sq)
    @lru_cache(None)
    def root(mask):
        h=inv(mask)
        assert h is not None
        return [h>>i&1 for i in range(n)]
    def forced(mask,p=4):
        w=root(mask)
        return red(mul(w,w),f,p)
    @lru_cache(None)
    def as_solver(mask):
        w=root(mask)
        return decoder([s^bits(rem([0]*i+w,f,2)) for i,s in enumerate(sq)])
    def square(a,p):
        a=red(a,f,p); mask=bits(a)
        diff=[x-y for x,y in zip(a,forced(mask,p))]
        return (not any(x%4 for x in diff)
                and (p==4 or as_solver(mask)(bits([x//4 for x in diff])) is not None))
    return forced,square

t=5**10
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
g=[sum(comb(j,i)*G[j]*t**(j-i) for j in range(i,28)) for i in range(28)]
J=[1262378016842056331057095518900,11537212789122740103355209,
   96681450538372321944,73537484158587515568781932781316410294422,
   1112708390335816053880288912559075518,3232120046333129426631037033169,
   5381284837157576560703925766973939987866125002085904]
assert degrees(G,2)==[8,19] and degrees(G,5)==[10,17]
assert degrees(J,73)==[6]
C,r=divmod(g[0],441*39929)
assert not r and C.bit_length()==832
F=mul(J,g); F0=F[0]; k=-F0//4; j0=J[0]//4
assert F0%32==20 and J[0]%8==4 and bits(J)==34
f8=next_f=power([0,1],256,g,2)
f8=gcd(g,[x^(i==1) for i,x in enumerate((next_f+[0,0])[:max(2,len(next_f))])],2)
assert len(f8)==9
forced,square=engine(g)

def val(f,x):
    v=0
    for u in reversed(f):v=x*v+u
    return v

assert val(J,12)%32==0 and val([i*J[i] for i in range(1,7)],12)%2
assert [x%8 for x in J]==[4,1,0,6,6,1,0] and J[-1]%128==16
assert all(val(F,16*a)%32==4 for a in (1,3,5,7))

def table(n,e):
    rows=[]
    for b in range(1,1<<(n+1)):
        w=forced(b<<e)
        if any(w[:e]) or any(w[n+1+e:]):continue
        a=tuple(-v%4 for v in w[e:n+1+e])
        assert a[0]!=1
        if a[0]==0:rows.append(a)
    assert all(rem(a,f8,2) for a in rows)
    return rows

def ends(a):
    ii=[i for i,x in enumerate(a) if x&1]
    return ii[0],ii[-1]

def translated(n,e):
    count=0
    for c in (0,1):
        for v in product(range(4),repeat=n):
            a=(c,*v)
            if not bits(a):continue
            assert not square([0]*e+[-j0*x for x in mul(J,a)],4)
            count+=1
    return count

def cubic(a):
    for u,w,z in [([1,3,2,1],[1,2,2],[1,0,0]),
                  ([3,0,1,1],[0,3,2],[2,3,2])]:
        assert degrees(u,2)==[3] and not rem(a,u,4)
        b=red([0]+[-v for v in F],u,4)
        f,s=engine(u)
        assert b==w and f(bits(b))==z and not s(b,4)

def syn(f,r):
    a=[0]*(len(f)-1)
    for i in range(len(a)-1,-1,-1):
        a[i]=(f[i+1]+(r*a[i+1] if i+1<len(a) else 0))%8
    assert (f[0]+r*a[0])%8==0
    return a

ell=mul(syn(J,4),g)
far=mul(syn(J[::-1],0),g[::-1])

def parts(a,m):
    u=[0]*m+[1]; h=[x%2 for x in a[m:]]
    lift=decoder([bits([0]*i+h) for i in range(m)]
                 +[1<<i for i in range(m,len(a))])
    for k in (2,4):
        diff=[x-y for x,y in zip(a,mul(u,h))]
        assert all(x%k==0 for x in diff)
        b=lift(bits([x//k for x in diff]))
        assert b is not None
        u=[x+k*(b>>i&1) for i,x in enumerate(u[:-1])]+[1]
        h=[x+k*(b>>(i+m)&1) for i,x in enumerate(h)]
    assert [x%8 for x in mul(u,h)]==list(a)
    return u,h

@lru_cache(None)
def signs(n):
    return [(w,(-1)**sum(w[i]>w[j] for i in range(n) for j in range(i+1,n)))
            for w in permutations(range(n))]

def norm(f,u):
    n=len(u)-1; rows=[red([0]*i+f,u,8) for i in range(n)]
    return sum(s*prod(rows[i][w[i]] for i in range(n)) for w,s in signs(n))%8

extra8=tuple(map(int,"003133131"))
rows8=table(8,1)
assert len(rows8)==16 and translated(2,1)==28
cubic(extra8)
for c in (4,0):
    count=Counter()
    for a4 in rows8:
        for h in range(256):
            a=(c,*(x+4*(h>>(i-1)&1) for i,x in enumerate(a4) if i))
            if not square([0]+[k*x for x in a],8):continue
            m,M=ends(a)
            if m==1:
                assert a[1] in (3,7)
                count["near single"]+=1
            elif M==7:
                assert a[7] in (3,7) and a[8]%4==a[6]%2==0
                count["far single"]+=1
            elif (m,M)==(2,8):
                assert a4==extra8
                count["cubic"]+=1
            else:
                assert (m,M) in ((3,3),(3,5),(5,5)) and not any(a4[:m])
                count[m,M,"input"]+=1
                if c==4 and (1+3*a[1])%8!=1:continue
                u,v=parts(a,m)
                R=(-1)**m*ell[0]*norm(ell,u)*v[0]*pow(val(v,4),-1,8)%8
                assert R in (3,7)
                count[m,M,R]+=1
                if R==7: # replay old far table for audit only
                    u,v=parts(a[::-1],8-M)
                    assert 5*norm(far,u)*pow(v[0],-1,8)%8==7
                    count[m,M,"far audit"]+=1
    assert [count[x] for x in ("near single","far single","cubic")]==[512,256,64]
    for m,M in ((3,3),(3,5),(5,5)):
        assert count[m,M,"input"]==64
        assert count[m,M,3]==count[m,M,7]==count[m,M,"far audit"]==(16 if c==4 else 32)
    print("r8",c,dict(count))

extra9=(0,*extra8)
rows9=table(9,0)
assert {a for a in rows9 if a[1]==0}=={(0,*a) for a in rows8}
assert translated(3,0)==120
n=Counter()
for a in rows9:
    m,M=ends(a)
    if m%2==0 and not any(a[:m]):n["even norm"]+=1
    elif m==1 and a[1]==3:n["near single"]+=1
    else:
        assert a==extra9
        cubic(a)
        n["cubic"]+=1
assert n=={"even norm":15,"near single":2,"cubic":1}
print("r9",dict(n))

extras={tuple(map(int,x)) for x in ("00313313100","00330220011","00003133131")}
assert translated(4,1)==496
n=Counter()
for a in table(10,1):
    m,M=ends(a)
    if m==1:
        assert a[1]==3
        n["near single"]+=1
    elif M==9:
        assert a[9]==3 and a[10]==0 and a[8]%2==0
        n["far single"]+=1
    elif a in extras:
        cubic(a)
        n["cubic"]+=1
    else:
        assert m%2 and not any(a[:m])
        n["odd norm"]+=1
assert n=={"near single":16,"far single":8,"cubic":3,"odd norm":7}
print("r10",dict(n))

def sq2(x):
    v=(x&-x).bit_length()-1
    return v%2==0 and (x>>v)%8==1

q=[1024,0,0,3,0,0,0,0,80]
assert square([0]+[k*x for x in q],8)
assert sq2(-F0*12*val(q,12)) and sq2(-F0*(-16)*val(q[::-1],-16))
u,v=parts(tuple(x%8 for x in q),3)
assert -ell[0]*norm(ell,u)*v[0]*pow(val(v,4),-1,8)%8==7
q=[16,8,4,3,1,3,3,1,3,1]
assert square([-x for x in q],8) and sq2(-val(q,12))
assert sq2(-sum(x*(-1)**i*16**(9-i) for i,x in enumerate(q)))
print("native controls passed")
