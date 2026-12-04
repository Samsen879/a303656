from fractions import Fraction as F
from math import gcd, isqrt

def prime(n):
    return n == 2 or n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2))

W,p,g,n=36504,100003,2**61-1,720
rs=(393819438157,393819547669)
a=4
for _ in range(59):
    a=(a*a-2)%g
assert a==0 and all(map(prime,(61,p,*rs)))
X,H=27*n**30,9*n**20
assert X**7<=p**125<=2**125*X**7 and X**21<=g**100<=2**100*X**21
P,G,B=F(7,125),F(21,100),F(2,5)
assert [max(F(17,30),B+3*(B-D)/4) for D in (P,G,P+G)]==[
    F(329,500),F(17,30),F(17,30)]

for r in rs:
    q=p*g*r
    assert q%W==1 and gcd(W,q)==1
    assert (4*q)**5>=5**5*X**2 and (50*q)**5<=63**5*X**2
    c=1+W*((11*q-20)//(20*W))
    while gcd(c,q)>1:
        c+=W
    assert q<=2*c and 5*c<=3*q
    for alpha,b0 in ((73,199),(181,37)):
        t=(-24*pow(c,-1,q)-b0)*pow(W,-1,q)%q
        b=b0+W*t
        for sg in (-1,1):
            x=b+W*q*((sg*6*n**15-b+W*q-1)//(W*q))
            for s in (p,g,p*g):
                v=q//s
                levels=[]
                for j in (-1,0,1):
                    y=x+W*v*j
                    u,rem=divmod(24+y*c,v)
                    assert rem==0 and u*q-s*y*c==24*s
                    assert u*pow(s,-1,W)%W==(24+b0)%W
                    d=u*pow(c,-1,s)%s
                    shift=(x-y)//(W*v)
                    assert d==W*j%s and (-W*r*r*shift-r*r*d)%s==0
                    N=(u-s*q)**2+(s*(y+c))**2
                    assert (u+s*q)**2+(s*(y-c))**2-N==96*s*s
                    assert (N-4*s*s*alpha)%(4*216)==0 and N%13==0 and N%169
                    assert sg*(u*c+s*y*q)>0
                    levels.append(F(N,4*s*s))
                m=levels[1]
                assert m.denominator==1 and X<=3*(m-H-1) and m<X
                assert [int(z<m<=z+H) for z in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
                if s in (p,g):
                    assert levels[1-sg]<m-H<m+H<levels[1+sg]
            Q=c*c+q*q
            h=W*q*n**15//(16*H)
            D=(4*(m-F(H,10))+48)/Q-1-F(576,Q**2)
            assert h>2*g and 64*F(22*h*H,10*W*Q)**2<D
print("Both phases and branches, lift addresses, isolated native lift, aggregate exponents.")
