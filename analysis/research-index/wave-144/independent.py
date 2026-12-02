"""Independent decic tests, shared ancestor, and rank-two geometry."""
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
J=get_J(1690)
assert J==get_J(1686)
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
print('1690 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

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


octic=[]
decic=[]
hit_candidates=0
for mask in range(1,2048):
    target=mask<<1
    w=tuple(-x%4 for x in forced4(target))
    if not brem(mask,f8):
        assert not brem(bits(w),f8)
        hit_candidates+=1
    if w[0] or any(w[12:]):
        continue
    q=w[1:12]
    assert q[0]!=1
    if q[0]:
        continue
    assert bgcd(bits(q),g2)==1
    decic.append(q)
    if not any(q[9:]):
        octic.append(q[:9])
assert len(octic)==16 and len(decic)==34 and hit_candidates==7
print('1690 mod-4 octic/decic table counts and nonunit masks',len(octic),len(decic),hit_candidates)
F=conv(J,g)
disks=([1,3,2,1],[3,0,1,1])
extras={tuple(int(c) for c in w) for w in ('00313313100','00330220011','00003133131')}
counts=Counter()
for a in decic:
    positions=[i for i,x in enumerate(a) if x%2]
    m,M=min(positions),max(positions)
    if m==1:
        assert a[1]==3
        counts['near']+=1
    elif M==9:
        assert a[9]==3 and not a[10] and not a[8]%2
        counts['far']+=1
    elif a in extras:
        assert all(not any(modpoly(a,f,4)) for f in disks)
        counts['disk']+=1
    else:
        assert m%2 and not any(a[:m])
        counts['odd cluster']+=1
assert counts=={'near':16,'far':8,'disk':3,'odd cluster':7}
for f,wanted,forced in zip(disks,([1,2,2],[0,3,2]),([1,0,0],[2,3,2])):
    assert all(poly(f,x)%2 for x in (0,1))
    target=modpoly([0]+[-x for x in F],f,4)
    root,=[a for a in product(range(2),repeat=3) if modpoly(sq(a),f,2)==[x%2 for x in target]]
    assert target==wanted and modpoly(sq(root),f,4)==forced and wanted!=forced
    print('1690 cubic disk',f,target,forced)
count=0
for c in (1,0):
    for a in product(range(4),repeat=4):
        if not any(x%2 for x in (c,*a)):
            continue
        f=conv(J,[c,*a])
        v=tuple(reduce_mod([0]+[-(J[0]//4)*x for x in f],4))
        assert v!=forced4(bits(v))
        count+=1
assert count==496
print('1690 allocated decic types',dict(counts),'translated',count)

# Independent literal parity check with the multiplication operator in
# (Z/4)[d]/d^m. Norm of ell is its diagonal product.
for n in range(1,11):
    for m in range(1,11):
        ell0=3
        norm=pow(ell0,m,4)
        value=((-1)**(m+1) if n%2 else (-1)**m*ell0)*norm%4
        if (m+n)%2:
            assert value==3
print('1690 unified norm sign checked in both parities')

def norm(z):
    return sum(x*x for x in z)
def cycles(base,p):
    out=[1]
    while base*out[-1]%p!=1:
        out.append(base*out[-1]%p)
    return out
factors=set()
for d in range(3,16,2):
    n=9**d-1
    p=2
    while p*p<=n:
        if n%p==0:
            if p>=7 and p%4==3:
                factors.add(p)
            while n%p==0:
                n//=p
        p+=1 if p==2 else 2
    if n>=7 and n%4==3:
        factors.add(n)
rows=[]
for p in sorted(factors):
    if not any(pow(25,n,p)==1 for n in range(1,16,2)):
        continue
    a,b=cycles(9,p),cycles(25,p)
    table=Counter((x+y)%p for x,y in product(a,b))
    rows.append((p,max(table.values()),len(a)*len(b)))
assert rows==[(7,2,9),(11,3,25),(19,5,81),(23,6,121),(31,3,45),(67,4,121)]
assert Fraction(2,9)+Fraction(3,25)+Fraction(1,15)+9*Fraction(5,81)==Fraction(217,225)
assert [[p,len(cycles(9,p)),len(cycles(25,p))] for p in (7,43,431,947)]==[[7,3,3],[43,21,21],[431,43,215],[947,473,473]]
fiber=cycles(pow(9,231,431*947*7*43),431*947*7*43)
assert len(fiber)==43
assert all((v+25)%p!=2 for v in fiber for p in (7,43))
lost431={i for i,x in enumerate(fiber) if (x+25)%431==26}
lost947={i for i,x in enumerate(fiber) if (x+25)%947==74}
assert (lost431,lost947)==({0},{1})
print('1691 independent capacities and tight shared-ancestor fiber',rows,len(fiber)-len(lost431|lost947))

# Optional geometric replay, separate from all local CRT calculations.
def mul(z,w):
    return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def scale(t,z):
    return tuple(c*t for c in z)
def add(z,w):
    return tuple(a+b for a,b in zip(z,w))
def conj(z):
    return (z[0],-z[1])
def div(z,w):
    return scale(Fraction(1,norm(w)),mul(z,conj(w)))
lam=div((175,-376),(306,-315))
def offsets(P,Q):
    z=mul(lam,(-Fraction(P,4),Fraction(Q,2)))
    f=div((-P,Fraction(Q,2)),conj(lam))
    w=add(z,scale(-1,f))
    Z=scale(Fraction(1,2),add(mul((0,Fraction(-4,3)),z),scale(-1,w)))
    return Z,w,z
_,u,_=offsets(1,0)
_,v,_=offsets(0,1)
assert u[0]*v[1]-u[1]*v[0]!=0
b,c=3**46189,3**11305
A,B=(b*b-c*c)//2,(b*b+c*c)//2
Z,w,z=offsets(b-c,b+c)
points=(Z,add(Z,w),add(Z,z),add(add(Z,w),scale(-1,z)))
assert all(t.denominator==1 for point in points for t in point)
assert [norm(p)-norm(Z) for p in points]==[0,A,B,A+B]
U=int(b*b+2*norm(Z))
assert b**4<U*U<2*b**4+25 and (U%2**32,U%3,U%64)==(514742161,0,17)
norm_coords=tuple(scale(2,mul(points[i],points[j])) for i,j in ((0,3),(1,2)))
assert tuple(norm(z) for z in norm_coords)==(U**2-b**4,U**2-c**4)
print('1692 independent rank-two strict-height identities',U%2**32,U%3,U%64)

# Re-read the exact representative obtained by the pinned CRT builder. Use
# Gaussian division as a new check and test each actual residue via one sum.
from runpy import run_path
r=run_path('sources/1692/check.py')
X,Y,x,y,Q=(r[k] for k in ('X','Y','x','y','Q'))
G=x*x+y*y
assert Q.bit_length()==209 and gcd(Q,G)==1
assert any(v.denominator!=1 for v in div((X,Y),(x,-y)))
assert (X*X+Y*Y)%G!=0
def u_at(m):
    return (185**2*G+(X*X+Y*Y)*pow(G,-1,2*m))%(2*m)
assert u_at(64)==54 and u_at(3)==4
for i,p in enumerate((73,1181,29,5501,53,956353,5301533),1):
    assert u_at(p*p)==2
    for j,d in enumerate((20748,45220,13260,184756,15708,20020,12540),1):
        v=(1-pow(3,d,p*p))%(p*p)
        assert v and (v%p==0)==bool(sum(i&j&k!=0 for k in (1,2,4))%2)
for p in (7,11,19,23,31,101399):
    v=u_at(p)*pow(2,-1,p)
    assert all((v*v-pow(3,d,p))%p for d in (20748,45220,13260,184756,15708,20020,12540))
print('1692 each local row matched and actual representative globally rejected')
