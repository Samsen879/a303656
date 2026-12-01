from math import gcd
q=25000
M0=441*39929
A0,B0=3**270,5**135
E=3**113-7986363
D=B0**2-5**200-E
C,R=divmod(A0*A0+D,M0)
assert R==0 and C.bit_length()==832
b=8*5**140-4*5**70-1
a,v=q*A0//3,b//3
r=(q*q*E+8*5**70+1)//9
n=q*q*(M0//9)*C
L=a*a+v*v
assert L==n+r and gcd(a,v)==gcd(n,r)==1
assert n%64==0 and n//64%8==r%8==1
assert n%49==0 and n//49%7==2 and r%7==3
assert n%3==1 and r%3==0
assert n%5**10==0 and n//5**10%5==1 and r%5==L%5==4
for p,K in [(3,range(1,3)),(5,range(1,5))]:
    assert all(any((u*u+v*v-n*k)%p==(w*w-u*u-r*k)%p==0
                   and sum(bool(x) for x in [u,v,w])>=2
                   for u in range(p) for v in range(p) for w in range(p))
               for k in K)
assert [x for x in range(56) if gcd(x,56)==1 and x%8==1 and pow(x%7,3,7)==6]==[17,33,41]
assert (17*r)%8==(17*n//64)%8==1
assert pow((17*n//49-4)%7,3,7)==pow((17*r+196)%7,3,7)==1
assert 5*r%8!=1 and pow(5*r%7,3,7)==1
assert 113*r%8==1 and pow(113*r%7,3,7)==6
print("Literal n,r,L constants and all finite low-prime tests verified.")
