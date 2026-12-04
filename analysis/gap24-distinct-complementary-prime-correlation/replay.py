from fractions import Fraction as F
from math import gcd, isqrt

def prime(n):
    return n == 2 or n > 2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2))

assert sorted((14*pow(x,-1,5)-15*pow(y,-1,7))%35
              for x in range(1,5) for y in range(1,7)) == [
              a for a in range(35) if gcd(a,35)==1]
assert F(1,6)-F(67,500)-F(7,250)==F(7,1500)
M,p,g,n = 36504,100003,2**61-1,720
z=4
for _ in range(59):
    z=(z*z-2)%g
rs=(393819438157,393819547669)
assert z==0 and all(map(prime,(61,p,*rs)))
X,H,Z=27*n**30,9*n**20,12*n**30
assert X**7<=p**125<=2**125*X**7 and X**21<=g**100<=2**100*X**21
base=M*p*g*rs[0]*n**15//(32*H*g)*g
lo,hi=F(54,100)*base*n**3,F(55,100)*base*n**3
ell=int(lo)+1
addresses={}
for r in rs:
    q,h=p*g*r,base+r*r%g
    assert gcd(h,q)==1 and q%M==1 and (4*q)**5>=5**5*X**2 and (50*q)**5<=63**5*X**2
    assert lo<ell<hi and base<=h<base+g
    for sign in (-1,1):
        for ar,edge in [(F(1,2),lo),(F(3,5),hi)]:
            c=q*ar
            Q=c*c+q*q
            D=(4*Z+48)/Q-1-576/Q**2
            A=sign*h*24*(q*q-c*c)/Q**2
            R=h*q*c*((4*Z+48)/Q**2-1152/Q**3)
            assert D>0 and R>0 and edge>A
            assert (R*R<(edge-A)**2*D)==(ar==F(1,2))
    c=1+M*((11*q-20)//(20*M))
    while gcd(c,q)>1:
        c+=M
    assert q<=2*c and 5*c<=3*q
    j=(c-1)//M
    for alpha,b0 in [(73,199),(181,37)]:
        t=(-24*pow(c,-1,q)-b0)*pow(M,-1,q)%q
        for s in (p,g,r):
            w=q//s
            a=-24*h*pow(M,-1,s)%s
            x=a*pow(w*c,-1,s)%s
            lam=a*pow(M*w*w,-1,s)%s
            assert ((h*t+ell*j)*pow(w,-1,s)+(h*b0+ell)*pow(M*w,-1,s)
                    -x-ell*lam*pow(x,-1,s))%s==0
            addresses[r,s]=lam
        b=b0+M*t
        def m(x):
            a=(24+x*c)//q
            assert a*q-x*c==24
            return F((a-q)**2+(x+c)**2,4)
        for sign in (-1,1):
            x=b+M*q*((sign*6*n**15-b+M*q-1)//(M*q))
            v=m(x)
            assert v%216==alpha and v%13==0 and v%169 and X<=3*(v-H-1) and v<X
            assert sign*((24+x*c)//q*c+x*q)>0
            assert m(x-sign*M*q)<v-H-1<v+H<m(x+sign*M*q)
            assert [int(a<v<=a+H) for a in (v-H-1,v-H,v-1,v)]==[0,1,1,0]
a,b=rs
assert addresses[a,g]==addresses[b,g] and addresses[a,p]!=addresses[b,p]
print("Flat pair spectrum, complementary factor alignment, and 8 native atoms verified.")
