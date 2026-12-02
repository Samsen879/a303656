"""Independent septic square tests and native deleted-gate ratio controls."""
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
J=get_J(1681)
assert J==get_J(1678)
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
print('1681 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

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



def forced4(mask):
    r=bpow(mask,1<<(lcm(8,19)-1),g2)
    return reduce_mod(sq([(r>>i)&1 for i in range(27)]),4)

expected={
    (0,0,3,0,0,0,0,0), (0,0,0,0,3,0,0,0), (0,0,0,0,0,0,3,0),
    (0,0,3,2,3,0,0,0), (0,0,3,0,2,0,3,0), (0,0,0,0,3,2,3,0),
    (0,0,3,2,1,2,3,0), (0,3,1,3,3,1,3,1)}
seen=set()
for mask in range(1,256):
    r=forced4(mask)
    if not any(r[8:]):
        assert r[0]!=3
        if r[0]==0:
            seen.add(tuple(-x%4 for x in r[:8]))
assert seen==expected
assert sum(next(i for i,x in enumerate(s) if x%2)%2==0 for s in seen)==7
for c,m in [(1,m) for m in range(4)]+[(0,1),(0,3)]:
    f=[0]*8
    for i,a in enumerate(J):
        f[i]-=c*a*pow(J[0]//4,-1,4)
        f[i+1]-=m*a*pow(J[0]//4,-1,4)
    f=reduce_mod(f,4)
    assert f!=forced4(bits(f))
print('1681 eight unbranched mod-4 types, six translated mod-4 exclusions')

fake=[16,8,0,0,7,0,0,16]
assert square_units([-x for x in fake])
def qsquare(n):
    k=v2(n)
    return k%2==0 and n>>k&7==1
at_small=-poly(fake,small)
at_far=-sum(x*far**i*16**(7-i) for i,x in enumerate(fake))
assert all(v2(z)+3<25 and qsquare(z) for z in (at_small,at_far))
assert [i for i,x in enumerate(fake) if i+v2(x)==4]==[0,1,4]
assert all(i+v2(x)>=4 for i,x in enumerate(fake))
assert all((poly(J,16*r)*poly(g,16*r))%32==4 for r in (1,3,5,7))
print('1681 false positive passes exact lifted branch tests; four near roots at valuation one')

# Native double-old histogram: precompute each axis by multiplication over
# CRT cycles and aggregate as exact integers, then check every target lift.
def cycle(a,m):
    out=[1]
    x=a%m
    while x!=1:
        out.append(x)
        x=x*a%m
    return out
steps=[7,11,19,43,14407,216091]
orders=[[p,len(cycle(9,p)),len(cycle(25,p))] for p in steps]
assert orders==[[7,3,3],[11,5,5],[19,9,9],[43,21,21],[14407,2401,2401],[216091,21609,108045]]
w19=Counter()
for i,x in enumerate(cycle(9,19)):
    for j,y in enumerate(cycle(25,19)):
        w19[i%3,j%3]+=1 if (x+y)%19==2 else 20
steps9=cycle(9,43*2401)
steps25=cycle(25,43*2401)
assert len(steps9)==len(steps25)==1029
bins=[0]*2401
for i,a in enumerate(steps9):
    for j,b in enumerate(steps25):
        bins[(a+b)%2401]+=w19[i%3,j%3]*(1 if (a+b)%43==2 else 44)
total=sum(bins)
assert total==7699634845
trees=[[sum(bins[r::m]) for r in range(m)] for m in (1,7,49,343,2401)]
ratios=[]
for x in range(1,2401):
    if x%7==0:
        continue
    u=[t[x%len(t)] for t in trees]
    P=(u[0]-u[1])+(u[2]-u[3])
    own=Fraction(u[4],P+u[4])
    assert own<=Fraction(u[3],u[2])
    ratios.append(own)
mean=sum(ratios)/len(ratios)
assert len(ratios)==2058 and Fraction(584,10**6)<mean<Fraction(585,10**6)
print('1684 native deep-block controls',orders,total,len(ratios),'584/10^6 < mean < 585/10^6')

# Check all rounding inequalities, using the exact small range and a
# linearly increasing lower bound for the rest.
for k in range(1,101):
    j=3*k//4
    assert 4*(k-j)>=k and 4*(j+1)>=3*k and 5*max(1,j//2)>=k
assert Fraction(3,8)*6-1>Fraction(6,5)
# Products for arbitrary monotone support profiles, including empty children.
for Jdepth in range(1,8):
    for children in product(range(4),repeat=Jdepth):
        u=[100]
        for v in children:
            u.append(u[-1]*v//3)
        P=sum(u[v]-u[v+1] for v in range(0,Jdepth,2))
        if u[-1]:
            bound=Fraction(1)
            for v in range(2,Jdepth,2):
                bound*=Fraction(u[v+1],u[v])
            assert Fraction(u[-1],P+u[-1])<=bound
print('1684 rounding parameters and ratio-product controls')
