"""Independent sextic certificate, corrected norm sign, and new-order controls."""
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
J=get_J(1678)
assert J==get_J(1675)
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
print('1678 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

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


from itertools import permutations

def conv(f,g):
    out=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            out[i+j]+=x*y
    return out

def quotient(f,r,m):
    q=[0]*(len(f)-1)
    conv_term=0
    for i in range(len(q)-1,-1,-1):
        q[i]=(f[i+1]+r*conv_term)%m
        conv_term=q[i]
    assert (f[0]+r*q[0])%m==0
    return q

def modpoly(f,g,m):
    f=[x%m for x in f]
    for i in range(len(f)-1,len(g)-2,-1):
        a=f[i]
        for j in range(len(g)):
            f[i+j-len(g)+1]=(f[i+j-len(g)+1]-a*g[j])%m
    return (f+[0]*(len(g)-1))[:len(g)-1]

def lift_group(f):
    # Brute force corrections to the cubic and its cofactor, independently of
    # the pinned direct bitwise correction formula.
    u,h=[0,0,0,1],[1,0,0,0]
    for k in (2,4):
        possible=[]
        for bumps in product((0,k),repeat=7):
            new_u=[a+b for a,b in zip(u,(*bumps[:3],0))]
            new_h=[a+b for a,b in zip(h,bumps[3:])]
            if all((a-b)%(2*k)==0 for a,b in zip(f,conv(new_u,new_h))):
                possible.append((new_u,new_h))
        (u,h),=possible
    return u,h

def norm3(f,u):
    # Determinant of multiplication in the cubic algebra.
    a,b,c=[modpoly([0]*i+f,u,8) for i in range(3)]
    return sum(a[i]*b[(i+1)%3]*c[(i+2)%3]-a[i]*b[(i+2)%3]*c[(i+1)%3]
               for i in range(3))%8

ell=conv(quotient(J,small,8),g)
ell_far=conv(quotient(J[::-1],16*pow(far,-1,8),8),g[::-1])
def ratios(f):
    u,h=lift_group(f)
    near=-norm3(ell,u)*ell[0]*h[0]*pow(poly(h,small),-1,8)%8
    u,h=lift_group(f[::-1])
    remote=5*norm3(ell_far,u)*pow(h[0],-1,8)%8
    return near,remote

for c in (0,2,4):
    count=Counter()
    remaining=Counter()
    for terms in product(range(8),repeat=6):
        a=(2**c%8,*terms)
        indices=[i for i,z in enumerate(a) if z&1]
        if not indices or not square_units([0]+[-(F0//4)*z for z in a]):
            continue
        count['G']+=1
        if indices[0]==1:
            assert a[1] in (3,7)
            if c==2:
                assert v2(poly(a,small))==3
            else:
                assert (-pow(a[1],-1,8))%8 in (1,5)
            count['simple']+=1
        elif indices[-1]==5:
            assert a[5] in (3,7) and a[6]%4==a[4]%2==0
            count['simple']+=1
        else:
            assert indices==[3] and all(a[i]%4==0 for i in (1,2,4,5,6))
            count['paired']+=1
            if c==2 and (1+3*a[1])%8!=1:
                continue
            near,remote=ratios(a)
            remaining[near,remote]+=1
    assert count==({} if c==0 else {'G':112,'simple':96,'paired':16})
    assert remaining==({} if c==0 else {(7,7):4 if c==2 else 8,(3,3):4 if c==2 else 8})
    print('1678 corrected signed ratios',c,dict(count),sorted(remaining.items()))
for r in (1,3,5,7):
    assert (poly(J,16*r)*poly(g,16*r))%32==4

# Complete J branch component comparison with exhaustive cubic-field squaring.
cube=[2,2,0,1]
assert all(poly(cube,r)%11 for r in range(11))
assert not any(modpoly(g,cube,11))
squares={tuple(modpoly(conv(f,f),cube,11)) for f in product(range(11),repeat=3)}
old=tuple(modpoly([x*pow(J[0],-1,11) for x in J],cube,11))
target=tuple(modpoly([0,-F0],cube,11))
assert all(any(z) for z in (old,target)) and old in squares and target not in squares
print('1678 mod-11 sextic branch class is square; target is nonsquare')

q=[1024,0,0,3,0,0,80]
assert square_units([0]+[-(F0//4)*z for z in q])
def sq2(r):
    k=v2(r)
    return k%2==0 and (r>>k)%8==1
near=-F0*small*poly(q,small)
far_eval=-F0*far*sum(x*far**i*16**(6-i) for i,x in enumerate(q))
assert all(v2(z)+3<25 and sq2(z) for z in (near,far_eval))
assert ratios(tuple(x%8 for x in q))==(7,7)
print('1678 false positive passes literal branch values but fails both signed norms')

# Ensure the symbolic remote-depth units agree with direct formulas.
for r in (1,3,5,7):
    for s in (2,3,6,7,8):
        ri=pow(r,-1,8)
        gu=sum(g[i]*pow(2**s*ri,27-i,8) for i in range(28))%8
        if s<=3:
            ju=(sum(J[i]*pow(2**s*ri,5-i,8) for i in range(6))+(J[-1]//2**s)*r)%8
            assert (ju,gu)==((5,5) if s==2 else ((1+2*r)%8,1))
        else:
            ju=(1+sum(J[i]*2**(s*(6-i)-4)*pow(ri,6-i,8) for i in range(6)))%8
            assert (ju,gu)==((5,1) if s==6 else (1,1))
for B,h in product((3,7),(1,3,5,7)):
    r=-B*pow(h,-1,8)%8
    assert not(r==7 and h==1)
    assert (-3*B)%8 in (3,7) and (3*(B-2*h))%4==3

# Direct CRT-cycle counts for the actual shared-exponent histories.
def cycle(g,m):
    seq=[1]
    while seq[-1]*g%m!=1:
        seq.append(seq[-1]*g%m)
    return seq
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
from math import isqrt
assert all(len(cycle(A,q))%25 for q in range(7,151,4) if prime(q) for A in (9,25))
assert [len(cycle(A,p)) for p in (31,151) for A in (9,25)]==[15,3,25,75]
cases={(31,3,2):(15486,'632/7743','2851378/59954049'),
       (31,1,5):(18070,'52/695','301377/6530498'),
       (151,3,2):(387150,'24/2581','103245733/14988512250'),
       (151,1,5):(451750,'2004/225875','70046463/10203903125')}
for (p,x,y),(total,atom,coll) in cases.items():
    bins=Counter()
    for a,b in product(cycle(9,77*p),cycle(25,77*p)):
        w=(1 if (a+b)%7==x else 8)*(1 if (a+b)%11==y else 12)
        bins[(a+b)%p]+=w
    assert sum(bins.values())==total
    assert Fraction(max(bins.values()),total)==Fraction(atom)
    assert Fraction(sum(v*v for v in bins.values()),total**2)==Fraction(coll)
    print('1676 history',p,x,y,total,atom,coll)
for ell in (7,11,19):
    p=next(p for p in range(7,2*ell*1001+2,4)
           if p%ell==1 and prime(p) and pow(9,ell,p)==1 and 9%p!=1)
    assert len(cycle(9,p))==ell
    print('1676 sample inert order edge',ell,p)
