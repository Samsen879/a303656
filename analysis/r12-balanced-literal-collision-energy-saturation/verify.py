from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, prod

X,Z,M = 2**70,2**42,432*343
q,w,y = 350107,351031,600043
Q = q*w
s,t = 3**5+5**3,3**7+5**5
h,a,j = t-s,436,997
xs = (429727,543679,499267,542719)
ps = (11,19,23,31)
ms = tuple(x*p for x,p in zip(xs,ps))

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def crt(a,m,b,d):
    return a+m*((b-a)*pow(m,-1,d)%d)

assert len(set((q,w,y,*xs,*ps)))==11
assert all(prime(p) and p%4==3 for p in (q,w,y,*xs,*ps))
assert a%432==4 and (a-s)%16==(a-t)%16==4
assert (a-s)%7 and (a-t)%7 and 0<s<t<X
assert gcd(M*h,prod((q,w,y,*xs,*ps)))==1
assert all(j%p for p in ps) and j<min(q,w,y) and 2*j*y<Q

phases,hits,caps=[],[],[]
for x,p,m in zip(xs,ps,ms):
    core=sorted((q,w,x,y))
    K=prod(core)
    assert core[0]**5>X and prod(core[1:])**15<=X**16<K**15
    assert K*core[0]>Z*Z
    cap=min(Z//max(Q,x*y),Z//(min(Q,x*y)*p))
    assert 1<=cap<11                 # the exact first factor is 1
    caps.append(cap)
    step=M*K*p
    z=crt(crt((a-s)%M,M,0,y*m),M*y*m,h,Q)
    high=F(h*pow(M*y*m,-1,Q)%Q,Q)
    low=F((a-s)*pow(K*p,-1,M)%M,M)
    assert (F(z,step)-low-high).denominator==1
    assert j*F(4*X+1,2)/step<F(1,256)
    phases.append(low)
    hits.append((2*X-s-z)//step-(X-s-z)//step)

m,mp,n,np=ms
d1,d2=F(1,m)-F(1,mp),F(1,n)-F(1,np)
assert min(abs(mp-m),abs(np-n))>X//(Q*y)
delta=(pow(m,-1,Q)-pow(mp,-1,Q))%Q
assert delta==(pow(n,-1,Q)-pow(np,-1,Q))%Q and gcd(delta,Q)==1
num=(mp-m)*n*np-(np-n)*m*mp
assert num!=0 and num%Q==0 and abs(d1-d2)*max(ms)>1

ell=2147483647
assert ell>max(ms) and prime(ell)
addr={((u-v)%ell,(u*u-v*v)%ell) for u,v in permutations(ms,2)}
assert len(addr)==12
print("caps and window hits",caps,hits)
print("collision",delta,"quotient",num//Q,"gap",d1-d2)
print("low phases",str((j*(phases[0]-phases[1]))%1),
      str((j*(phases[2]-phases[3]))%1))
print("twist addresses",len(addr),
      "mixed singleton norm",F(q-2,q-1)*F(w-2,w-1))
