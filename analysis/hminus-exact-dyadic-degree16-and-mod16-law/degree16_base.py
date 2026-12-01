"""Independent literal polynomial, square census, and degree-16 sign check."""
from hashlib import sha256
from itertools import accumulate, product
from math import comb
from pathlib import Path

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def add(*p):
    z=[0]*max(map(len,p))
    for a in p:
        for i,v in enumerate(a):
            z[i]+=v
    return z

def shift(a,t):
    return [sum(a[j]*comb(j,i)*t**(j-i) for j in range(i,len(a)))
            for i in range(len(a))]

def rem(p,f,n):
    assert f[-1]==1
    p=list(p)+[0]*max(0,len(f)-1-len(p))
    for j in range(len(p)-len(f),-1,-1):
        a=p[j+len(f)-1]%n
        for i,v in enumerate(f):
            p[j+i]-=a*v
    return tuple(x%n for x in p[:len(f)-1])

def bitrem(p,f):
    while p.bit_length()>=f.bit_length():
        p^=f<<(p.bit_length()-f.bit_length())
    return p

def bitmul(a,b):
    v=0
    for i in range(b.bit_length()):
        if b>>i&1:
            v^=a<<i
    return v

def gcd(a,b):
    while b:
        a,b=b,bitrem(a,b)
    return a

def irreducible(f,d):
    x=2
    for j in range(1,d+1):
        x=bitrem(bitmul(x,x),f)
        if j<=d//2 and gcd(x^2,f)!=1:
            return False
    return x==2

# Rebuild the exact sextic from the sum-of-squares identity in #1699.
U=[501228532251972,7584175557,22030,73357241204652567645542560]
V=[1005558538971546,1956284379,2214,-258332181548692548]
W=[6212112102,316809549,79153767]
Z=[6849037377,354927825,161030268]
J=add(mul(U,U),mul(V,V),[0]+add(mul(W,W),mul(Z,Z)))
assert sha256(",".join(map(str,J)).encode()).hexdigest()==(
    "49e3bc0fcaf6264fc68507b954b31ff2237b7dc66be29cf3f55c992c717d517a")
