"""Independent quintic sieve and posterior controls."""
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
J=get_J(1675)
assert J==get_J(1669)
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
print('1675 roots mod 2^25',small,far,'scaled far quotient mod 8',q)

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


for c in (0,2,4):
    E=2**c%8
    near=[]
    remote=[]
    for M,L,N,B,A in product(range(8),repeat=5):
        if not (E|M|L|N|B|A)&1:
            continue
        if not square_units([-v for v in (E,M,L,N,B,A)]):
            continue
        assert M%4==A%4==0
        if B%2:
            assert B in (3,7) and N%2==0
            remote.append((M,L,N,B,A))
        else:
            assert B%4==N%4==0 and L==7
            near.append((M,L,N,B,A))
    assert (len(near),len(remote))==((0,0) if c==0 else (8,16))
    if c==2:
        assert all(poly([4,*a],small)%32//4 in (1,5) for a in near)
    print('1675',c,'near',near,'remote',remote)

def square_2(n):
    e=v2(n)
    return e%2==0 and (n>>e)%8==1

# All three branch-algebra tests for the false positive, at lifted roots.
control=[16,20,7,0,0,4]
assert square_units([-a for a in control])
near_value=-poly(control,small)
far_scaled=-sum(a*far**i*16**(5-i) for i,a in enumerate(control))
assert all(v2(z)+3<25 and square_2(z) for z in (near_value,far_scaled))
assert v2(J[0])==v2(small)==2 and g[0]%2
for d in (-16,-320):
    assert square_2(-d*poly(J,d)*poly(g,d))
assert square_2(-16-small)
assert not square_2(-(-16-small)*(-320-small))
print('1675 lifted true branch evaluations, false positive and actual point controls')

# Check the normalized leading units for the indicated depth cases.
for r in (1,3,5,7):
    for s in (2,3,6,7,8):
        inv=pow(r,-1,8)
        gv=sum(g[i]*pow(2**s*inv,27-i,8) for i in range(28))%8
        if s<=3:
            jv=(sum(J[i]*pow(2**s*inv,5-i,8) for i in range(6))+(J[-1]//2**s)*r)%8
            assert (jv,gv)==((5,5) if s==2 else ((1+2*r)%8,1))
        else:
            jv=(1+sum(J[i]*2**(s*(6-i)-4)*pow(inv,6-i,8) for i in range(6)))%8
            assert (jv,gv)==((5,1) if s==6 else (1,1))
for B,h in product((3,7),(1,3,5,7)):
    r=-B*pow(h,-1,8)%8
    if r==7:
        assert h==B and h!=5
    assert (-B+2*h)%8!=1

# Independent joint histogram of 7 and 19^2 using one-axis cycles.
def cyc(base,m):
    out=[1]
    nxt=base%m
    while nxt!=1:
        out.append(nxt)
        nxt=nxt*base%m
    return out
left,right=cyc(9,2527),cyc(25,2527)  # 7*19^2
assert len(left)==len(right)==171
H=Counter(((a+b)%7,(a+b)%361) for a,b in product(left,right))
b=Fraction(341,342)
expected={0:(233928,Fraction(361,9418761)),1:(211185,Fraction(14801,133987425)),
          3:(188442,Fraction(18411,97792321)),6:(188442,Fraction(27436,293376963))}
for y,want in expected.items():
    weights=[0]*361
    for (r,s),count in H.items():
        weights[s]+=count*(1 if r==y else 8)
    assert not any(weights[s] for s in range(0,361,19))
    mass=[sum(weights[r::19]) for r in range(19)]
    assert all(19*weights[s]==mass[s%19] for s in range(361))
    total=sum(mass)
    ratios=[(1+Fraction(1,19)-Fraction(a,total))/b for a in mass[1:]]
    assert sum(ratios)==18
    var=sum((a-1)**2 for a in ratios)/18
    assert (total,var)==want
    print('1674 independent history mass and first-digit variance',y,total,var)
rows=[(p,pow(9,p-1,p*p),pow(25,p-1,p*p)) for p in (7,11,19,23)]
assert rows==[(7,36,36),(11,1,34),(19,324,96),(23,254,116)]
assert all(not(a==b==1) for _,a,b in rows)
# High-digit conditional variation when a same-residue label is concentrated.
for p in (7,11,19,23):
    for a in (Fraction(1,4),Fraction(1)):
        bp=1-Fraction(1,p*(p-1))
        relative=(1+Fraction(1,p))/bp
        bound=relative**2*a*a/((p-1)*(p+1))
        assert bound<4*Fraction(1,p*p-1)
print('1674 simultaneous gate residues and deep-digit variance cap',rows)

# #1673 independent original-parametric Pell root check and cutoff arithmetic.
assert 96*Fraction(3,4)**2-125*Fraction(1,16)-650*Fraction(1,16)**2>12
assert Fraction(130000,12)+Fraction(540000,12*16)<20000
assert 110000+1800+4+2500*169<540000
k,j=10,3
for _ in range(3):
    assert k*k-11*j*j==1
    ta=Fraction(15,4)*j
    alpha=Fraction(1600,49)
    leading=Fraction(6000,49)
    # Original quartic convolution in Z, rather than the centered residual identity.
    n=[alpha*(ta*ta+k*k),2*alpha*ta,alpha]
    h=[18+11*n[0],11*n[1],100+11*n[2]]
    f=[sum(n[i]*h[l-i] for i in range(3) if 0<=l-i<3) for l in range(5)]
    f[0]-=4
    lead1=Fraction(f[3],2*leading)
    lead0=(f[2]-lead1**2)/(2*leading)
    R=-((f[0]-lead0**2)/(f[1]-2*lead0*lead1))
    assert R==Fraction(24750000*j**4+405000*j**2-27796,492000*j)
    assert R.denominator!=1
    k,j=10*k+33*j,3*k+10*j
print('1673 three original-coordinate Pell residual roots and cutoff budgets verified')
