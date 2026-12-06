from fractions import Fraction as F
from math import gcd, isqrt, prod

def proth(k,e,a):
    p=k*2**e+1
    assert k%2 and k<2**e and pow(a,(p-1)//2,p)==p-1
    return p

assert F(1,15)<F(67,1000)
assert F(1,15)+F(7,125)+F(67,500)+F(1,10)-F(1,3)==F(7,300)
M,n=36504,766193322812
p=proth(6468818577,34,11)
g=proth(34927589863560981885216643905216369771,125,5)
r=proth(959505900596347260583815,80,7)
q,X,H=p*g*r,27*n**30,9*n**20
assert 626**128<=X<627**128 and min(p,g,r)>626 and q%M==1
assert X**7<=p**125<=2**125*X**7 and X**21<=g**100<=2**100*X**21
assert (4*q)**5>=5**5*X**2 and (50*q)**5<=63**5*X**2
split=[l for l in range(5,627,4) if all(l%d for d in range(2,isqrt(l)+1))]
act=[l for l in split if l<=156 and l!=13]
top=[l for l in split if l*l>626]
assert [l for l in split if l**4<=626<l**8]==[5]
assert [l for l in split if l*l<=626<l**4]==[13,17]
T=M*prod(act)
j=6*n**15//(T*q)

def z(l,S):
    return F(2,l)+F(l+1,2*l-1)*(F((l-2)*S,l-1)-F(4*(l-2),l*l-1))

C=prod(1+(z(l,2) if l in act else F(2,l)) for l in top)
for alpha,b,t in ((73,255727,146239),(181,255565,146077)):
    c=(t*q-24)//b
    assert t*q-b*c==24 and c%M==1 and gcd(c,q)==1
    def states(a,d,l,row=c):
        U,V=(a-q,d+row),(a+q,d-row)
        return sum((x*x+y*y)%l==0 for x,y in (U,V))+sum(
            x%l==y%l==0 for x,y in (U,V))
    S={l:states(t,b,l) for l in act+[13]}
    assert S[13]==1
    E=[F(1)]+[F(0)]*13
    for l in top:
        v=z(l,S[l]) if l in act else F(2,l)
        for i in range(13,0,-1):
            E[i]-=v*E[i-1]
    w=F(14,25)*F(11,156)*(z(5,S[5])-F(2,5))*(1-z(17,S[17]))*sum(E)
    assert (w>F(1,1000)) if alpha==73 else (w<-F(1,100))
    levels=[]
    for s in (-1,1):
        a,d=t+s*T*j*c,b+s*T*j*q
        N=(a-q)**2+(d+c)**2
        assert a*q-d*c==24 and s*(a*c+d*q)>0 and N%4==0
        m=N//4
        assert m%216==alpha and m%13==0 and m%169
        assert all(states(a,d,l)==states(a,-d,l,-c)==S[l] for l in S)
        assert a*q-(-d)*(-c)==24 and (a-q)**2+(-d-c)**2==4*m
        assert [int(u<m<=u+H) for u in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
        levels.extend((m,m))
    Z=F(min(levels)+max(levels)-H,2)
    assert F(X,3)<Z<X and all(Z+F(H,4)<m<Z+F(3*H,4) for m in levels)
    Q=c*c+q*q
    assert 4*(min(levels)-H)+48-Q-F(576,Q)>16*n**30
    assert F(H,n**15)<p*r and C*(2+F(H,n**15*r))/p<abs(w)/5
print("Four exact native atoms at one start per phase, with signed weights.")
