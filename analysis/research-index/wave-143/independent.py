"""Independent degree-eight and degree-nine Kummer tests and ancestor controls."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path

def get_J(pr):
    return next(literal_eval(node.value)
                for node in parse(Path(f'sources/{pr}/check.py').read_text()).body
                if isinstance(node,Assign)
                if any(isinstance(k,Name) and k.id=='J' for k in node.targets))
J=get_J(1686)
assert J==get_J(1687)==get_J(1681)
t=5**10
g=[comb(27,k)*t**(27-k)-(comb(20,k)*t**(20-k) if k<=20 else 0) for k in range(28)]
g[0]+=3**540-3**113+7986363
F0=J[0]*g[0]
assert F0%32==20 and J[-1]%128==16 and J[-2]%8==1 and g[-2]%2
def poly(f,x):
    z=0
    for c in reversed(f):
        z=x*z+c
    return z
def v2(x):
    return (x&-x).bit_length()-1 if x else 10**6
def lift(f,start,bits,target=25):
    k=start
    assert poly(f,k)%2**bits==0
    assert poly([i*v for i,v in enumerate(f) if i],k)%2
    for e in range(bits,target):
        if poly(f,k)%2**(e+1):
            k+=2**e
        assert poly(f,k)%2**(e+1)==0
    return k
small=lift(J,12,5)
ji=[x*2**(20-4*i) if i<6 else x//16 for i,x in enumerate(J)]
assert [x%8 for x in ji]==[0,0,0,0,0,1,1]
far=lift(ji,7,3)
q=[0]*6
q[-1]=ji[-1]%8
for i in range(4,-1,-1):
    q[i]=(ji[i+1]+far*q[i+1])%8
assert q==[0,0,0,0,0,1]
print('1686-1687 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

def bits(f):
    return sum((x&1)<<i for i,x in enumerate(f))
def brem(x,f):
    while x.bit_length()>=f.bit_length():
        x^=f<<(x.bit_length()-f.bit_length())
    return x
def bdiv(x,f):
    q=0
    while x.bit_length()>=f.bit_length():
        k=x.bit_length()-f.bit_length()
        q^=1<<k
        x^=f<<k
    assert not x
    return q
def bmul(a,b,f):
    ans=0
    while b:
        if b&1:
            ans^=a
        a<<=1
        b>>=1
    return brem(ans,f)
def bpow(a,n,f):
    q=1
    while n:
        if n&1:
            q=bmul(q,a,f)
        a=bmul(a,a,f)
        n>>=1
    return q
def bgcd(a,b):
    while b:
        a,b=b,brem(a,b)
    return a
def irred(f):
    d=f.bit_length()-1
    assert bpow(2,1<<d,f)==2
    for p in range(2,d+1):
        if d%p==0 and all(p%q for q in range(2,p)):
            assert bgcd(f,bpow(2,1<<(d//p),f)^2)==1

g2=bits(g)
f8=next(d for d in range(1<<8,1<<9) if not brem(g2,d))
f19=bdiv(g2,f8)
assert (f8.bit_length()-1,f19.bit_length()-1)==(8,19)
irred(f8)
irred(f19)

def reduce_mod(f,m):
    f=[c%m for c in f]+[0]*max(0,27-len(f))
    for k in range(len(f)-1,26,-1):
        if f[k]:
            f[k-27:k]=[(a-f[k]*b)%m for a,b in zip(f[k-27:k],g)]
    return f[:27]
def sq(f):
    return [sum(f[i]*f[k-i] for i in range(max(0,k-len(f)+1),min(k+1,len(f))))
            for k in range(2*len(f)-1)]
def trace(x,f):
    result=0
    for _ in range(f.bit_length()-1):
        result^=x
        x=bmul(x,x,f)
    assert result in (0,1)
    return result

roots={}
def square_units(f):
    f=reduce_mod(f,8)
    mod2=bits(f)
    assert all(brem(mod2,p) for p in (f8,f19))
    if mod2 not in roots:
        # Frobenius order divides lcm(8,19); invert squaring in the product.
        modroot=bpow(mod2,1<<(lcm(8,19)-1),g2)
        root=[(modroot>>j)&1 for j in range(27)]
        roots[mod2]=reduce_mod(sq(root),8)
    diff=[x-y for x,y in zip(f,roots[mod2])]
    if any(x%4 for x in diff):
        return False
    b=bits([x//4 for x in diff])
    for p in (f8,f19):
        m=p.bit_length()-1
        w2=brem(mod2,p)
        # Solve t^2+w*t=b by dividing by w^2. Artin-Schreier image
        # is precisely the trace-zero subspace in each residue field.
        if trace(bmul(brem(b,p),bpow(w2,(1<<m)-2,p),p),p):
            return False
    return True



from functools import cache
from itertools import permutations
from math import isqrt

def conv(f,g):
    a=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            a[i+j]+=x*y
    return a

def modpoly(f,g,m):
    f=[x%m for x in f]
    for i in range(len(f)-1,len(g)-2,-1):
        a=f[i]
        for j in range(len(g)):
            f[i+j-len(g)+1]=(f[i+j-len(g)+1]-a*g[j])%m
    return (f+[0]*(len(g)-1))[:len(g)-1]

@cache
def forced4(mask):
    r=bpow(mask,1<<(lcm(8,19)-1),g2)
    return tuple(reduce_mod(sq([(r>>i)&1 for i in range(27)]),4))

rows8=[]
rows9=[]
hit8=0
for mask in range(1,1024):
    w=tuple(-x%4 for x in forced4(mask))
    if any(w[10:]):
        continue
    if not (mask&1):
        assert w[0]!=0 or w[1]!=1
        if w[0]==w[1]==0:
            rows8.append(w[1:10])
            assert brem(bits(w[1:10]),f8)
    assert w[0]!=1
    if w[0]==0:
        rows9.append(w[:10])
        assert bgcd(bits(w),g2)==1
assert len(rows8)==16 and len(rows9)==18
for mask in range(1,512):
    if not brem(mask,f8):
        assert mask==f8
        w=forced4(mask<<1)
        assert brem(bits(w),f8)==0
        assert w[0] or any(w[10:]) or w[1]!=3
        hit8+=1
assert hit8==1
print('1686-1687 shared table, octic/nonic rows and nonunit octic control',len(rows8),len(rows9),hit8)

for degree in (2,3):
    count=0
    for c in (1,0):
        for a in product(range(4),repeat=degree):
            if not any(x&1 for x in (c,*a)):
                continue
            f=conv(J,[c,*a])
            v=tuple(reduce_mod(([0]+[-(F0//4)*(J[0]//4)*x for x in f])
                               if degree==2 else [-(J[0]//4)*x for x in f],4))
            assert v!=forced4(bits(v))
            count+=1
    assert count==(28 if degree==2 else 120)
    print('translated classes',degree,count)

extra=(0,0,3,1,3,3,1,3,1)
disk=(0,*extra)
assert [a for a in rows8 if a[-1]&1]==[extra]
counts=Counter()
for a in rows9:
    i=next(i for i,v in enumerate(a) if v%2)
    mode='even' if i%2==0 and not any(a[:i]) else 'simple' if i==1 and a[1]==3 else 'disk'
    if mode=='disk':
        assert a==disk
    counts[mode]+=1
assert counts=={'even':15,'simple':2,'disk':1}

F=conv(J,g)
for f,wanted,forced in (([1,3,2,1],[1,2,2],[1,0,0]),([3,0,1,1],[0,3,2],[2,3,2])):
    assert all(poly(f,x)%2 for x in range(2))
    assert not any(modpoly(extra,f,4)) and not any(modpoly(disk,f,4))
    target=modpoly([0]+[-x for x in F],f,4)
    root,=[a for a in product(range(2),repeat=3)
           if modpoly(sq(a),f,2)==[x%2 for x in target]]
    assert target==wanted and modpoly(sq(root),f,4)==forced and wanted!=forced
    print('1686-1687 cubic disk',f,target,forced)

def quotient(f,r,m):
    q=[0]*(len(f)-1)
    a=0
    for i in range(len(q)-1,-1,-1):
        q[i]=a=(f[i+1]+r*a)%m
    assert (f[0]+r*q[0])%m==0
    return q

@cache
def lift_group(f,n):
    u,h=[0]*n+[1],[v%2 for v in f[n:]]
    for k in (2,4):
        uh=conv(u,h)
        for bumps in product((0,k),repeat=n):
            bump=conv(bumps,h)
            if any((f[i]-uh[i]-bump[i])%(2*k) for i in range(n)):
                continue
            nu=[a+b for a,b in zip(u,(*bumps,0))]
            nh=[h[i]+((f[i+n]-uh[i+n]-(bump[i+n] if i+n<len(bump) else 0))%(2*k))
                for i in range(len(h))]
            assert all((a-b)%(2*k)==0 for a,b in zip(f,conv(nu,nh)))
            u,h=nu,nh
            break
        else:
            raise AssertionError('no factor lift')
    return u,h

def nm(f,u):
    n=len(u)-1
    cols=[modpoly([0]*i+f,u,8) for i in range(n)]
    val=0
    for perm in permutations(range(n)):
        term=(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        for i,j in enumerate(perm):
            term*=cols[i][j]
        val+=term
    return val%8
el0=conv(quotient(J,small,8),g)
elf=conv(quotient(J[::-1],0,8),g[::-1])
def norm_units(a,m,M):
    u,h=lift_group(a,m)
    near=(-1)**m*el0[0]*nm(el0,u)*h[0]*pow(poly(h,small),-1,8)%8
    u,h=lift_group(a[::-1],8-M)
    return near,5*nm(elf,u)*pow(h[0],-1,8)%8
for e in (4,0):
    groups=Counter()
    survive=Counter()
    for row in rows8:
        for b in product((0,4),repeat=8):
            a=(e,)+tuple(x+y for x,y in zip(row[1:],b))
            if not square_units([0]+[-(F0//4)*x for x in a]):
                continue
            ids=[i for i,x in enumerate(a) if x%2]
            m,M=min(ids),max(ids)
            key='near' if m==1 else 'far' if M==7 else (m,M)
            groups[key]+=1
            if key in ((3,3),(3,5),(5,5)) and (e==0 or (1+3*a[1])%8==1):
                survive[m,M,*norm_units(a,m,M)]+=1
    assert groups=={'near':512,'far':256,(2,8):64,(3,3):64,(3,5):64,(5,5):64}
    assert survive=={(m,M,x,x):16 if e else 32 for m,M in ((3,3),(3,5),(5,5)) for x in (3,7)}
    print('1686 full mod-8 class counts and signed group units',e,sorted(groups.items(),key=str),sorted(survive.items()))

for q in ([1024,0,0,3,0,0,0,0,80],[16,8,4,3,1,3,3,1,3,1]):
    octic=len(q)==9
    low=-poly(q,small)
    high=-sum(a*far**i*16**(len(q)-1-i) for i,a in enumerate(q))
    if octic:
        assert square_units([0]+[-(F0//4)*a for a in q])
        low*=(F0//4)*small
        high*=(F0//4)*far
        assert norm_units(tuple(a%8 for a in q),3,3)==(7,7)
    else:
        assert square_units([-a for a in q])
    for x in (low,high):
        k=v2(x)
        assert k+3<25 and k%2==0 and (x>>k)%8==1
    print('1686-1687 independently checked false positive at lifted branches',len(q)-1)

# Independent complete odd-only sieve and modular-power exceptions.
limit=10_000_000
mark=bytearray(b'\x01')*(limit//2)
mark[0]=0
for p in range(3,isqrt(limit)+1,2):
    if mark[p//2]:
        off=p*p//2
        mark[off::p]=b'\x00'*((len(mark)-1-off)//p+1)
w3,w5=[],[]
total=0
for p in range(7,limit+1,4):
    if not mark[p//2]:
        continue
    total+=1
    a,b=pow(3,p-1,p*p),pow(5,p-1,p*p)
    if a==1:
        w3.append((p,b))
    if b==1:
        w5.append((p,a))
assert total==332397
assert w3==[(11,78),(1006003,31695130519)] and w5==[(20771,347394976),(40487,870632449)]
assert set(p for p,_ in w3).isdisjoint(p for p,_ in w5)
print('1688 independent full prime bound',total,w3,w5)

def order(a,p):
    return next(r for r in range(1,p) if pow(a,r,p)==1)
k=9
candidates=set()
for d in range(1,16,2):
    v=k**d-1
    p=2
    while p*p<=v:
        if v%p==0:
            if p>=7 and p%4==3:
                candidates.add(p)
            while v%p==0:
                v//=p
        p+=1 if p==2 else 2
    if v>=7 and v%4==3:
        candidates.add(v)
actual=[]
for p in sorted(candidates):
    a=order(9,p)
    if all(pow(25,d,p)!=1 for d in range(1,16,2)):
        continue
    b=order(25,p)
    bins=Counter((pow(9,i,p)+pow(25,j,p))%p for i,j in product(range(a),range(b)))
    actual.append((p,a,b,max(bins.values())))
assert actual==[(7,3,3,2),(11,5,5,3),(19,9,9,5),(23,11,11,6),(31,15,3,3),(67,11,11,4)]
assert Fraction(2,9)+Fraction(3,25)+Fraction(1,15)+9*Fraction(5,81)==Fraction(217,225)
assert [order(a,p) for p in (131,43) for a in (9,25)]==[65,65,21,21]
before,after=set(),set()
cut=0
for i,j in product(range(21),repeat=2):
    tag=(pow(9,i,2107)+pow(25,j,2107))%2107
    before.add(tag%43)
    if (2-tag)%7 or (2-tag)%49==0:
        after.add(tag%43)
    else:
        cut+=1
assert cut==42 and len(before)==len(after)==42
print('1688 independent capacity, two ancestor orders and depth-7 cut',actual,cut)
