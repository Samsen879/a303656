from math import gcd,isqrt
from fractions import Fraction as F

D,L=65,56160
assert L==864*D and L==32*27*5*13
A=(73,181)
def exact_rows(a,b,c,e):
    assert a*e-b*c==4 and c%2==e%2==0
    N=36*(a*a+b*b)+c*c+e*e-48
    assert N%4==0
    return N//4
want=((230,446,4806,5846,7830,8870,13230,13446),
      (810,1850,6210,6426,7250,7466,11826,12866))
for alpha,xs in zip(A,want):
    def active(P):
        ans=[]
        for t in range(P):
            c,e=6+7*t,4+4*t
            if c%2 or e%2: continue
            m=exact_rows(7,4,c,e)
            if m%216==alpha and m*(m+24)%D==0: ans.append(t)
        return tuple(ans)
    assert active(216*D)==xs
    assert active(L)==tuple(x+216*D*j for j in range(4) for x in xs)
    counts=[]
    for p in (32,27,5,13):
        size=0
        for b in range(p):
            for c in range(p):
                for e in range(p):
                    if (7*e-b*c-4)%p: continue
                    N=36*(49+b*b)+c*c+e*e-48
                    if p==32:
                        yes=c%2==e%2==0 and (N-4*alpha)%32==0
                    else:
                        m=N*pow(4,-1,p)%p
                        yes=(m==alpha%p if p==27 else m*(m+24)%p==0)
                    size+=yes
        counts.append(size)
    assert counts==[64,36,15,48]
    print(alpha,"local CRT gate",counts,"product",64*36*15*48)
def iroot(n,k):
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**k<=n: lo=mid
        else: hi=mid
    return lo
a=L*13**1000+7
X=25*a*a; Z=9*X//20; Z=F(9*X,20)
J=iroot(X,20)
assert J**20<=X<(J+1)**20 and 13**2000<=X<17**2000
V=(Z+12-F(9*X,200*J))/9-a*a
b=isqrt(V.numerator//V.denominator)
b-=(b-4)%L
q=a*a+b*b
assert a%L==7 and b%L==4 and gcd(a,b)==1 and X<32*q<=2*X
dep=Z-9*q+12-F(4,q)
assert 0<dep and (100*dep)**20>3**20*X**19 and (100*dep)**20<6**20*X**19
for alpha,xs in zip(A,want):
    t=xs[0]; c0,e0=6+7*t,4+4*t
    Q=a*e0-4-b*c0
    assert Q%L==0
    c=c0+L*((Q//L)*pow(b,-1,a)%a)
    assert (b*c+4)%a==0
    e=(b*c+4)//a
    m=exact_rows(a,b,c,e)
    assert (c-c0)%L==(e-e0)%L==0 and m%216==alpha and m*(m+24)%D==0
    print(alpha,"live original large lift",X.bit_length())
