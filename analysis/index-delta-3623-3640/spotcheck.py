"""Independent scoped controls for the #3632–#3640 index."""
from fractions import Fraction as F
from math import gcd, lcm

IDENTITY = (1, 0, 0, 1)


def multiply(left, right, m):
    a,b,c,d = left
    e,f,g,h = right
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    out, base = IDENTITY, (4,3,5,4)
    while j:
        if j % 2:
            out = multiply(out, base, m)
        base = multiply(base, base, m)
        j //= 2
    return out


def residual(j, shift, m):
    a,b,_,_ = power(j, m)
    return (70*(a+b)**2+4-shift) % m


def crt(pairs):
    a,m=0,1
    for b,n in pairs:
        g=gcd(m,n)
        assert (b-a)%g==0
        a+=m*((b-a)//g*pow(m//g,-1,n//g)%(n//g))
        m=lcm(m,n)
    return a,m


def check_order(M, k):
    assert power(k, M) == IDENTITY
    remainder = k
    for p in (2,3,5,29,47):
        if k % p == 0:
            assert power(k//p, M) != IDENTITY
            while remainder % p == 0:
                remainder //= p
    assert remainder == 1


a,b,c=13,4,3
M=2**a*29**b*47**c
k=2**max(4,a-2)*3*5*29**(b-1)*47**(c-1)
check_order(M,k)
hard=((56,106),(0,211),(48645,48921),(0,97843))
j,step=crt(((0,k),*hard,(21,297),(0,1187)))
assert power(j,M)==power(step,M)==IDENTITY
digits=[]
for s,p in ((2,211),(6,97843),(10,1187)):
    assert power(step,p*p)==IDENTITY
    value=residual(j,s,p*p)
    assert value % p == 0 and value != 0
    digits.append(value//p)
assert digits==[92,47538,236]
p=1187
roots=[x for x in range(297) if residual(x,10,p)==0]
assert roots==[21,275] and all(x%9 for x in roots)
check_order(27*M, 3*k)
adverse,period=crt(((0,3*k),*hard))
assert power(adverse,27*M)==power(period,27*M)==IDENTITY
assert [residual(adverse,s,r*r) for s,r in ((2,211),(6,97843))]==[92*211,47538*97843]
assert residual(adverse,10,p)!=0
print("native 1187",M,k,j,*digits)
print("extra 27",27*M,3*k,adverse,residual(adverse,10,p),roots)

assert all(p%d for d in range(2,35)) and ((p+1)%4==0)
mod=p**3
root=124
for level in (p,p*p):
    root-=level*((root*root+55)//level*pow(2*root,-1,p)%p)
    root%=p*level
assert (root*root+55)%mod==0
checks={9:(0,0),27*p:(0,2),99*p:(2,0),297*p:(2,2)}
for m,expected in checks.items():
    depths=[]
    for r in (root,-root):
        trace=(-32-6*r)%mod
        prev,cur=1,(trace+7)%mod
        for _ in range(3,m,2):
            prev,cur=cur,(trace*cur-49*prev)%mod
        assert cur
        depth=0
        while cur%p==0:
            depth+=1
            cur//=p
        depths.append(depth)
    assert tuple(depths)==expected
    print("marked depths",m,*depths)

beta=F(2,5)
L=F(9,25)
K=F(83,600)
T=K+F(1,2)-beta
guard=(beta+(L-T)/2, 3*L/2+T/2, beta+L-K)
assert guard==(F(553,1200),F(791,1200),F(373,600))
assert F(2,3)-max(guard)==F(3,400)
assert K+F(1,6)-beta==-F(19,200)
assert F(2,3)-(11*F(17,45)/7+F(1,14))==F(1,630)
assert F(2,3)-(11*F(25,66)/7+F(1,14))==0
print("geometric margins",F(1,630),F(3,400),"principal gain",K+F(1,6)-beta)