assert J[-1]==73357241204652568100409148**2
G=[3**540-3**113+7986363]+[0]*26+[1]
G[20]=-1
t=5**10
F=mul(G,shift(J,-t))
H=mul([-t,1],F)
Hminus=[-x for x in H]
F0=shift(F,t)[0]
assert F0%32==20 and (-F0//4)%8==3
assert sha256(Path("sources/root/verify.py").read_bytes()).hexdigest()==(
    "32e9cb10cce1d252ee02530762361bf00895a1afef8e69cc5abf48837778ccec")

def evaluate(p,x):
    z=0
    for a in reversed(p):
        z=z*x+a
    return z

def hensel_even(p,prec):
    roots=[0]
    for i in range(1,prec):
        M=1<<i
        roots=[x for r in roots for x in (r,r+M) if evaluate(p,x)%(2*M)==0]
        assert len(roots)==1
    return roots[0]

rho=hensel_even(J,7)
far=hensel_even(J[::-1],7)
assert (rho,far)==(108,112)
assert ((-F0//4)*rho//4)%8==1 and ((-F0//4)*far//16)%8==5
print("literal J hash; near and reciprocal-far roots mod 128",rho,far)

# Same exact mod-16 ball as the proven Newton representative in #1699.
q=[1,246,250,69,164,168,192,243,56,94,62,59,192,76,208,153,205]
p=shift(q,-t)
assert tuple(x%4 for x in p)==(2,0,0,0,0,0,0,0,0,0,2,0,1,1,1,1,1)
B=[1]*5
assert irreducible(31,4) and not any(rem(p,B,4))
assert rem([0]*12+[1],B,2)!=(0,0,0,0)
pos=rem(H,B,4)
neg=rem(Hminus,B,4)
square={rem(mul(s,s),B,4):s for s in product(range(2),repeat=4)}
assert pos not in square and neg in square and any(x%2 for x in pos)
assert rem(H,B,2)==rem(Hminus,B,2)
print("S* unramified quartic positive and negative twist residues",pos,neg)
print("negative-twist square root modulo 2",square[neg])
print("literal positive-twist residue has no square root modulo 4")
print("the contradiction persists throughout the S* ball, already modulo 4")

# Independent count of square images with degrees <=17 in the unramified G ring.
g=(1<<27)|(1<<20)|1
d8=505
d19=0
v=g
while v.bit_length()>=d8.bit_length():
    j=v.bit_length()-d8.bit_length()
    d19|=1<<j
    v^=d8<<j
assert v==0 and irreducible(d8,8) and irreducible(d19,19)
basis={}
for j in range(27):
    v,word=bitrem(1<<(2*j),g),1<<j
    while v and v.bit_length()-1 in basis:
        a,b=basis[v.bit_length()-1]
        v^=a
        word^=b
    assert v
    basis[v.bit_length()-1]=v,word

def inverse(v):
    word=0
    while v:
        a,b=basis[v.bit_length()-1]
        v^=a
        word^=b
    return word

# Each square has at most 27 contributions at a coefficient; six-bit packing
# therefore permits ordinary squaring with no digit carries.
pack=[sum(1<<(6*i) for i in range(27) if inverse(1<<j)>>i&1) for j in range(18)]
images=[]
rows=[0]*18
encoded=0
prev=0
for n in range(1,1<<18):
    gray=n^(n>>1)
    encoded^=pack[(gray^prev).bit_length()-1]
    prev=gray
    p=encoded**2
    a=[(p>>(6*i))&3 for i in range(53)]
    for i in range(52,26,-1):
        a[i-7]=(a[i-7]+a[i])%4
        a[i-27]=(a[i-27]-(G[0]%4)*a[i])%4
    if any(a[18:27]):
        continue
    assert sum((v&1)<<i for i,v in enumerate(a[:18]))==gray
    d=max(i for i,x in enumerate(a[:18]) if x)
    rows[d]+=1
    images.append(a[:d+1])
running=[sum(rows[:i+1]) for i in range(18)]
assert running==[1,1,3,3,7,7,15,16,32,34,66,72,136,150,291,345,716,1193]
print("independent square-image counts through degree 17",running)

# Independent Hensel lifting of each residue-cluster factor, including
# primitive polynomials whose leading coefficients are even.
def bits(x):
    return sum((c%2)<<i for i,c in enumerate(x))

def digits(x):
    return [(x>>i)&1 for i in range(x.bit_length())]

def divide(a,b):
    q=0
    while a.bit_length()>=b.bit_length():
        i=a.bit_length()-b.bit_length()
        q|=1<<i
        a^=b<<i
    return q,a

def inverse_mod(a,b):
    r,s=b,a
    u,v=0,1
    while s:
        q,rr=divide(r,s)
        r,s=s,rr
        u,v=v,u^bitmul(q,v)
    assert r==1
    return bitrem(u,b)

def half_diff(a,b):
    out=[]
    for i in range(max(len(a),len(b))):
        x=(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
        assert x%2==0
        out.append(x//2)
    return bits(out)

small=[2,3]+[f for d in range(2,9) for f in range(1<<d,2<<d) if irreducible(f,d)]

def clusters(p):
    b=bits(p)
    core=digits(b)
    assert b>0
    h=digits(bitrem(half_diff(p,core),b))
    for i,x in enumerate(h):
        core[i]+=2*x
    remaining=b
    groups=[]
    for f in small:
        m,F=0,1
        while remaining>1:
            q,v=divide(remaining,f)
            if v: break
            remaining=q
            m+=1
            F=bitmul(F,f)
        if m:
            groups.append((f,m,F))
    if remaining>1:
        assert irreducible(remaining,remaining.bit_length()-1)
        groups.append((remaining,1,remaining))
    initial=[1]
    for _,_,F in groups:
        initial=mul(initial,digits(F))
    err=half_diff(core,initial)
    check=[1]
    for f,m,F in groups:
        co,rr=divide(b,F)
        assert not rr
        delta=bitrem(bitmul(err,inverse_mod(co,F)),F)
        B=list(digits(F))
        for i,x in enumerate(digits(delta)):
            B[i]+=2*x
        yield f,m,B
        check=mul(check,B)
    assert [x%4 for x in check]==[x%4 for x in core]

Jtail=J[1:]
normunit=mul(shift(G,t),Jtail)
dH=bits([c*i for i,c in enumerate(Hminus)][1:])
assert bits(Hminus)^bits(mul([0,0,1,1]+[0]*8+[1,1],[0,0,1,1]+[0]*8+[1,1]))==(1<<31)|(1<<33)

def norm_mod4(a,B):
    n=len(B)-1
    mat=[list(rem([0]*j+a,B,4)) for j in range(n)]
    z=1
    for j in range(n):
        p=next(i for i in range(j,n) if mat[i][j]%2)
        if p!=j:
            mat[j],mat[p]=mat[p],mat[j]
            z=-z
        pivot=mat[j][j]
        z=z*pivot%4
        for i in range(j+1,n):
            m=mat[i][j]*pow(pivot,-1,4)
            mat[i]=[(u-m*v)%4 for u,v in zip(mat[i],mat[j])]
    return z%4

def unit_square_mod4(H,B):
    h=rem(H,B,4)
    f=bits(B)
    y=bits(h)
    for _ in range(len(B)-2):
        y=bitrem(bitmul(y,y),f)
    w=digits(y) or [0]
    return rem(mul(w,w),B,4)==h

def eisenstein_mod4(H,B):
    h=rem(H,B,4)
    if any(v%2 for v in h[1::2]):
        return False
    low=[a%2 for a in h[::2]]
    for high in product(range(2),repeat=len(h)-len(low)):
        y=low+list(high)
        if rem(mul(y,y),B,4)==h:
            return True
    return False

def check(p,r):
    w=sum(p)%4
    dp=sum(i*c for i,c in enumerate(p))%4
    if w not in (0,1):
        return False
    if r%2 and (w==1 or dp==3):
        return False
    if not(r%2) and w==1 and dp%2:
        return False
    for f,m,B in clusters(p):
        if f==3 and norm_mod4(normunit,shift(B,t))!=(-1)**(r+m)%4:
            return False
        if f==2 and m%2:
            return False
        if m==1 and not unit_square_mod4(Hminus,B):
            return False
        if m==2 and bitrem(dH,f) and [x%4 for x in mul(digits(f),digits(f))]!=B:
            return False
        if f==2 and B[0]==2 and not eisenstein_mod4(Hminus,B):
            return False
    return True

population=[]
for r in range(17):
    survivors=[]
    count=0
    for v in images:
        if r%2:
            p=[-x%4 for x in v]
        else:
            if len(v)<2 or sum(v)%4:
                continue
            p=list(accumulate(v[:-1]))
            p=[x%4 for x in p]
        if len(p)>r+1:
            continue
        count+=1
        if check(p,r):
            survivors.append(p)
    population.append(count)
    if r<16:
        assert not survivors
    else:
        assert survivors==[[2,0,0,0,0,0,0,0,0,0,2,0,1,1,1,1,1]]
    print("negative twist degree",r,"profiles",count,"passing",len(survivors))
assert population==[0,1,1,3,3,7,8,16,18,34,38,72,81,150,177,345,501]
# Winning row has Q(t) unit 1: Q(t)=2^n then forces n=0.
assert sum(survivors[0])%4==1 and survivors[0][-1]%2==1
print("degree-16 surviving row forces n=0 and an integral monic support")

# Independently check the arithmetic inputs used by the inherited mod-16 ball.
shifted=shift(q,1)
assert shifted[0]%4==2 and shifted[1]%4==0
assert all(x%2==0 for x in shifted[:12])
assert shifted[12]%2==shifted[13]%2==1 and bits(shifted)>>12==31
assert rem(shift(J,1),[2,2,2,2,1],4)==(0,0,0,0)
assert rem(shift(J,1),[0,0,0,0,1],2)==(0,0,0,0)
print("known mod-16 ball: nonzero J quartic, support Newton depths 0 and 1/12, derivative depth 1 on Eisenstein disk")
