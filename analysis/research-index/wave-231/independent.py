"""Native modular controls and independently rounded effective-window payment."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm

def crt(rows):
    x,m=0,1
    for a,n in rows:
        x+=m*((a-x)*pow(m,-1,n)%n)
        m*=n
    return x,m

def order(a,p):
    z=a%p
    n=1
    while z!=1:
        z=z*a%p
        n+=1
    return n

M=216*7*43
mod=49*M
for p in (343,43):
    assert 1176%order(3,p)==0
    assert 10584%order(5,p)==3528%order(5,p)==0
assert (1176%2,pow(3,1176,27),pow(5,18,216))==(0,0,1)
left=(pow(3,1176,mod)+pow(5,8,mod))%mod
right=(pow(3,1176,mod)+pow(5,3536,mod))%mod
assert left==right==1924522
for a in (71,179):
    n,q=crt([(a,216),(341,343),(20,43)])
    m=((n-left)//49)%M
    assert q==mod and (n-left)%49==0 and gcd(m,M)==1 and m%4==1
    assert (n,m)=={71:(685655,39733),179:(2278547,7225)}[a]
    print("native CRT",a,n,m)

def square_norm(n):
    return any((b:=isqrt(n-a*a))**2==n-a*a for a in range(isqrt(n)+1))
assert square_norm(29) and square_norm(25)
assert square_norm(257) and not square_norm(253) and 253==11*23
assert min((11,23))>10 and min((11,23))<isqrt(257)+1

def up(q):
    return -(-q.numerator//q.denominator)

def upper_root(q,p=240):
    m=1<<p
    a=isqrt(q.numerator*m*m//q.denominator)
    return F(a+1,m)

den=695533608
numerator=155939673538953189365634
anchor=up(F(numerator,den))
target=224202369437801
base=F(7041247172467641,10**18)
assert anchor==224201493278458 and anchor*den-numerator==452050830
budget=F(target-anchor-2,10**18)
s=170
z=21*2**(s-6)
T=F(2*2**s,3)
l=F(69*(s-2),100)
L=max(F(128),F(25*(s-1),36))
assert z>=3**99 and F(51,50)*L<F(23,2)**2
span=F(104,69)*z
assert F(2**s,32)>100+10*2**33+220 and F(2**s,2)>span+230 and 2**s>2*span+230 and 2**s>span+70
assert 1000*(1+F(1,2**230))<1024
tail=(F(227,200)+F(547,100)/l)/isqrt(z)+F(427,1000*z)/l+F(5*3**40,4*z)
R=(24*tail+F(3936,25*z))/F(157,50)**2+(139*(1+F(25*s,18))+512)/T
phi=F(135,8)*L/T
assert phi<F(1,16)
t=F(23,2**30)
assert t<F(48,10**9)
A=base*F(23,2)
epsilon=F(1,2**220)
factor=1+F(1,10**18)
parts=(A*t/3,factor*(R+phi+3*epsilon)/t**2,
       2*factor*(upper_root((F(225,10**6)+A*t/3)*phi)+3*epsilon)/t)
assert tuple(up(p*10**18) for p in parts)==(578168121,283017582,3)
payment=up(sum(parts)*10**18)
cap=anchor+payment+2
assert (payment,cap,target-cap)==(861185705,224202354464165,14973636) and sum(parts)<budget
ss=169
zmax=F(69,208)*2**ss
spread=F(51,50)*max(F(128),F(69*(ss-2),100))
K=24*(F(227,200)+F(547,100)/F(25*ss,36))/F(157,50)**2
ratio=F(9,16)*base**4*spread**2*K*K/zmax/budget**6
assert int(ratio*10**9)==1736354985 and ratio>1
print("effective 170 gate",payment,cap,target-cap,"169 family barrier",int(ratio*10**9))
