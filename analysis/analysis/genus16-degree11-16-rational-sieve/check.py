from collections import Counter
from functools import lru_cache
from math import comb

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
        if a[0] in (0,1):rows.append(a)
    return rows

def ends(a):
    ii=[i for i,x in enumerate(a) if x&1]
    return ii[0],ii[-1]

def syn(f,r):
    a=[0]*(len(f)-1)
    for i in range(len(a)-1,-1,-1):
        a[i]=(f[i+1]+(r*a[i+1] if i+1<len(a) else 0))%8
    assert (f[0]+r*a[0])%8==0
    return a

ell=mul(syn(J,4),g)
far=mul(syn(J[::-1],0),g[::-1])

cubics=([1,3,2,1],[3,0,1,1])
def basic(a,r):
    m,M=ends(a)
    if any(not rem(a,u,4) for u in cubics):return 'cubic'
    if m==1 and a[1]==3:return 'near single'
    if m%2!=r%2 and not any(a[:m]) and m>0:return 'near parity'
    if M==r-1 and a[M]==3 and a[r]==0 and not a[r-2]%2:return 'far single'
    return 'remaining'

def fac2(a):
    a=trim(a,2); n=len(a)-1
    out=[]
    for d in range(1,n//2+1):
        if 2*d>len(a)-1:break
        for m in range(1<<d):
            f=[m>>i&1 for i in range(d)]+[1]
            while len(a)>d and not rem(a,f,2):
                a=div2(a,f)
                out.append(tuple(f))
    if len(a)>1:out.append(tuple(a))
    return Counter(out)
def div2(a,b):
    a=trim(a,2); q=[0]*(len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b); q[i]=1
        for j,x in enumerate(b):
            a[i+j]^=x
        a=trim(a,2)
    assert not a
    return q
def lift(a,f):
    h=div2(a,f)+[0]*(len(a)-len(f)+1-len(div2(a,f)))
    m=len(f)-1
    solve=decoder([bits([0]*i+h) for i in range(m)]+
                  [bits([0]*i+list(f)) for i in range(len(h))])
    d=[x-y for x,y in zip(a,mul(f,h))]
    assert len(d)==len(a) and not any(x%2 for x in d)
    b=solve(bits([x//2 for x in d]))
    assert b is not None
    u=[x+2*(b>>i&1) for i,x in enumerate(f[:-1])]+[1]
    assert not rem(a,u,4)
    return u

def more(a):
    for f,n in fac2(a).items():
        if n!=1 or f[0]==0:continue
        u=lift(a,f)
        b=red([0]+[-v for v in F],u,4)
        if not bits(b):continue
        f4,s=engine(u)
        if not s(b,4):return tuple(u),b,f4(bits(b))
    return None

def nratio(a,r,shift):
    m=ends(a)[0]
    if m==0:return 1
    u=lift(a,[0]*m+[1])
    # Over Z/4, both H ratios and normalization constants equal 1.
    n=det([red([0]*i+ell,u,4) for i in range(m)])
    return (-1)**(m+r+shift)*n%4

def det(t):
    n=len(t)
    if not n:return 1
    last=sign=1
    for i in range(n-1):
        j=next((j for j in range(i,n) if t[j][i]),None)
        if j is None:return 0
        if j!=i:t[j],t[i]=t[i],t[j];sign=-sign
        p=t[i][i]
        for r in range(i+1,n):
            for c in range(i+1,n):
                t[r][c],rest=divmod(p*t[r][c]-t[r][i]*t[i][c],last)
                assert not rest
            t[r][i]=0
        last=p
    return sign*t[-1][-1]

# Invert the translated multiplier on the whole g algebra mod 4.
def tfast(n):
    e=1-n%2
    modifier=[0]*e+[-j0*v for v in J]
    cols=[red([0]*i+modifier,g,4) for i in range(27)]
    solve=decoder(list(map(bits,cols)))
    for i in range(1,1<<(n+1)):
        a=[i>>j&1 for j in range(n+1)]
        v=red(mul(a,modifier),g,4)
        w=forced(bits(v))
        d=[x-y for x,y in zip(w,v)]
        assert not any(x%2 for x in d)
        b=solve(bits([x//2 for x in d]))
        assert b is not None
        if b>>(n+1):continue
        q=tuple(a[j]+2*(b>>j&1) for j in range(n+1))
        if q[0] in (0,1):yield q


def boundary(a,r):
    A=a[-1]
    if A in (2,3):return 'far eval'
    if r%2 and a[0]==1:return 'near eval'
    if r%2==0 and a[0]==0 and a[1]==2:return 'near odd slope'
    if ends(a)[1]<r:
        m=r-ends(a)[1]; u=lift(a[::-1],[0]*m+[1])
        if det([red([0]*i+far,u,4) for i in range(m)])%4!=a[-1-m]:
            return 'far norm'
    return None

expected_open={"11303011031320110","10222000020220001",
               "10221020221010221","12210003022300011"}
for r,total,translated_count in zip(range(11,17),(39,72,83,155,190,392),(1,1,3,3,7,7)):
    rr=table(r,1-r%2)
    tr=list(tfast(r-6))
    assert len(rr)==total and len(tr)==translated_count
    assert all(rem(a,f8,2) for a in rr+tr)
    assert all(nratio(a,r-6,1)!=1 for a in tr)
    out=set()
    for a in rr:
        if basic(a,r)!='remaining' or nratio(a,r,0)!=1:continue
        if boundary(a,r) or more(a):continue
        out.add(''.join(map(str,a)))
    assert out==(expected_open if r==16 else set())
    print(r,total,translated_count,sorted(out),flush=True)
assert more(tuple(map(int,"103203303012")))[0]==(1,1,2,2,2,1,0,2,1,1)
def rank(cols):
    b={}
    for x in cols:
        while x and x.bit_length() in b:x^=b[x.bit_length()]
        if x:b[x.bit_length()]=x
    return len(b)
for txt in sorted(expected_open):
    a=list(map(int,txt))
    v=red([0]+[k*x for x in a],g,8); mask=bits(v)
    n=27; B=[[0]*i+[1] for i in range(n)]
    sq=[bits(rem([0]*(2*i)+[1],g,2)) for i in range(n)]
    tag=decoder(sq)(mask)
    w=[tag>>i&1 for i in range(n)]
    y=red(mul(w,w),g,8)
    diff=[x-z for x,z in zip(v,y)]
    assert not any(x%4 for x in diff)
    al=[s^bits(rem([0]*i+w,g,2)) for i,s in enumerate(sq)]
    dcols=[1<<(i+1) for i in range(1,17)]
    rhs=bits([x//4 for x in diff])
    b=decoder(al+dcols)(rhs)
    assert b is not None
    count=1<<(16-rank(al+dcols)+rank(al))
    q=[a[i]+(4*(b>>(26+i)&1) if i else 0) for i in range(17)]
    assert square([0]+[k*x for x in q],8)
    assert count==16384
    print("mod 8",txt,count)
