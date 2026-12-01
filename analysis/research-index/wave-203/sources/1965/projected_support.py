from math import gcd, isqrt, prod
import rank7_theta_binomial_joint as b
c = b.c

def resultant(f,g):
    n,m=len(f)-1,len(g)-1
    return b.det([[0]*i+f+[0]*(m-1-i) for i in range(m)] +
                 [[0]*i+g+[0]*(n-1-i) for i in range(n)])

def H(x):
    return (c.t-x)*b.ev(c.G,x)*b.ev(b.JX,x)

omega = abs(resultant(c.G,b.JX))
e0 = gcd(b.JX[0],c.t*c.G[0])
e1 = gcd(c.G[0],b.ev(b.R,1))
S = c.J[0]*e0*e1*omega
assert (omega.bit_length(),e0,e1,S.bit_length()) == (9776,75,39,9887)
assert b.D%omega == 0

assert [H(k)%7 for k in range(7)] == [5,4,0,0,1,3,6]
assert [b.ev(b.R,k)%7 for k in (1,3,4)] == [6,5,5]
assert all(pow(b.ev(b.R,k),3,7)==6 for k in (1,3,4))
assert pow((-c.g[1]*c.J[4])%7,3,7)==6

p=43
assert S%p and b.D%p==0
assert [u for u in range(p) if b.ev(b.R,u)%p==0] == [37]
assert b.ev(b.LM,37)%p==0
assert b.ev(c.G,20)%p==0 and b.ev(b.JX,12)%p==0
assert pow(20,7,p)==pow(12,7,p)==pow(3,7,p)==37
assert H(3)%p==33 and pow(33,21,p)==42
assert b.ev([i*a for i,a in enumerate(b.R) if i],37)%p==4

ps=(13,17,43,173,2447,8761,39929)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in ps)
delta=prod(ps)
assert delta==1407287777401924717 and b.D%delta==0
assert [pow(delta,(p-1)//2,p) for p in (11,29,37,7)]==[10,1,1,6]

p,x,k=173,136,20902
assert pow(p,3,7)==6 and pow(p,2,7)!=1
assert pow(x,7,p*p)==k and 4**7<k<5**7
Gx,Jx=b.ev(c.G,x),b.ev(b.JX,x)
assert Gx%p==Jx%p==0
assert (Gx//p%p,Jx//p%p)==(79,62)
assert pow(((c.t-x)*(Gx//p)*(Jx//p))%p,86,p)==1
u=[pow(x,6-i,p) for i in range(7)]
assert c.degrees(u,p)==[6]

def red(f):
    return c.remainder(f,u,p)

h=red(c.mul([c.t,-1],c.mul(red(c.G),red(b.JX))))
assert h and c.power(h,(p**6-1)//2,u,p)==[1]
assert omega%p==0
print("Support filter, 43 obstruction, and aligned 173 control verified.")